"""Tests for rtl/common/axis_fifo.sv.

What is checked:
  - every beat comes out once, in order, unchanged (scoreboard)
  - the output side obeys the handshake rules (monitor)
  - full/empty flags always match the number of stored beats
  - no needless stalls: s_ready is high whenever there is space, m_valid is high
    whenever something is stored
  - it holds exactly DEPTH beats before saying full
"""
import os
import random
import sys

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, ReadOnly, RisingEdge

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lib.axis import AxisDriver, AxisMonitor, Backpressure, Scoreboard  # noqa: E402

N_BEATS = 5_000


async def reset(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    dut.rst_n.value = 0
    dut.s_valid.value = 0
    dut.m_ready.value = 0
    await ClockCycles(dut.clk, 3)
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1


class FlagChecker:
    """Keeps a reference count of stored beats and checks the DUT's flags every cycle."""

    def __init__(self, dut, depth):
        self.dut, self.depth, self.count, self.errors = dut, depth, 0, []
        cocotb.start_soon(self._run())

    async def _run(self):
        d, cycle = self.dut, 0
        while True:
            await FallingEdge(d.clk)
            await ReadOnly()
            cycle += 1
            full, empty = int(d.full.value), int(d.empty.value)
            s_ready, m_valid = int(d.s_ready.value), int(d.m_valid.value)
            if full != (self.count == self.depth):
                self.errors.append(f"cycle {cycle}: full={full} but {self.count} beats stored")
            if empty != (self.count == 0):
                self.errors.append(f"cycle {cycle}: empty={empty} but {self.count} beats stored")
            if self.count < self.depth and not s_ready:
                self.errors.append(f"cycle {cycle}: s_ready=0 with only {self.count}/{self.depth} stored")
            if self.count > 0 and not m_valid:
                self.errors.append(f"cycle {cycle}: m_valid=0 with {self.count} beats stored")
            self.count += int(d.s_valid.value) & s_ready
            self.count -= m_valid & int(d.m_ready.value)


async def run(dut, valid_prob, ready_prob, seed):
    await reset(dut)
    depth = int(dut.DEPTH.value)
    rng = random.Random(seed)
    beats = [rng.getrandbits(len(dut.s_data)) for _ in range(N_BEATS)]
    sb = Scoreboard()
    sb.expect(beats)
    mon = AxisMonitor(dut, "m", dut.clk, callback=sb.check)
    flags = FlagChecker(dut, depth)
    Backpressure(dut, "m", dut.clk, ready_prob=ready_prob, seed=seed + 1)
    AxisDriver(dut, "s", dut.clk, valid_prob=valid_prob, seed=seed + 2).send(beats)
    limit = int(N_BEATS / min(valid_prob, ready_prob) * 3) + 100
    for _ in range(limit):
        await RisingEdge(dut.clk)
        if len(mon.beats) == N_BEATS:
            break
    await ClockCycles(dut.clk, 10)
    assert not mon.errors, "handshake violations:\n" + "\n".join(mon.errors[:10])
    assert not flags.errors, "flag errors:\n" + "\n".join(flags.errors[:10])
    sb.final_check()
    dut._log.info(f"DEPTH={depth} valid_prob={valid_prob} ready_prob={ready_prob}: {sb.matched} beats OK")


@cocotb.test()
async def fill_then_drain(dut):
    """With the output blocked, exactly DEPTH beats go in, then full. Then drain them all."""
    await reset(dut)
    depth = int(dut.DEPTH.value)
    beats = list(range(1, depth + 3))  # 2 more than fit
    sb = Scoreboard()
    mon = AxisMonitor(dut, "m", dut.clk, callback=sb.check)
    flags = FlagChecker(dut, depth)
    drv = AxisDriver(dut, "s", dut.clk)
    drv.send(beats)          # m_ready stays 0 from reset
    await ClockCycles(dut.clk, depth + 10)
    await ReadOnly()
    assert len(drv.sent) == depth, f"accepted {len(drv.sent)} beats with output blocked, want {depth}"
    assert dut.full.value == 1, "full should be 1"
    await FallingEdge(dut.clk)
    sb.expect(beats)
    Backpressure(dut, "m", dut.clk, ready_prob=1.0)
    await ClockCycles(dut.clk, len(beats) + 10)
    assert not mon.errors, "\n".join(mon.errors[:10])
    assert not flags.errors, "\n".join(flags.errors[:10])
    sb.final_check()


@cocotb.test()
async def full_throughput(dut):
    """No stalls: one beat per cycle."""
    await reset(dut)
    beats = list(range(1, 1001))
    sb = Scoreboard()
    sb.expect(beats)
    mon = AxisMonitor(dut, "m", dut.clk, callback=sb.check)
    Backpressure(dut, "m", dut.clk, ready_prob=1.0)
    AxisDriver(dut, "s", dut.clk).send(beats)
    cycles = 0
    while len(mon.beats) < len(beats):
        await RisingEdge(dut.clk)
        cycles += 1
        assert cycles < 2 * len(beats), "far too slow"
    sb.final_check()
    assert cycles <= len(beats) + 4, f"{len(beats)} beats took {cycles} cycles"


@cocotb.test()
async def random_ready_90(dut):
    await run(dut, 1.0, 0.9, 10)


@cocotb.test()
async def random_ready_50(dut):
    await run(dut, 1.0, 0.5, 20)


@cocotb.test()
async def random_ready_10(dut):
    await run(dut, 1.0, 0.1, 30)


@cocotb.test()
async def random_both_sides(dut):
    await run(dut, 0.5, 0.5, 40)


@cocotb.test()
async def slow_input(dut):
    """Input slower than output: the FIFO keeps running empty."""
    await run(dut, 0.3, 0.9, 50)
