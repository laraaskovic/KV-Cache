"""The kv-compress backlog: epics (one per milestone) and the stories under them.

This file is the source of truth for the GitHub issues and the Project board.
`setup_github.py` reads it. Estimates are in hours of focused work, including the
time it takes to learn the concept. They go into the Project's Estimate field,
not into the issue text.

Who writes what (CLAUDE.md rule 2): stories labelled `you-write` are the core RTL
that Lara writes and Claude reviews. Everything else Claude can draft, and Lara
reviews it and explains it back.
"""

# Week 1 starts Monday 2026-11-30. Shift the dates here if your term needs it.
MILESTONES = [
    ("Setup", "Toolchain, repo skeleton and CI.", "2026-12-06"),
    ("M0 Research", "Capture and characterize real KV-cache data.", "2026-12-27"),
    ("M1 Streaming", "Skid buffer, FIFO, cocotb library, formal proof.", "2026-12-13"),
    ("M2 BFP engine", "Block floating point encoder and decoder, bit-exact.", "2027-01-03"),
    ("M3 Gearbox", "Pack blocks into 64-bit words and back.", "2027-01-10"),
    ("M4 FPGA", "Registers, counters, timing closure, board demo.", "2027-01-31"),
    ("M5 Rice (stretch)", "Lossless delta + Golomb-Rice stage.", "2027-02-28"),
    ("M6 ASIC (optional)", "LibreLane run, optional Tiny Tapeout.", "2027-03-07"),
    ("M7 Write-up", "README, results and blog post.", "2027-03-07"),
]

LABELS = {
    "epic": ("5319e7", "A milestone-sized body of work"),
    "story": ("0e8a16", "One deliverable you can finish in a sitting or two"),
    "you-write": ("d93f0b", "Core RTL that Lara writes and Claude reviews"),
    "rtl": ("1d76db", "SystemVerilog design"),
    "verification": ("fbca04", "cocotb, assertions, formal"),
    "research": ("c5def5", "Python, ML and data analysis"),
    "fpga": ("b60205", "Vivado and the board"),
    "infra": ("bfdadc", "Tooling, CI, repo"),
    "docs": ("0075ca", "Spec, log, README"),
    "asic": ("7057ff", "Open-source ASIC flow"),
    "stretch": ("ededed", "Nice to have, after the core is done"),
}


def body(goal, learn, why, steps, done, who=None):
    """Build a short, consistent issue body."""
    out = [f"### Goal\n{goal}", "### What you'll learn"]
    out += [f"- {x}" for x in learn]
    out += [f"### Why it matters\n{why}", "### Steps"]
    out += [f"- [ ] {x}" for x in steps]
    out += ["### Done when"]
    out += [f"- {x}" for x in done]
    if who:
        out += [f"### Who writes it\n{who}"]
    return "\n".join(out) + "\n"


YOU = "You write it. Claude proposes the interface first and reviews your code like a senior engineer."
CLAUDE = "Claude drafts it. You review it and explain it back in your own words."

