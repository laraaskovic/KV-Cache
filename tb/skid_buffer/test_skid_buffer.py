"""Tests for rtl/common/skid_buffer.sv.

What is checked:
  - every beat comes out once, in order, unchanged (scoreboard)
  - the output side obeys the handshake rules (monitor)
  - full throughput: N beats take about N cycles when nothing stalls
"""
import os
import random
import sys

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, RisingEdge

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lib.axis import AxisDriver, AxisMonitor, Backpressure, Scoreboard  # noqa: E402

N_BEATS = 10_000


async def reset(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    dut.rst_n.value = 0
    dut.s_valid.value = 0
    dut.m_ready.value = 0
    await ClockCycles(dut.clk, 3)
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1


async def run(dut, valid_prob, ready_prob, seed):
    await reset(dut)
    width = len(dut.s_data)
    rng = random.Random(seed)
    beats = [rng.getrandbits(width) for _ in range(N_BEATS)]

    sb = Scoreboard()
    sb.expect(beats)
    mon = AxisMonitor(dut, "m", dut.clk, callback=sb.check)
    Backpressure(dut, "m", dut.clk, ready_prob=ready_prob, seed=seed + 1)
    drv = AxisDriver(dut, "s", dut.clk, valid_prob=valid_prob, seed=seed + 2)
    drv.send(beats)

    # Generous timeout: expected cycles are about N / min(valid_prob, ready_prob).
    limit = int(N_BEATS / min(valid_prob, ready_prob) * 3) + 100
    for _ in range(limit):
        await RisingEdge(dut.clk)
        if len(mon.beats) == N_BEATS:
            break
    await ClockCycles(dut.clk, 10)  # catch any duplicate beats that come late

    assert not mon.errors, "handshake violations:\n" + "\n".join(mon.errors[:10])
    sb.final_check()
    dut._log.info(f"valid_prob={valid_prob} ready_prob={ready_prob}: "
                  f"{sb.matched} beats OK")


@cocotb.test()
async def full_throughput(dut):
    """No stalls on either side: 1 beat per cycle, so N beats in about N cycles."""
    await reset(dut)
    width = len(dut.s_data)
    beats = [random.Random(1).getrandbits(width) for _ in range(1000)]
    sb = Scoreboard()
    sb.expect(beats)
    mon = AxisMonitor(dut, "m", dut.clk, callback=sb.check)
    Backpressure(dut, "m", dut.clk, ready_prob=1.0)
    drv = AxisDriver(dut, "s", dut.clk, valid_prob=1.0)
    drv.send(beats)
    cycles = 0
    while len(mon.beats) < len(beats):
        await RisingEdge(dut.clk)
        cycles += 1
        assert cycles < 2 * len(beats), "far too slow: is there a bubble every cycle?"
    sb.final_check()
    # A few cycles of latency are allowed; anything more means bubbles.
    assert cycles <= len(beats) + 4, f"{len(beats)} beats took {cycles} cycles"
    dut._log.info(f"{len(beats)} beats in {cycles} cycles")


@cocotb.test()
async def random_ready_90(dut):
    await run(dut, valid_prob=1.0, ready_prob=0.9, seed=10)


@cocotb.test()
async def random_ready_50(dut):
    await run(dut, valid_prob=1.0, ready_prob=0.5, seed=20)


@cocotb.test()
async def random_ready_10(dut):
    await run(dut, valid_prob=1.0, ready_prob=0.1, seed=30)


@cocotb.test()
async def random_both_sides(dut):
    """Random gaps on the input and random stalls on the output."""
    await run(dut, valid_prob=0.5, ready_prob=0.5, seed=40)
