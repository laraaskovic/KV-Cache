# kv-compress specification

Status: draft. This file is the contract between the RTL and the Python golden model.
If they disagree, whichever one doesn't match this file is wrong.

## 1. Clock and reset

- One clock, `clk`.
- Active-low synchronous reset, `rst_n`.

## 2. Streaming interfaces (AXI4-Stream)

A beat transfers on a rising clock edge where `tvalid && tready` are both high.

Rules every module follows:
1. Once `tvalid` is high, it stays high until the beat transfers.
2. While `tvalid` is high and `tready` is low, `tdata`, `tlast` and `tkeep` don't change.
3. `tvalid` must never depend combinationally on `tready`.

| Port | Width | Description |
|---|---|---|
| Data in `s_axis_tdata` | 256 | 16 × bf16, element 0 in bits [15:0] |
| Data out `m_axis_tdata` | 64 | packed words |
| `tlast` | 1 | last beat of a packet |
| `tkeep` (out only) | 8 | valid bytes in the last word |

## 3. BFP format

TBD in M2 (story "M2: Write the BFP format spec"). Must cover: zeros, the all-zero
block, subnormals, inf and NaN, rounding overflow, and the output bit layout.

## 4. Control registers (AXI-Lite, 32-bit)

| Offset | Register | Description |
|---|---|---|
| 0x00 | CTRL | enable, mode, soft reset |
| 0x04 | CFG | block size |
| 0x08 | STATUS | busy, error, saturation seen |
| 0x10–0x2C | counters | bytes in and out, active, stall and idle cycles, saturated blocks |
| 0x30 | VERSION | |

Bit fields: TBD in M4.
