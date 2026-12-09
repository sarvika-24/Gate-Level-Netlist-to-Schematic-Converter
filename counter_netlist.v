module up_counter (
    input CLK,
    input RESET,
    output Q0,
    output Q1,
    output Q2,
    output Q3
);

    wire D0, D1, D2, D3;
    wire NQ0, NQ1, NQ2, NQ3;
    wire T1, T2;

    // Toggle logic for each counter bit
    NOT1X1 U1 (.A(Q0), .Y(D0));

    XOR2X1 U2 (.A(Q1), .B(Q0), .Y(D1));

    AND2X1 U3 (.A(Q0), .B(Q1), .Y(T1));
    XOR2X1 U4 (.A(Q2), .B(T1), .Y(D2));

    AND2X1 U5 (.A(Q0), .B(Q1), .Y(T2));
    AND2X1 U6 (.A(T2), .B(Q2), .Y(T2));
    XOR2X1 U7 (.A(Q3), .B(T2), .Y(D3));

    // D flip-flops with active-high reset
    DFFR_X1 FF0 (.D(D0), .CK(CLK), .RN(RESET), .Q(Q0));
    DFFR_X1 FF1 (.D(D1), .CK(CLK), .RN(RESET), .Q(Q1));
    DFFR_X1 FF2 (.D(D2), .CK(CLK), .RN(RESET), .Q(Q2));
    DFFR_X1 FF3 (.D(D3), .CK(CLK), .RN(RESET), .Q(Q3));

endmodule
