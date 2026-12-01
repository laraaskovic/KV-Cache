module skid_buffer #(
    parameter int W = 256              // data width; to carry tlast, send {tlast, tdata}
) (
    input  logic         clk,
    input  logic         rst_n,        // active-low, synchronous
    input  logic [W-1:0] s_data,
    input  logic         s_valid,
    output logic         s_ready,      // flop output: no path from m_ready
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
            m_valid    <= skid_valid || in_fire;   // from skid (case 8), from input (2, 4), else empty (1, 3)
            skid_valid <= 1'b0;                    // the skid beat (if any) moved to the output
        end else begin
            skid_valid <= skid_valid || in_fire;   // catch a new beat (6) or hold (7)
        end
    end

    // Datapath: no reset needed; the valid bits say whether the data means anything.
    always_ff @(posedge clk) begin
        if (out_free)
            m_data <= skid_valid ? skid_data : s_data;
        if (in_fire && !out_free)                  // only case 6: saves switching power
            skid_data <= s_data;
    end

endmodule