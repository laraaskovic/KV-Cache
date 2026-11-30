# Project brief: a streaming hardware compressor for LLM memory traffic



---

## 1. What we're building, and why

LLM inference is limited by memory, not by math. The KV cache (the keys and values a model stores for every
past token) grows with context length and with the number of users, and it is one of the main reasons inference
servers need so much DRAM and HBM. Memory is also in short supply and getting more expensive.

**The project:** a hardware engine that sits in the path where data moves (for example, inside a DMA stream)
and compresses KV-cache and activation data on its way to memory, then decompresses it on the way back. Fewer
bytes in memory means more context, more users or less memory bought. Fewer bytes on the wire means more
effective bandwidth.

**What makes it worth doing:**
- **Research first:** measure real model data before choosing a compression scheme.
- **Built bit-exact:** the RTL has to match a Python golden model exactly, bit for bit.
- **Built for throughput:** the engine must handle one block per clock cycle in a streaming pipeline.
- **Shown on hardware:** demonstrated on an FPGA, with an optional ASIC layout or tapeout later.

**Why it fits Lara's path:**
- **It's adjacent to Tenstorrent, not a copy.** It exercises the same skills: number formats (block floating
  point), data movement, streaming handshakes, sizing buffers from latency, and verification. But it's about
  memory traffic, not compute.
- **It points to the future:** memory efficiency for AI is a growing hardware and startup area.
- **It's portable across careers.** The FPGA, timing-closure and throughput skills also carry over to HFT
  FPGA roles.

## 2. Learning goals (these matter as much as the result)

Lara wants to get into hardware quickly and learn **new concepts**, not just finish a project. Every milestone
should teach at least one new idea:

| Concept | Where it appears |
|---|---|
| Block floating point and correct rounding (round-to-nearest-even with guard, round and sticky bits) | BFP encoder (M2) |
| Max-reduction trees, barrel shifters, pipelining for timing | BFP encoder (M2) |
| Streaming interfaces: AXI4-Stream, valid/ready, skid buffers, backpressure | everywhere (M1+) |
| Width conversion ("gearbox") and packing variable-length data into fixed-width words | packer (M3), Rice coder (M5) |
| Entropy coding in hardware (Golomb-Rice coding) | lossless stage (M5) |
| Control and status registers over AXI-Lite, performance counters | M4 |
| Constrained-random verification with cocotb, scoreboards, assertions, coverage | M1+ |
| Formal verification of handshake properties (SymbiYosys) | M1, M4 |
| FPGA timing closure in Vivado, reading timing reports, floorplanning basics | M4 |
| Open-source ASIC flow (Yosys and OpenROAD via LibreLane): area, timing, power | M6 |

## 3. Rules for Claude Code (how to work with Lara)

1. **Teach, don't just do.** Before implementing anything new, explain the concept in a few short paragraphs:
   what it is, why it's needed here, and the common mistakes. Use waveform sketches or small worked
   examples with real numbers.
2. **Lara writes the core RTL.** For each milestone's central module (for example the BFP encoder datapath),
   Claude proposes the microarchitecture and interfaces, Lara writes the SystemVerilog, and Claude reviews it
   like a senior engineer: correctness, timing, area and style. Claude can write the testbenches,
   infrastructure, scripts and Python models, but should explain them.
3. **Bit-exact or it's broken.** Every RTL block has a Python golden model, and the tests compare them bit for
   bit. Never loosen a test to make it pass.
4. **Measure everything.** Every design choice comes with a number: compression ratio, error, throughput,
   maximum clock frequency (Fmax), lookup tables (LUTs) and flip-flops, or chip area.
5. **Small commits with clear messages, and CI must stay green.**
6. **Nothing from Tenstorrent.** Use only public information and open-source models and tools. Never ask
   about, add or guess at Tenstorrent's internal designs.
7. **Keep `docs/LOG.md` up to date:** what was tried, what the numbers were, what was learned. It becomes the
   blog post and the interview stories.

