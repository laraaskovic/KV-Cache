// Formal properties for skid_buffer. Included INSIDE the module, only when
// FORMAL is defined (SymbiYosys defines it; Verilator, Icarus and Vivado don't),
// so it can see internal signals like skid_valid and skid_data.
//
// The solver drives every input of the module freely, every cycle. `assume`
// restricts the inputs to what a legal upstream/downstream would do. `assert`
// states what the skid buffer guarantees. SymbiYosys searches for ANY input
// sequence that breaks an assert.
//
// Trick for checking data: the design never looks at the data bits, it only
// stores and moves them. So we feed it a counter: beat number n carries the
// value n. If beats come out as 0, 1, 2, 3 ... with nothing skipped or
// repeated, then no beat was lost, duplicated, reordered or corrupted.

// ---- reference model: count beats in and out ------------------------------------
logic [W-1:0] f_n_in, f_n_out;        // beats accepted / delivered so far (wraps; fine)
logic [W-1:0] f_occupancy;            // beats currently stored
logic         f_out_fire;

assign f_out_fire  = m_valid && m_ready;
assign f_occupancy = f_n_in - f_n_out;

always_ff @(posedge clk) begin
    if (!rst_n) begin
        f_n_in  <= '0;
        f_n_out <= '0;
    end else begin
        if (in_fire)    f_n_in  <= f_n_in + 1'b1;
        if (f_out_fire) f_n_out <= f_n_out + 1'b1;
    end
end

// ---- start in reset ---------------------------------------------------------------
logic f_past_valid = 1'b0;            // false only in the very first cycle
always_ff @(posedge clk) f_past_valid <= 1'b1;

always_comb if (!f_past_valid) assume (!rst_n);

// ---- assumptions: upstream obeys AXI-Stream ---------------------------------------
// A1: beat number n carries data n (the counter trick).
always_comb if (s_valid) assume (s_data == f_n_in);

// A2: once s_valid is high it stays high until the beat is accepted.
always_ff @(posedge clk)
    if (f_past_valid && $past(rst_n) && rst_n && $past(s_valid && !s_ready))
        assume (s_valid);

// ---- assertions: what the skid buffer guarantees ------------------------------------
always_comb begin
    if (f_past_valid && rst_n) begin
        // P1: beats come out in order, none lost, none duplicated, none corrupted.
        if (m_valid) assert (m_data == f_n_out);

        // P2: never holds more than 2 beats.
        assert (f_occupancy <= 2);

        // P3: m_valid is high exactly when something is stored.
        assert (m_valid == (f_occupancy != 0));

        // P4: s_ready is low exactly when both slots are full, so no beat is
        //     refused while there is room (no needless stalls).
        assert (s_ready == (f_occupancy != 2));

        // P5: the impossible state never happens: skid full while output empty.
        assert (!(skid_valid && !m_valid));

        // P6: when the skid register is full, it holds the NEXT beat after the one
        //     at the output. Needed for the induction step (see the note below).
        if (skid_valid) assert (skid_data == f_n_out + 1'b1);
    end
end

// P7: once m_valid is high it stays high, with the same data, until taken.
always_ff @(posedge clk)
    if (f_past_valid && $past(rst_n) && rst_n && $past(m_valid && !m_ready)) begin
        assert (m_valid);
        assert (m_data == $past(m_data));
    end

// ---- covers: show the interesting cases can actually happen -------------------------
// If an assumption were too strict, these would be unreachable and the asserts
// above would pass for a meaningless reason (a "vacuous" proof).
always_comb if (f_past_valid && rst_n) begin
    cover (f_occupancy == 2);                    // the skid register fills
    cover (f_occupancy == 2 && m_ready);         // and drains
    cover (in_fire && f_out_fire);               // one in, one out, same cycle
end

// Why P6 exists (k-induction):
// `prove` mode does two things. The base case checks every input sequence for
// `depth` cycles starting from reset. The induction step starts from ANY state
// where the asserts held for `depth` cycles in a row, even states that can never
// be reached from reset, and checks the next cycle too. Without P6 the solver can
// start with garbage in the skid register (nothing else talks about it), hold
// m_ready low for `depth` cycles, then release it and watch the garbage come out,
// failing P1. P6 rules that unreachable state out. Adding true facts about
// internal state so induction passes is called "strengthening the invariant".
