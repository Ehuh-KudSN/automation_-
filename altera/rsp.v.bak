module rsp (
    input  wire [2:0] Q,
    output reg  [2:0] Y
);
    always @(*) begin
        case (Q)
            3'd7: Y = 3'b001; // 1
            3'd6: Y = 3'b010; // 2
            3'd5: Y = 3'b010; // 2
            3'd4: Y = 3'b011; // 3
            3'd3: Y = 3'b011; // 3
            3'd2: Y = 3'b010; // 2
            3'd1: Y = 3'b010; // 2
            3'd0: Y = 3'b001; // 1
            default: Y = 3'b000;
        endcase
    end
endmodule