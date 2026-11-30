// Hello-world DUT: an 8-bit counter with enable. Only used to check the toolchain.
module counter (
    input  logic       clk,
    input  logic       rst_n,   // active-low synchronous reset
    input  logic       en,
    output logic [7:0] count
);
    always_ff @(posedge clk) begin
        if (!rst_n)  count <= '0;
        else if (en) count <= count + 8'd1;
    end
endmodule
