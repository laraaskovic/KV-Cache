# Engineering log

Newest entries at the top. For each entry: what I tried, the numbers, what I learned.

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