## 4. Tools

- **RTL:** SystemVerilog, written so Verilator and Yosys can handle it (no classes or other
  testbench-only constructs in synthesizable code).
- **Simulation:** Verilator (main) and Icarus (backup). **Testbenches:** cocotb with Python.
- **Formal verification:** SymbiYosys.
- **Lint:** Verilator `--lint-only` and Verible.
- **FPGA:** AMD Vivado, on a Digilent Arty A7-100T or a similar Artix-7 board. Confirm the board before M4.
- **ASIC (optional):** LibreLane/OpenLane 2 with the SKY130 or GF180 process, or a Tiny Tapeout shuttle.
- **ML side:** Python, PyTorch, Hugging Face Transformers, NumPy and matplotlib. Use a small open-source model
  that runs on a laptop CPU or a free Colab GPU, for example SmolLM2-360M, Qwen2.5-0.5B or TinyLlama-1.1B.
- **CI:** GitHub Actions running lint plus every cocotb test on each push.

## 5. Repo layout

```
kv-compress/
├── CLAUDE.md                 # this brief (or a pointer to it)
├── README.md                 # public summary, results, graphs, how to run
├── docs/
│   ├── LOG.md                # running engineering log
│   ├── spec.md               # interface and format spec, kept current
│   └── figures/
├── model/                    # Python: data capture, compression schemes, golden models
│   ├── capture_kv.py         # dump the KV cache and activations from a Hugging Face model
│   ├── formats.py            # bf16 helpers, BFP encode/decode (bit-exact golden model)
│   ├── schemes/              # bfp.py, bfp_outlier.py, delta_rice.py, bitplane.py
│   ├── evaluate.py           # compression ratio, error metrics, perplexity with compressed KV
│   └── notebooks/
├── rtl/
│   ├── common/               # skid_buffer.sv, axis_fifo.sv, gearbox.sv, csr_axil.sv, perf_counters.sv
│   ├── bfp/                  # bfp_encoder.sv, bfp_decoder.sv, max_tree.sv, align_round.sv
│   ├── rice/                 # rice_encoder.sv, bit_packer.sv (M5)
│   └── top/                  # kvc_top.sv (encoder, decoder, registers, counters)
├── tb/                       # cocotb tests, one folder per DUT, sharing a scoreboard and drivers
├── formal/                   # SymbiYosys .sby files and property modules
├── fpga/                     # Vivado project TCL, constraints (.xdc), board top, host script
├── asic/                     # LibreLane config (M6)
└── .github/workflows/ci.yml
```

## 6. Milestones

Hardware starts in week 1. The research track (M0) runs in parallel, because the first engine (block floating
point) is worth building whatever the research finds.

### M0: Characterize real data (research track, ongoing)
- `capture_kv.py`: run the model on a few hundred prompts (WikiText-2 works) and save K, V and the MLP
  activations per layer and head as `.npy` files in bf16.
- Plot value distributions, per-channel and per-token ranges, outliers, and how similar neighbouring values
  are (across tokens, and across channels).
- Expected finding to check: keys have a few channels with large outliers, while values are more uniform.
  That suggests different block shapes for K and V. Read KIVI and KVQuant (2024) for background.
- **Done when:** `docs/figures/` has the plots and `LOG.md` has a one-page summary of what the data looks like
  and which compression schemes it favours.

### M1: Streaming foundations (week 1–2)
- `skid_buffer.sv`: two entries, with a registered ready signal.
- `axis_fifo.sv`: parameterized depth, with full and empty flags.
- A cocotb library shared by every test:
  - an AXI4-Stream driver and monitor
  - random backpressure (`tready` toggled with an adjustable probability)
  - a scoreboard
- SystemVerilog assertions:
  - valid stays high until the transfer happens
  - data stays stable while stalled
  - no data is lost and none is duplicated
- Formal (SymbiYosys): prove the skid buffer never drops or duplicates a beat and never violates the handshake
  rules.
