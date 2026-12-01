// skid_buffer: a 2-entry AXI4-Stream register slice with a registered ready.
//
// Why: s_ready comes straight from a flop, so there is no combinational path from
// m_ready to s_ready. That breaks long ready chains in a pipeline. Because s_ready
// is one cycle late, one extra beat can arrive while the output is stalled; the
// skid register catches it. Full throughput: 1 beat per cycle when nothing stalls.
//
// States (m_valid, skid_valid):
//   EMPTY (0,0)  ONE (1,0)  TWO (1,1)    (0,1) is impossible.
// s_ready = 1 in EMPTY and ONE, 0 in TWO.

module skid_buffer #(
    parameter int W = 256              // data width; to carry tlast, send {tlast, tdata}
) (
    input  logic         clk,
    input  logic         rst_n,        // active-low, synchronous

    // input side
    input  logic [W-1:0] s_data,
    input  logic         s_valid,
    output logic         s_ready,      // flop output: no path from m_ready

    // output side
    output logic [W-1:0] m_data,       // flop output
    output logic         m_valid,      // flop output
    input  logic         m_ready
);

    logic [W-1:0] skid_data;
    logic         skid_valid;

    logic in_fire;    // a beat arrives this cycle
    logic out_free;   // the output register can load this cycle (empty, or its beat is leaving)

    assign s_ready  = !skid_valid;
    assign in_fire  = s_valid && s_ready;
    assign out_free = !m_valid || m_ready;

    // Control: valid bits, with reset.
    always_ff @(posedge clk) begin
        if (!rst_n) begin
            m_valid    <= 1'b0;
            skid_valid <= 1'b0;
        end else if (out_free) begin
            // Output loads from the skid register if it is full (case 8),
            // otherwise from the input (cases 2, 4), otherwise goes empty (cases 1, 3).
            m_valid    <= skid_valid || in_fire;
            // Whatever was in the skid register has moved to the output.
            skid_valid <= 1'b0;
        end else begin
            // Output is stuck (m_valid && !m_ready), so m_valid stays 1.
            // A beat that arrives now goes into the skid register (case 6);
            // a full skid register holds (case 7); otherwise it stays empty (case 5).
            skid_valid <= skid_valid || in_fire;
        end
    end

    // Datapath: no reset needed; the valid bits say whether the data means anything.
    always_ff @(posedge clk) begin
        if (out_free) begin
            m_data <= skid_valid ? skid_data : s_data;
        end
        // Capture only in case 6, so the 256 skid flops don't toggle every cycle.
        if (in_fire && !out_free) begin
            skid_data <= s_data;
        end
    end

`ifdef FORMAL
    // Formal properties (formal/skid_buffer.sby). Not seen by simulation or synthesis.
    `include "skid_buffer_props.svh"
`endif

endmodule
