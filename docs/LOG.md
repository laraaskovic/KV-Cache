# Engineering log

Newest entries at the top. For each entry: what I tried, the numbers, what I learned.

---

## 2026-12-01: M1 formal proof of the skid buffer

**Did:**
- Lara wrote `axis_fifo.sv`. First version had `empty` comparing only the wrap bits; the
  flag checker caught it at cycle 2. Fixed: passes 7/7 tests at DEPTH 2, 4 and 16.
- Formal proof of `skid_buffer.sv` with SymbiYosys (`formal/skid_buffer.sby`). Properties in
  `formal/skid_buffer_props.svh`, pulled into the module only when `FORMAL` is defined.

**Proved (k-induction, unbounded):** beats come out in order with none lost, duplicated or
corrupted; at most 2 stored; `m_valid` iff something stored; `s_ready` low iff full; the
impossible state (skid full, output empty) never happens; `m_valid`/`m_data` hold while stalled.
All 3 covers reachable (skid fills, drains, in+out same cycle), so the proof isn't vacuous.

| Design | Result |
|---|---|
| skid_buffer.sv | PASS (base case + induction) |
| Bug: skid register never fills | FAIL in 3 cycles, with trace |
| Bug: output overwritten while stalled | FAIL in 3 cycles, with trace |

**Learned:**
- Induction failed at first even though the design was right: it starts from unreachable
  states. Fixed by asserting what the skid register must hold ("strengthening the invariant").
- Open-source Yosys silently turns `dut.signal` into a new undriven wire. Properties that need
  internal signals have to live inside the module (`ifdef FORMAL` + `include`).

---

## 2026-11-30: M1 testbench for the skid buffer

**Did:**
- Wrote the shared AXI-Stream library `tb/lib/axis.py`: a driver, random backpressure,
  a monitor that checks the handshake rules, and an in-order scoreboard.
- Wrote `tb/skid_buffer/test_skid_buffer.py`: a full-throughput test plus random stalls at
  ready probability 0.9, 0.5 and 0.1, and random gaps on both sides. 10,000 beats each.

**Checked the testbench itself** by running it on a private reference skid buffer (not
committed) and on two buggy versions:

| Design | No-stall test | Random-stall tests |
|---|---|---|
| Reference | pass | 4/4 pass |
| Drops the beat that arrives during a stall | **pass** | 4/4 fail |
| Overwrites held output data | **pass** | 4/4 fail |

**Learned:** the no-stall test passes on both buggy designs. Handshake bugs only show up
under backpressure, which is why every test runs with random `tready`.

**Next:** Lara writes `rtl/common/skid_buffer.sv`.

---

## 2026-11-30: Project start

**Did:**
- Planned the project: 9 milestones and 52 stories on the GitHub board, about 250 hours in total.
- Created the repo layout, README, spec stub and Python requirements.

**Decisions:**
- Development runs in WSL2 (Ubuntu) on Windows, because Verilator, cocotb and SymbiYosys are
  Linux-first. Vivado (M4) runs on Windows directly.
- First model for the data capture: SmolLM2-360M (small enough for a laptop CPU).

**Next:** install the toolchain and get a hello-world cocotb test passing.
