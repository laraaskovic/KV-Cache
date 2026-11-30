"""Shared AXI4-Stream verification library: driver, backpressure, monitor, scoreboard.

Timing convention used by every class (one clock period):

    falling edge : testbench drives its inputs (valid/data upstream, ready downstream)
    ReadOnly     : everything is settled; read valid && ready to see if a beat
                   WILL transfer at the next rising edge
    rising edge  : the DUT registers the transfer

Between a falling edge and the next rising edge nothing changes: the testbench only
drives at falling edges and the DUT's outputs are flops that only change at rising
edges. So what we see in ReadOnly is exactly what the DUT sees at the rising edge.
Writing a signal after ReadOnly in the same time step is illegal in cocotb, which
is why we drive at the falling edge.

Signals are named {prefix}_data, {prefix}_valid, {prefix}_ready, for example
s_data/s_valid/s_ready on the input side and m_data/m_valid/m_ready on the output.
"""
import random
from collections import deque

import cocotb
from cocotb.triggers import FallingEdge, ReadOnly


class AxisDriver:
    """Sends beats into a DUT input port, with random gaps between beats.

    Follows the rules a source must obey: once valid goes high it stays high, with
    the same data, until the beat transfers.
    """

    def __init__(self, dut, prefix, clk, valid_prob=1.0, seed=None):
        self.data = getattr(dut, f"{prefix}_data")
        self.valid = getattr(dut, f"{prefix}_valid")
        self.ready = getattr(dut, f"{prefix}_ready")
        self.clk = clk
        self.valid_prob = valid_prob
        self.rng = random.Random(seed)
        self.queue = deque()
        self.sent = []  # beats that actually transferred, in order
        self._holding = False  # True while a beat is waiting for ready
        self.valid.value = 0
        cocotb.start_soon(self._run())

    def send(self, beats):
        self.queue.extend(beats)

    @property
    def idle(self):
        return not self.queue and not self._holding

    async def _run(self):
        while True:
            await FallingEdge(self.clk)
            if not self._holding and self.queue and self.rng.random() < self.valid_prob:
                self.data.value = self.queue[0]
                self.valid.value = 1
                self._holding = True
            elif not self._holding:
                self.valid.value = 0
            await ReadOnly()
            if self._holding and self.ready.value == 1:
                self.sent.append(self.queue.popleft())
                self._holding = False


class Backpressure:
    """Drives a DUT output port's ready randomly: high with probability ready_prob."""

    def __init__(self, dut, prefix, clk, ready_prob=1.0, seed=None):
        self.ready = getattr(dut, f"{prefix}_ready")
        self.clk = clk
        self.ready_prob = ready_prob
        self.rng = random.Random(seed)
        self.ready.value = 0
        cocotb.start_soon(self._run())

    async def _run(self):
        while True:
            await FallingEdge(self.clk)
            self.ready.value = int(self.rng.random() < self.ready_prob)


class AxisMonitor:
    """Watches a DUT output port, records every beat that transfers, and checks the
    source-side handshake rules:
      1. once valid is high it stays high until the transfer;
      2. data does not change while valid is high and ready is low.
    """

    def __init__(self, dut, prefix, clk, callback=None):
        self.data = getattr(dut, f"{prefix}_data")
        self.valid = getattr(dut, f"{prefix}_valid")
        self.ready = getattr(dut, f"{prefix}_ready")
        self.clk = clk
        self.callback = callback
        self.beats = []
        self.errors = []
        cocotb.start_soon(self._run())

    async def _run(self):
        stalled = None  # data of a beat that was valid but not accepted last cycle
        cycle = 0
        while True:
            await FallingEdge(self.clk)
            await ReadOnly()
            cycle += 1
            if not self.valid.value.is_resolvable:
                continue  # X or Z before reset; ignore
            valid = self.valid.value == 1
            if stalled is not None:
                if not valid:
                    self.errors.append(f"cycle {cycle}: valid dropped before the beat transferred")
                elif int(self.data.value) != stalled:
                    self.errors.append(
                        f"cycle {cycle}: data changed while stalled "
                        f"({stalled:#x} -> {int(self.data.value):#x})")
            if valid and self.ready.value == 1:
                beat = int(self.data.value)
                self.beats.append(beat)
                if self.callback:
                    self.callback(beat)
                stalled = None
            elif valid:
                stalled = int(self.data.value)
            else:
                stalled = None


class Scoreboard:
    """Compares the DUT's output beats with the expected beats, in order.

    Catches lost beats, duplicated beats, reordered beats and corrupted data.
    """

    def __init__(self):
        self.expected = deque()
        self.matched = 0
        self.errors = []

    def expect(self, beats):
        self.expected.extend(beats)

    def check(self, beat):
        if not self.expected:
            self.errors.append(f"unexpected extra beat {beat:#x} (duplicate?)")
            return
        want = self.expected.popleft()
        if beat != want:
            self.errors.append(f"beat {self.matched}: got {beat:#x}, want {want:#x}")
        self.matched += 1

    def final_check(self):
        if self.expected:
            self.errors.append(f"{len(self.expected)} beats never came out (lost?)")
        assert not self.errors, "\n".join(self.errors[:10])