- **Done when:** the tests pass under random backpressure, the formal proof passes, and CI is green.

### M2: Block floating point encoder and decoder (weeks 2–5), the core engine
Format, BFP-N with block size B (default B = 16, N in {8, 4}):
- **Input:** B values in bf16 (1 sign bit, 8 exponent bits, 7 mantissa bits), arriving as one AXI4-Stream beat
  of 16 × 16 = 256 bits.
- **Shared exponent:** E = the largest exponent in the block (ignoring zeros). Stored as 8 bits.
- **Each element:** a sign bit plus (N − 1) magnitude bits. Take the element's mantissa with its hidden 1,
  shift it right by (E − its exponent), and round to nearest-even using the guard, round and sticky bits. If
  rounding overflows, saturate to the largest magnitude, and document that choice.
- **Size per block:** 8 + B·N bits. Compared with bf16 (256 bits per block):
  - BFP8: 8 + 128 = 136 bits, which is 1.88× smaller.
  - BFP4: 8 + 64 = 72 bits, which is 3.56× smaller.
- **Special cases, decided and written in `spec.md` before coding:** zeros, subnormals (flush to zero is fine
  if documented), infinity and NaN (map to saturate, or set a flag), and an all-zero block.

Microarchitecture, a pipeline that accepts one block per cycle:
1. Unpack the fields. Compute the maximum exponent with a 4-level comparison tree, registered between levels
   if timing needs it.
2. Compute each element's shift amount. Align with a barrel shifter, collecting guard, round and sticky bits.
3. Round to nearest-even, saturate, and pack into a 136-bit or 72-bit output.

Also:
- The decoder does the reverse, producing bf16 again.
- Make it parameterized in N and B, with valid/ready on both sides and a skid buffer between stages if needed.

Golden model: `model/formats.py` must give bit-identical results. Test with directed corner cases (all zeros,
one large outlier, values exactly halfway between two rounding choices, the largest and smallest exponents)
plus at least 10 million random blocks, including real KV data from M0.

**Done when:**
- The encoder, the decoder and the full round trip are all bit-exact.
- Throughput is one block per cycle under no backpressure.
- The error from the round trip on real KV data is reported.

### M3: Gearbox and packed output (week 5–6)
- `gearbox.sv`: converts 136-bit or 72-bit blocks into a fixed 64-bit memory-bus word stream, and back again.
  Handle `tlast` (end of packet) and padding at the end of a transfer.
- **New concept:** keeping full throughput when the input and output widths don't divide evenly.
- **Done when:** a full engine runs bf16 stream → encoder → gearbox → 64-bit words → reverse gearbox →
  decoder → bf16, bit-exact, with the measured compression ratio matching the theory.

### M4: Registers, counters and FPGA (weeks 6–9)
- `csr_axil.sv` (an AXI-Lite register block):
  - mode: BFP8, BFP4 or bypass
  - block size
  - enable, status and error flags
- Performance counters:
  - input bytes and output bytes
  - active, stalled and idle cycles
  - blocks with saturation
- FPGA top level:
  - test vectors (real KV data) preloaded into block RAM
  - the engine runs at full rate into a second block RAM
  - a checksum compared on the board
  - counters read over UART by a small Python script on the laptop
- Vivado: set a clock target (start at 150 MHz on Artix-7 and push higher), close timing, and record Fmax,
  LUTs, flip-flops, block RAM and DSP use.
- Formal: prove the registers and counters don't break the handshake rules.
- **Done when:** the board shows a correct checksum and measured throughput in GB/s equal to block size ×
  clock frequency. Utilization and timing reports are saved in `docs/`.

