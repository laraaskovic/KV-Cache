module axis_fifo #(
    parameter int W     = 256,
    parameter int DEPTH = 4            // must be a power of 2
) (
    input  logic         clk,
    input  logic         rst_n,
    input  logic [W-1:0] s_data,
    input  logic         s_valid,
    output logic         s_ready,
    output logic [W-1:0] m_data,
    output logic         m_valid,
    input  logic         m_ready,
    output logic         full,
    output logic         empty
);

    localparam int AW = $clog2(DEPTH);      

    logic [W-1:0] mem [DEPTH];               // the slots
    logic [AW:0]  wr_ptr, rd_ptr;            // AW+1 bits: index + wrap bit

    assign empty = (wr_ptr == rd_ptr); 
    assign full    = wr_ptr[AW] != rd_ptr[AW] && wr_ptr[AW-1:0] == rd_ptr[AW-1:0];                    // section 3: compare [AW] and [AW-1:0] separately
    assign s_ready = !full;                    // in terms of full
    assign m_valid = !empty;                    // in terms of empty
    assign m_data  = mem[rd_ptr[AW-1:0]];               // the beat at the read pointer

    always_ff @(posedge clk) begin
        if (!rst_n) begin
            wr_ptr <= 0;
            rd_ptr <= 0;
        end else begin
            if (s_valid && s_ready) begin  // a beat arrives
                mem[wr_ptr[AW-1:0]] <= s_data;
                wr_ptr   <= wr_ptr + 1;
            end
            if (m_valid && m_ready) begin  // a beat leaves
                rd_ptr   <= rd_ptr + 1;
            end
        end
    end

endmodule
