"""Hello-world cocotb test: drive the counter and check it against a Python model."""
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge, ReadOnly


@cocotb.test()
async def counts_when_enabled(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    dut.rst_n.value = 0
    dut.en.value = 0
    await RisingEdge(dut.clk)
    dut.rst_n.value = 1

    expected = 0  # the Python "golden model" is just this integer
    for cycle in range(300):
        # Drive inputs on the falling edge so they are stable before the rising
        # edge samples them. Writing during ReadOnly (after a check) is illegal.
        await FallingEdge(dut.clk)
        en = cycle % 3 != 0          # enable 2 cycles out of 3
        dut.en.value = en
        await RisingEdge(dut.clk)
        if en:
            expected = (expected + 1) % 256   # 8 bits wrap at 256
        await ReadOnly()
        assert dut.count.value == expected, f"cycle {cycle}: got {int(dut.count.value)}, want {expected}"
