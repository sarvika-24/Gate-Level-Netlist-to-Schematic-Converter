module full_adder (
    input A,
    input B,
    input CIN,
    output SUM,
    output COUT
);

    wire n1, n2, n3;

    // Sum calculation
    XOR2X1 U1 (.A(A),  .B(B),  .Y(n1));
    XOR2X1 U2 (.A(n1), .B(CIN), .Y(SUM));

    // Carry calculation
    AND2X1 U3 (.A(A),  .B(B),  .Y(n2));
    AND2X1 U4 (.A(n1), .B(CIN), .Y(n3));
    OR2X1  U5 (.A(n2), .B(n3), .Y(COUT));

endmodule
