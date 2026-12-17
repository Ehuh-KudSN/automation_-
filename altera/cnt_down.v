module cnt_down (
    input  wire       C,   // синхросигнал (B13)
    input  wire       R,   // установка в 7 (тумблер SW0)
    output reg  [2:0] Q
);
    always @(posedge C or posedge R) begin
        if (R)
            Q <= 3'd7;
        else if (Q == 3'd0)
            Q <= 3'd7;
        else
            Q <= Q - 1'b1;
    end
endmodule