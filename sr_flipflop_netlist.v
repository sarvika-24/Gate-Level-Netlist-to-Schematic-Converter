module sr_flipflop (
    input S,
    input R,
    input CLK,
    output Q,
    output QBAR
);

    wire Sbar, Rbar;
    wire N1, N2;

    // Gate the inputs with the clock
    NAND2X1 U1 (.A(S), .B(CLK), .Y(Sbar));
    NAND2X1 U2 (.A(R), .B(CLK), .Y(Rbar));

    // Cross-coupled NAND latch
    NAND2X1 U3 (.A(Sbar), .B(QBAR), .Y(Q));
    NAND2X1 U4 (.A(Rbar), .B(Q),    .Y(QBAR));

endmodule
