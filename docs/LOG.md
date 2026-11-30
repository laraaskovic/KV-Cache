# Engineering log

Newest entries at the top. For each entry: what I tried, the numbers, what I learned.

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