### M5: Lossless stage with entropy coding (weeks 9–13, stretch)
- In Python, try a delta step (subtract the previous token's value per channel, or per-block exponent deltas)
  followed by Golomb-Rice coding. Measure the extra compression on top of BFP, and how it depends on the
  parameter k.
- RTL: `rice_encoder.sv` plus `bit_packer.sv`, which packs variable-length codes into 64-bit words using a
  barrel shifter and an accumulator. Then a decoder.
- **New concepts:** variable-length bitstreams, keeping up worst-case throughput, and handling expansion when
  the data doesn't compress.
- **Done when:** a bit-exact lossless round trip, the compression measured on real data, and Fmax and area
  compared against BFP alone.

### M6: ASIC flow (optional, any time after M3)
- Run the BFP encoder through LibreLane on SKY130 or GF180. Report area, timing at a target clock, and power
  estimates. Optionally, submit a reduced version (BFP8 with B = 8 and a narrow interface) to a Tiny Tapeout
  shuttle. Check tinytapeout.com/runs for deadlines.

### M7: Write-up (ongoing, finalize after M4)
- A README with the motivation, an architecture diagram, results tables and graphs.
- A short blog post or LinkedIn write-up: "What compresses in an LLM's KV cache, and what it costs in
  hardware."

## 7. Metrics (fill these in as you go)

| Metric | How it's measured |
|---|---|
| Compression ratio | output bytes ÷ input bytes, in theory and on the hardware counters |
| Accuracy cost | MSE and cosine similarity of K and V; change in perplexity with compressed KV in the model |
| Throughput | bytes per cycle × Fmax, and measured on the FPGA |
| Fmax | Vivado timing report (worst negative slack ≥ 0 at the target) |
| Area | LUTs, flip-flops, BRAM, DSP; ASIC area in µm² (M6) |
| Verification | number of random vectors, coverage bins hit, formal properties proven |

Perplexity with compressed KV: in `evaluate.py`, hook the model's attention layers so every K and V is
encoded and decoded with the golden model before use. Compare perplexity on WikiText-2 against uncompressed
bf16.

## 8. Interfaces (initial; keep `docs/spec.md` current)

- **Data in:** AXI4-Stream, `TDATA` 256 bits (16 × bf16), plus `TVALID`, `TREADY` and `TLAST`.
- **Data out:** AXI4-Stream, `TDATA` 64 bits (packed words), plus `TVALID`, `TREADY`, `TLAST` and `TKEEP` for
  the last word.
- **Control:** AXI-Lite, 32-bit registers. Proposed map:

  | Offset | Register |
  |---|---|
  | 0x00 | CTRL (enable, mode, soft reset) |
  | 0x04 | CFG (block size) |
  | 0x08 | STATUS (busy, error, saturation seen) |
  | 0x10–0x2C | counters (bytes in and out, active, stall and idle cycles, saturated blocks) |
  | 0x30 | VERSION |

- **Clock and reset:** one clock, active-low synchronous reset. A second clock domain only if M4 needs one, and
  then with a proper asynchronous FIFO.

## 9. Resume line (update with real numbers)

> **Streaming KV-cache compression engine** (SystemVerilog, cocotb, Vivado, PyTorch)
> Characterized KV-cache data from an open-source LLM and designed a bit-exact block-floating-point
> compressor/decompressor with round-to-nearest-even rounding, processing one block per cycle; achieved
> **X× compression at Y perplexity increase**, closing timing at **Z MHz (W GB/s)** on an Artix-7 FPGA.
> Verified with constrained-random cocotb tests against a Python golden model and formally proved
> AXI-Stream handshake properties.

## 10. First session checklist for Claude Code

1. Create the repo layout above, `README.md`, `docs/LOG.md`, `docs/spec.md` and a CI workflow that lints and
   runs cocotb.
2. Set up the Python environment (`requirements.txt`) and check that Verilator, cocotb and SymbiYosys are
   installed.
3. **Teach:** valid/ready and skid buffers in a short explanation with a waveform. Then Lara writes
   `skid_buffer.sv`, and Claude writes the cocotb driver, monitor, scoreboard and random backpressure.
4. Start `capture_kv.py` with a small model, and save one prompt's KV cache.
5. Write the first `LOG.md` entry.