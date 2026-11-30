# kv-compress

A streaming hardware engine that compresses LLM KV-cache data on its way to memory
and decompresses it on the way back, one block per clock cycle.

**Status:** just started. See the [project board](https://github.com/users/laraaskovic/projects/3)
and [docs/LOG.md](docs/LOG.md).

## Why

LLM inference is limited by memory, not math. The KV cache grows with context length
and with the number of users. Fewer bytes per value means more context, more users or
less memory bought.

## What it does

- **Block floating point (BFP8 / BFP4):** 16 bf16 values share one 8-bit exponent.
  - BFP8 takes 136 bits per block instead of 256 (1.88× smaller).
  - BFP4 takes 72 bits per block (3.56× smaller).
- **Streaming:** AXI4-Stream in and out, with valid/ready backpressure, at one block per cycle.
- **Bit-exact:** every RTL block matches a Python golden model bit for bit.

## Results

| Metric | Value |
|---|---|
| Compression ratio | TBD |
| Perplexity change (WikiText-2) | TBD |
| Fmax on Artix-7 | TBD |
| Throughput | TBD |

## Layout

| Folder | Contents |
|---|---|
| `model/` | Python: KV capture, golden models, evaluation |
| `rtl/` | SystemVerilog design |
| `tb/` | cocotb testbenches |
| `formal/` | SymbiYosys proofs |
| `fpga/` | Vivado project and board files |
| `asic/` | LibreLane config |
| `docs/` | spec, engineering log, figures |
