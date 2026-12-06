# External I/O timing requirements: tt_um_archbsc_tinymac (clock period 40 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | unconnected / no register path | | | |
| rst_n | 9.24 [max_ss_125C_3v00] | 4.87 | -0.88 | _818_/RN |
| ui_in[0] | 13.02 [max_ss_125C_3v00] | 6.56 | -0.02 | _822_/D |
| ui_in[1] | 17.72 [max_ss_125C_3v00] | 13.01 | -9.46 | uo_out[5] |
| ui_in[2] | 11.75 [max_ss_125C_3v00] | 10.06 | -8.58 | uo_out[6] |
| ui_in[3] | unconnected / no register path | | | |
| ui_in[4] | unconnected / no register path | | | |
| ui_in[5] | unconnected / no register path | | | |
| ui_in[6] | 13.70 [max_ss_125C_3v00] | 6.92 | -0.88 | _822_/D |
| ui_in[7] | 14.18 [max_ss_125C_3v00] | 7.21 | -0.91 | _822_/D |
| uio_in[0] | 28.81 [max_ss_125C_3v00] | 14.39 | -1.57 | _823_/D |
| uio_in[1] | 30.66 [max_ss_125C_3v00] | 15.40 | -1.22 | _823_/D |
| uio_in[2] | 30.40 [max_ss_125C_3v00] | 15.20 | -1.03 | _823_/D |
| uio_in[3] | 30.55 [max_ss_125C_3v00] | 15.21 | -1.78 | _823_/D |
| uio_in[4] | 30.39 [max_ss_125C_3v00] | 15.10 | -1.81 | _823_/D |
| uio_in[5] | 30.02 [max_ss_125C_3v00] | 15.00 | -1.48 | _823_/D |
| uio_in[6] | 29.96 [max_ss_125C_3v00] | 14.93 | -0.91 | _823_/D |
| uio_in[7] | 29.98 [max_ss_125C_3v00] | 15.04 | -1.37 | _823_/D |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | comb./none |  |
| uio_oe[1] | comb./none |  |
| uio_oe[2] | comb./none |  |
| uio_oe[3] | comb./none |  |
| uio_oe[4] | comb./none |  |
| uio_oe[5] | comb./none |  |
| uio_oe[6] | comb./none |  |
| uio_oe[7] | comb./none |  |
| uio_out[0] | comb./none |  |
| uio_out[1] | comb./none |  |
| uio_out[2] | comb./none |  |
| uio_out[3] | comb./none |  |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | comb./none |  |
| uo_out[0] | 9.56 | 0.58 |
| uo_out[1] | 9.65 | 0.58 |
| uo_out[2] | 9.54 | 0.58 |
| uo_out[3] | 9.58 | 0.58 |
| uo_out[4] | 9.56 | 0.58 |
| uo_out[5] | 9.74 | 0.58 |
| uo_out[6] | 9.67 | 0.60 |
| uo_out[7] | 9.65 | 0.59 |