# Each epic: title, milestone, labels, body, stories.
# Each story: (title, hours, labels, body)
EPICS = [
    # ------------------------------------------------------------------ Setup
    dict(
        title="Epic: Setup, toolchain and CI",
        milestone="Setup",
        labels=["infra"],
        body=body(
            "Get every tool installed and a repo where every push is linted and tested.",
            ["What each tool in an RTL flow does, and where it fits",
             "Why CI is what keeps a hardware project honest"],
            "Everything later depends on a fast edit, simulate, check loop.",
            ["Finish the stories below"],
            ["`make test` runs locally and CI is green on GitHub"],
        ),
        stories=[
            ("Setup: Install the toolchain", 4, ["infra"], body(
                "Install Verilator, Icarus, cocotb, SymbiYosys, Verible and a Python venv.",
                ["Simulator (Verilator) vs testbench (cocotb) vs formal (SymbiYosys) vs lint (Verible)",
                 "Why Verilator is fast: it compiles RTL to C++"],
                "You can't learn hardware without a quick simulate-and-check loop.",
                ["Install Verilator 5.x and Icarus", "Create a venv, `pip install cocotb pytest numpy`",
                 "Install SymbiYosys (oss-cad-suite is the easy way)", "Install Verible",
                 "Run a hello-world cocotb test on a 1-line counter"],
                ["All tools print a version", "The hello-world test passes"],
            )),
            ("Setup: Repo skeleton, README, LOG and spec", 2, ["infra", "docs"], body(
                "Create the folder layout from CLAUDE.md with README, docs/LOG.md, docs/spec.md and requirements.txt.",
                ["How a hardware repo is organised: rtl / tb / formal / model / fpga"],
                "A clean layout makes the project easy for a recruiter to read.",
                ["Create the folders", "Write README stub", "Start LOG.md with today's entry",
                 "Start spec.md with the interfaces from CLAUDE.md section 8"],
                ["Layout matches CLAUDE.md section 5"],
                CLAUDE,
            )),
            ("Setup: CI workflow for lint and cocotb", 3, ["infra"], body(
                "A GitHub Actions workflow that lints the RTL and runs every cocotb test on each push.",
                ["GitHub Actions basics: jobs, steps, caching",
                 "Lint as a first line of defence (Verilator --lint-only, Verible)"],
                "CLAUDE.md rule 5: CI must stay green.",
                ["Write .github/workflows/ci.yml", "Cache the tool install",
                 "Make a failing test turn CI red on purpose, then fix it"],
                ["A green check on the latest push"],
                CLAUDE,
            )),
        ],
    ),
    # ------------------------------------------------------------------ M0
    dict(
        title="Epic: M0 Characterize real KV-cache data",
        milestone="M0 Research",
        labels=["research"],
        body=body(
            "Measure what real KV-cache data looks like before choosing a compression scheme.",
            ["The shape of a KV cache: layers × heads × tokens × head_dim",
             "Outliers in keys vs values, and why they decide block shape"],
            "Research first: every hardware choice later is backed by a number from here.",
            ["Finish the stories below (runs in parallel with M1 and M2)"],
            ["Plots in docs/figures/", "A one-page data summary in LOG.md"],
        ),
        stories=[
            ("M0: Read KIVI and KVQuant", 4, ["research"], body(
                "Read the two 2024 KV-cache quantization papers and write short notes.",
                ["Per-channel vs per-token quantization", "Why keys have outlier channels"],
                "Gives you the vocabulary and the expected findings to check.",
                ["Read KIVI", "Read KVQuant", "Write one paragraph per paper in LOG.md"],
                ["Notes in LOG.md, including one idea you want to test"],
            )),
            ("M0: Capture one prompt's KV cache", 4, ["research"], body(
                "Write capture_kv.py and save one prompt's K and V from SmolLM2-360M as bf16 .npy.",
                ["How Hugging Face returns past_key_values",
                 "Grouped-query attention: why there are fewer KV heads than query heads"],
                "Real data drives the golden-model tests and the FPGA test vectors.",
                ["Load the model on CPU", "Run one prompt with use_cache=True",
                 "Save K and V per layer as .npy (bf16)", "Print the shapes and check them"],
                ["`model/capture_kv.py` saves files with the expected shapes"],
                CLAUDE,
            )),
            ("M0: Capture a WikiText-2 dataset", 4, ["research"], body(
                "Scale the capture to a few hundred WikiText-2 prompts, plus MLP activations.",
                ["Forward hooks in PyTorch", "Keeping data size under control"],
                "One prompt isn't enough to trust a statistic.",
                ["Loop over WikiText-2 prompts", "Hook the MLP activations", "Save per layer and head"],
                ["A dataset folder plus a short README of what's in it"],
                CLAUDE,
            )),
            ("M0: Plot distributions and outliers", 6, ["research"], body(
                "Plot value histograms and per-channel and per-token ranges for K and V.",
                ["Reading log-scale histograms", "Spotting outlier channels"],
                "This tells you whether a block should run along tokens or along channels.",
                ["Histogram per layer", "Per-channel max-abs heatmap", "Per-token max-abs heatmap",
                 "Compare K vs V"],
                ["Figures in docs/figures/", "Is the 'keys have outlier channels' claim true? Answer it"],
            )),
            ("M0: Measure neighbour similarity", 4, ["research"], body(
                "Measure how similar neighbouring values are across tokens and across channels.",
                ["Correlation and delta statistics", "Why small deltas compress well with entropy coding"],
                "Decides whether the M5 delta + Rice stage is worth building.",
                ["Compute deltas along tokens and along channels", "Plot delta histograms",
                 "Estimate entropy in bits per value"],
                ["A plot plus one number: estimated bits per value after delta"],
            )),
            ("M0: BFP error sweep in Python", 6, ["research"], body(
                "Sweep block size B and bits N for BFP on real K and V, and measure the error.",
                ["Trading compression ratio against error", "MSE vs cosine similarity"],
                "Picks the default B and N for the hardware with evidence.",
                ["B in {8, 16, 32}, N in {4, 8}", "Blocks along tokens vs along channels",
                 "Report MSE and cosine per setting"],
                ["A table in LOG.md and a recommended default for K and for V"],
            )),
            ("M0: Write the data summary", 2, ["research", "docs"], body(
                "Write a one-page summary of what the data looks like and which schemes it favours.",
                ["Writing an engineering conclusion backed by numbers"],
                "This becomes the first section of the blog post.",
                ["Summarise the plots", "State your recommendation for B, N and block shape"],
                ["A one-page entry in LOG.md"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M1
    dict(
        title="Epic: M1 Streaming foundations",
        milestone="M1 Streaming",
        labels=["rtl", "verification"],
        body=body(
            "Build the streaming building blocks and the cocotb test library every later block reuses.",
            ["AXI4-Stream valid/ready and backpressure", "Skid buffers and registered ready",
             "Constrained-random testing, scoreboards, assertions", "Formal proofs with SymbiYosys"],
            "Every block in the engine talks valid/ready. Get it right once, then reuse it.",
            ["Finish the stories below"],
            ["Tests pass under random backpressure", "The formal proof passes", "CI is green"],
        ),
        stories=[
            ("M1: Learn valid/ready and skid buffers", 2, ["rtl"], body(
                "Understand the AXI4-Stream handshake and why a skid buffer is needed.",
                ["A transfer happens only when valid and ready are both high",
                 "Why combinational ready chains kill timing",
                 "How 2 entries let ready be registered with no bubbles"],
                "You'll design every module around this handshake.",
                ["Read Claude's explainer", "Draw the waveform for a stall by hand",
                 "Explain back: what goes wrong with only 1 entry?"],
                ["You can draw a stall waveform from memory"],
            )),
            ("M1: Write skid_buffer.sv", 4, ["rtl", "you-write"], body(
                "A 2-entry skid buffer with a registered ready.",
                ["Writing clean synthesizable SystemVerilog", "Separating the datapath from the control FSM"],
                "First real RTL. It gets used between every pipeline stage.",
                ["Agree on the ports with Claude", "Write the RTL", "Lint clean with Verilator and Verible",
                 "Get a review and fix the comments"],
                ["Lint clean, reviewed, and passes the test story below"],
                YOU,
            )),
            ("M1: cocotb AXI-Stream library", 4, ["verification"], body(
                "A shared driver, monitor, random-backpressure generator and scoreboard.",
                ["Driver / monitor / scoreboard split", "Random backpressure with an adjustable probability",
                 "Why the reference model and the DUT must never share code"],
                "Every later test reuses this, so it pays back many times.",
                ["Driver", "Monitor", "Backpressure", "Scoreboard", "Read it and explain each part back"],
                ["Used by the skid buffer test with no copy-paste"],
                CLAUDE,
            )),
            ("M1: Test the skid buffer under backpressure", 2, ["verification"], body(
                "Run the skid buffer with random valid and random ready.",
                ["Why directed tests miss handshake bugs"],
                "Backpressure bugs are the most common streaming bug.",
                ["10k beats at ready probability 0.1, 0.5 and 0.9", "Check order and count in the scoreboard"],
                ["All runs pass, in CI"],
            )),
            ("M1: Handshake assertions (SVA)", 3, ["verification"], body(
                "Assertions: valid holds until the transfer, data stays stable while stalled, nothing is lost or duplicated.",
                ["SystemVerilog assertion syntax", "Which assertions Verilator supports"],
                "Assertions catch bugs at the cycle they happen, not 1000 cycles later.",
                ["Write the properties", "Bind them to the skid buffer", "Break the RTL on purpose and watch one fire"],
                ["Assertions run in simulation and fire on a planted bug"],
            )),
            ("M1: Formal proof of the skid buffer", 4, ["verification"], body(
                "Prove with SymbiYosys that the skid buffer never drops, duplicates or breaks the handshake.",
                ["Bounded model checking vs k-induction", "Assume vs assert", "Reading a counterexample trace"],
                "A proof covers every input sequence, not just the ones you thought of.",
                ["Write the .sby file", "Prove with BMC, then induction", "Plant a bug and read the trace"],
                ["`sby` passes, and runs in CI"],
            )),
            ("M1: Write axis_fifo.sv", 5, ["rtl", "you-write"], body(
                "A FIFO with parameterized depth and full and empty flags, plus its test.",
                ["Read and write pointers with a wrap bit", "Why the depth must be sized from latency"],
                "Used to absorb bursts and in the FPGA top level.",
                ["Write the RTL", "Reuse the cocotb library for the test", "Test depths 2, 4 and 16"],
                ["Passes under random backpressure for every depth"],
                YOU,
            )),
        ],
    ),
    # ------------------------------------------------------------------ M2
    dict(
        title="Epic: M2 Block floating point encoder and decoder",
        milestone="M2 BFP engine",
        labels=["rtl", "verification"],
        body=body(
            "The core engine: a BFP8/BFP4 encoder and decoder that accept one 16-value block per clock, bit-exact with Python.",
            ["Block floating point and the bf16 format",
             "Round-to-nearest-even with guard, round and sticky bits",
             "Max-reduction trees, barrel shifters, pipelining for timing"],
            "This is the resume line. Everything else exists to feed it or show it off.",
            ["Finish the stories below"],
            ["Encoder, decoder and round trip are bit-exact",
             "One block per cycle without backpressure", "Round-trip error on real KV data reported"],
        ),
        stories=[
            ("M2: Write the BFP format spec", 3, ["docs"], body(
                "Decide and write down every special case in spec.md before any RTL.",
                ["bf16 fields: 1 sign, 8 exponent, 7 mantissa", "Zeros, subnormals, inf and NaN",
                 "Why saturating on rounding overflow is a design choice"],
                "If the spec is vague, the RTL and Python will disagree and both will look right.",
                ["Zeros and the all-zero block", "Subnormals (flush to zero?)", "Inf and NaN",
                 "Rounding overflow", "Bit layout of the 136-bit and 72-bit outputs"],
                ["spec.md answers every case with an example"],
            )),
            ("M2: Work five BFP encodes by hand", 2, ["research"], body(
                "Encode five small blocks on paper, including a halfway tie and a rounding overflow.",
                ["What guard, round and sticky bits are", "Why ties go to the even value"],
                "If you can do it on paper, you can write it in RTL.",
                ["A normal block", "One big outlier", "An exact tie", "A rounding overflow", "An all-zero block"],
                ["Your answers match the golden model"],
            )),
            ("M2: Golden model in formats.py", 6, ["research", "verification"], body(
                "Bit-exact Python for bf16 helpers and BFP encode and decode.",
                ["Writing a reference model with integer bit operations, not floats",
                 "Why the golden model has to be the simplest code you can write"],
                "CLAUDE.md rule 3: bit-exact or it's broken.",
                ["bf16 pack and unpack", "Encode with round-to-nearest-even and saturation", "Decode",
                 "Unit tests from your hand-worked examples"],
                ["Matches all five hand examples"],
                CLAUDE,
            )),
            ("M2: Write max_tree.sv", 4, ["rtl", "you-write"], body(
                "A 4-level comparison tree that finds the largest exponent of 16 values.",
                ["Reduction trees: depth log2(B) instead of B", "Where to put pipeline registers"],
                "The shared exponent is the first thing the encoder needs.",
                ["Parameterize on B", "Make zeros not count", "Unit test against Python"],
                ["Bit-exact over 1M random inputs"],
                YOU,
            )),
            ("M2: Write align_round.sv", 8, ["rtl", "you-write"], body(
                "Barrel shift each mantissa right by (E − exponent), collect guard, round and sticky bits, round to nearest-even and saturate.",
                ["Barrel shifters: log2 stages of muxes", "Computing sticky as an OR of the shifted-out bits",
                 "Rounding overflow and saturation"],
                "This is where almost all the bugs will be. The corner cases matter.",
                ["Shifter", "Guard, round and sticky", "Round-to-nearest-even", "Saturate",
                 "Directed tests: ties, max shift, overflow"],
                ["Bit-exact on every directed corner case and 1M random values"],
                YOU,
            )),
            ("M2: Write bfp_encoder.sv pipeline", 8, ["rtl", "you-write"], body(
                "Join unpack, max tree, align/round and pack into a valid/ready pipeline taking one block per cycle.",
                ["Pipelines that can stall: global enable vs per-stage skid buffers",
                 "Parameterizing on N and B"],
                "Turns working pieces into a streaming engine.",
                ["Stage 1: unpack and max", "Stage 2: shift", "Stage 3: round and pack",
                 "valid/ready on both sides", "Lint and review"],
                ["One block per cycle with ready held high"],
                YOU,
            )),
            ("M2: Encoder test, 10M random blocks", 6, ["verification"], body(
                "Directed corners plus at least 10 million random blocks and real KV data, compared bit for bit.",
                ["Constrained-random stimulus: biasing toward corner cases", "Functional coverage bins"],
                "10M vectors is what lets you say 'bit-exact' in an interview.",
                ["Directed cases", "Random with biased exponents", "Real KV blocks from M0",
                 "Coverage: ties, overflow, zeros, max shift"],
                ["10M+ blocks pass and every coverage bin is hit"],
            )),
            ("M2: Write bfp_decoder.sv", 6, ["rtl", "you-write"], body(
                "Turn a BFP block back into 16 bf16 values.",
                ["Normalizing: leading-zero count and left shift", "Rebuilding the exponent"],
                "Compression is only useful if you can read the data back.",
                ["Leading-zero counter", "Normalize and rebuild bf16", "Handle zeros", "Test against Python"],
                ["Bit-exact over 10M blocks"],
                YOU,
            )),
            ("M2: Round trip and error on real KV", 4, ["verification", "research"], body(
                "Run encoder → decoder on real KV data and report MSE and cosine similarity.",
                ["What 'lossy but bit-exact' means: the error is known, not random"],
                "The accuracy half of the resume line.",
                ["Round trip in RTL", "Compare with Python", "Report MSE and cosine for K and V"],
                ["A results table in LOG.md"],
            )),
            ("M2: Perplexity with compressed KV", 6, ["research"], body(
                "Hook the model's attention so K and V pass through the golden model, and measure WikiText-2 perplexity.",
                ["How to patch a Hugging Face attention layer", "Perplexity as an end-to-end metric"],
                "MSE says the numbers moved. Perplexity says whether the model cares.",
                ["Write evaluate.py", "Baseline bf16", "BFP8", "BFP4"],
                ["Perplexity change for BFP8 and BFP4 in LOG.md"],
                CLAUDE,
            )),
            ("M2: Quick synthesis check with Yosys", 2, ["rtl"], body(
                "Synthesize the encoder with Yosys for a first look at area and logic depth.",
                ["Reading a Yosys stat report"],
                "Measure everything: catches a bad structure before Vivado.",
                ["Synth script", "Record cells and depth"],
                ["Numbers in LOG.md"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M3
    dict(
        title="Epic: M3 Gearbox and packed output",
        milestone="M3 Gearbox",
        labels=["rtl", "verification"],
        body=body(
            "Pack 136-bit or 72-bit blocks into a 64-bit word stream and unpack them again, at full rate.",
            ["Width conversion when widths don't divide evenly", "tlast, padding and tkeep"],
            "Memory buses are fixed width. This is what makes the compression real on the wire.",
            ["Finish the stories below"],
            ["bf16 → encoder → gearbox → 64-bit words → reverse gearbox → decoder → bf16 is bit-exact",
             "Measured compression ratio matches theory"],
        ),
        stories=[
            ("M3: Learn width conversion", 2, ["rtl"], body(
                "Work through 136 → 64 on paper: how many bits are left over after each beat.",
                ["Accumulator-based gearboxes", "Why 136-bit input needs about 2.1 output beats per block, and what that does to throughput"],
                "Getting the arithmetic right first saves days of debugging.",
                ["Draw 4 blocks going through", "Work out the buffer size", "Work out the end-of-packet padding"],
                ["A worked example in LOG.md"],
            )),
            ("M3: Write gearbox.sv (pack)", 8, ["rtl", "you-write"], body(
                "Pack variable-width blocks into 64-bit words with tlast, padding and tkeep.",
                ["Bit accumulators with a shifter", "Applying backpressure upstream when full"],
                "Core datapath skill, and it comes back in the M5 bit packer.",
                ["Accumulator", "Output a word when 64 bits are ready", "Flush on tlast with tkeep",
                 "Lint and review"],
                ["Passes the test story under backpressure"],
                YOU,
            )),
            ("M3: Write the reverse gearbox (unpack)", 6, ["rtl", "you-write"], body(
                "Turn 64-bit words back into 136-bit or 72-bit blocks.",
                ["Unpacking is the mirror image, with different stall conditions"],
                "The decoder needs whole blocks.",
                ["Accumulate words", "Emit a block when enough bits arrive", "Drop padding at tlast"],
                ["Passes the test story under backpressure"],
                YOU,
            )),
            ("M3: Gearbox tests", 4, ["verification"], body(
                "Random packet lengths, random backpressure, and checks on padding and tkeep.",
                ["Testing packet boundaries"],
                "End-of-packet is where gearboxes break.",
                ["Packet lengths 1 to 64 blocks", "Both modes (BFP8 and BFP4)", "Check tkeep on the last word"],
                ["All pass in CI"],
            )),
            ("M3: Full-chain integration test", 4, ["verification"], body(
                "Run the whole chain end to end and measure the compression ratio.",
                ["Integration testing vs unit testing"],
                "Proves the pieces fit and the ratio is real.",
                ["Top-level test bench", "Real KV data", "Count bytes in and out"],
                ["Bit-exact, and the ratio matches 1.88× / 3.56× (minus padding)"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M4
    dict(
        title="Epic: M4 Registers, counters and FPGA",
        milestone="M4 FPGA",
        labels=["rtl", "fpga"],
        body=body(
            "Add control registers and performance counters, then run the engine at full rate on an Artix-7 board.",
            ["AXI-Lite registers", "Performance counters", "Timing closure in Vivado"],
            "Hardware on a board with a measured GB/s figure is what makes the project credible.",
            ["Finish the stories below"],
            ["Correct checksum on the board", "Measured GB/s = block size × clock",
             "Utilization and timing reports in docs/"],
        ),
        stories=[
            ("M4: Confirm the board and install Vivado", 3, ["fpga", "infra"], body(
                "Confirm the Arty A7-100T (or similar) and get a blinky running.",
                ["The Vivado flow: synth, implement, bitstream"],
                "Board problems found early don't block you later.",
                ["Confirm the board", "Install Vivado", "Blink an LED"],
                ["An LED blinks"],
            )),
            ("M4: Write csr_axil.sv", 6, ["rtl", "you-write"], body(
                "An AXI-Lite register block: mode (BFP8, BFP4, bypass), block size, enable, status, error.",
                ["AXI-Lite's five channels", "Register maps and read-only vs write-one-to-clear bits"],
                "Every real accelerator is controlled through registers like these.",
                ["Implement the map from CLAUDE.md section 8", "cocotb test of reads and writes"],
                ["All registers read back correctly"],
                YOU,
            )),
            ("M4: Write perf_counters.sv", 3, ["rtl", "you-write"], body(
                "Counters for bytes in and out, active, stall and idle cycles, and saturated blocks.",
                ["Counting from the handshake signals", "Counter width and overflow"],
                "Gives you measured numbers, not just theory.",
                ["Counters", "Connect to the CSRs", "Test against expected counts"],
                ["Counts match the testbench exactly"],
                YOU,
            )),
            ("M4: kvc_top.sv integration", 6, ["rtl", "verification"], body(
                "Join encoder, decoder, gearboxes, registers and counters with mode select.",
                ["Top-level integration and bypass paths"],
                "One module to drop onto the FPGA.",
                ["Wire it up", "Bypass mode", "Test every mode"],
                ["All modes pass bit-exact"],
            )),
            ("M4: Formal proof for registers and counters", 4, ["verification"], body(
                "Prove the CSR and counters never break the streaming handshake.",
                ["Formal on a bigger design: abstraction and assumptions"],
                "Control logic is a classic source of handshake bugs.",
                ["Properties", "Run sby", "Add to CI"],
                ["Proof passes"],
            )),
            ("M4: FPGA top level with BRAM and checksum", 8, ["fpga", "rtl"], body(
                "Preload real KV vectors into BRAM, run the engine at full rate into a second BRAM, and compute a checksum.",
                ["Inferring block RAM", "Initializing BRAM from a file"],
                "Running from BRAM shows full throughput with no host bottleneck.",
                ["Input BRAM", "Output BRAM", "Checksum", "Done flag on an LED"],
                ["Checksum matches the Python value in simulation"],
            )),
            ("M4: UART readout and host script", 3, ["fpga"], body(
                "Read the counters and checksum over UART with a small Python script.",
                ["A simple UART register bridge", "pyserial"],
                "Gets the measured numbers off the board.",
                ["UART bridge", "Python script", "Print GB/s"],
                ["The script prints counters from the board"],
                CLAUDE,
            )),
            ("M4: Timing closure in Vivado", 8, ["fpga"], body(
                "Close timing at 150 MHz, then push higher and record Fmax.",
                ["Reading timing reports: WNS, critical path",
                 "Fixing paths with pipelining and retiming", "Basic floorplanning"],
                "Fmax × bytes per cycle is the throughput number.",
                ["Constraints (.xdc)", "Meet 150 MHz", "Push higher", "Save utilization and timing reports"],
                ["WNS ≥ 0 at the final clock", "LUTs, FFs, BRAM and DSP in docs/"],
            )),
            ("M4: On-board demo", 3, ["fpga"], body(
                "Run the full demo on the board and record the result.",
                ["Debugging on real hardware"],
                "The headline result.",
                ["Program the board", "Check the checksum", "Record GB/s", "Take a photo or video"],
                ["Correct checksum and a measured GB/s in LOG.md"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M5
    dict(
        title="Epic: M5 Lossless delta + Golomb-Rice stage",
        milestone="M5 Rice (stretch)",
        labels=["rtl", "stretch"],
        body=body(
            "Add a lossless entropy-coding stage after BFP and measure the extra compression.",
            ["Golomb-Rice coding", "Variable-length bitstreams in hardware", "Worst-case throughput and expansion"],
            "Shows you can handle variable-length data, which is a much harder hardware problem.",
            ["Finish the stories below"],
            ["Bit-exact lossless round trip", "Compression measured on real data",
             "Fmax and area compared with BFP alone"],
        ),
        stories=[
            ("M5: Delta + Rice experiments in Python", 6, ["research", "stretch"], body(
                "Try delta coding and Golomb-Rice on BFP output and sweep the parameter k.",
                ["How Rice codes work: unary quotient plus k-bit remainder", "Choosing k"],
                "Only build the hardware if the numbers justify it.",
                ["Per-channel token deltas", "Exponent deltas", "Sweep k", "Plot bits per value"],
                ["A go / no-go decision in LOG.md"],
            )),
            ("M5: Write rice_encoder.sv", 8, ["rtl", "you-write", "stretch"], body(
                "Encode values as Rice codes, one block per cycle.",
                ["Generating variable-length codes in parallel"],
                "The core of the lossless stage.",
                ["Code generation", "Escape for values that don't compress", "Test against Python"],
                ["Bit-exact"],
                YOU,
            )),
            ("M5: Write bit_packer.sv", 8, ["rtl", "you-write", "stretch"], body(
                "Pack variable-length codes into 64-bit words with a barrel shifter and accumulator.",
                ["Variable-width accumulation", "Backpressure when output can't keep up"],
                "A harder version of the M3 gearbox.",
                ["Accumulator", "Shifter", "Flush", "Tests under backpressure"],
                ["Bit-exact under backpressure"],
                YOU,
            )),
            ("M5: Rice decoder and lossless round trip", 10, ["rtl", "verification", "stretch"], body(
                "Decode the bitstream and prove the round trip is lossless.",
                ["Why decoding variable-length codes is serial, and how to speed it up"],
                "Lossless means every bit comes back.",
                ["Decoder", "Round-trip test on real data"],
                ["Bit-exact lossless round trip"],
                YOU,
            )),
            ("M5: Compare with BFP alone", 3, ["research", "stretch"], body(
                "Compare compression, Fmax and area with and without the Rice stage.",
                ["Making a cost / benefit argument"],
                "Tells you whether the extra hardware is worth it.",
                ["Collect numbers", "Write the comparison"],
                ["A table in LOG.md"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M6
    dict(
        title="Epic: M6 ASIC flow",
        milestone="M6 ASIC (optional)",
        labels=["asic", "stretch"],
        body=body(
            "Run the BFP encoder through an open-source ASIC flow and report area, timing and power.",
            ["Yosys and OpenROAD via LibreLane", "Standard cells, placement, routing, sign-off"],
            "Shows you understand silicon cost, not just FPGA LUTs.",
            ["Finish the stories below"],
            ["Area, timing and power numbers in docs/"],
        ),
        stories=[
            ("M6: LibreLane run on SKY130", 8, ["asic", "stretch"], body(
                "Push the BFP encoder through LibreLane and read the reports.",
                ["The RTL-to-GDS steps", "Reading area, timing and power reports"],
                "Turns 'I built it on an FPGA' into 'I know what it costs in silicon'.",
                ["Config file", "Run the flow", "Fix any violations", "Record area, timing and power"],
                ["A clean run and numbers in docs/"],
            )),
            ("M6: Tiny Tapeout submission", 12, ["asic", "stretch"], body(
                "Submit a reduced BFP8 (B = 8, narrow interface) to a Tiny Tapeout shuttle.",
                ["Fitting a design into a tile", "Tapeout checklists"],
                "Real silicon with your name on it.",
                ["Check tinytapeout.com/runs for deadlines", "Narrow the interface", "Fit the tile", "Submit"],
                ["Submission accepted"],
            )),
        ],
    ),
    # ------------------------------------------------------------------ M7
    dict(
        title="Epic: M7 Write-up",
        milestone="M7 Write-up",
        labels=["docs"],
        body=body(
            "Turn the log and the numbers into a public README and a short blog post.",
            ["Explaining hardware trade-offs to a non-hardware reader"],
            "A project nobody can read about doesn't help your career.",
            ["Finish the stories below"],
            ["README and post published"],
        ),
        stories=[
            ("M7: README with diagram and results", 6, ["docs"], body(
                "Motivation, an architecture diagram, results tables and graphs.",
                ["Writing for a recruiter who has 60 seconds"],
                "The README is what people actually see.",
                ["Diagram", "Results table", "How to run", "Graphs from M0 and M2"],
                ["README is complete and every number is real"],
            )),
            ("M7: Blog or LinkedIn post", 4, ["docs"], body(
                "\"What compresses in an LLM's KV cache, and what it costs in hardware.\"",
                ["Telling an engineering story"],
                "Gets the work seen.",
                ["Draft from LOG.md", "Get feedback", "Publish"],
                ["Published"],
            )),
            ("M7: Fill in the resume line", 1, ["docs"], body(
                "Replace X, Y, Z and W in the resume line with measured numbers.",
                ["Stating results precisely"],
                "Real numbers are the whole point.",
                ["Compression ratio", "Perplexity change", "Fmax", "GB/s"],
                ["The resume line has no placeholders"],
            )),
        ],
    ),
]


def epic_hours(epic):
    return sum(s[1] for s in epic["stories"])


if __name__ == "__main__":
    total = 0
    for e in EPICS:
        h = epic_hours(e)
        total += h
        print(f"{h:4d} h  {e['title']}  ({len(e['stories'])} stories)")
    print(f"{total:4d} h  total")
