# All-corner STA audit: tt_um_archbsc_tinymac

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/tinymac-proposed/final/harden/runs/wokwi/final/nl/tt_um_archbsc_tinymac.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/tinymac-proposed/final/harden/runs/wokwi/final/sdc/tt_um_archbsc_tinymac.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +26.98 [0/16] | +16.84 [0/17] | +27.06 [0/8] | +19.07 [0/8] | +1.33 | +0.00 | 0/0/0 | 0 | 0.78/0.87, 0.09 |
| min_tt_025C_3v30 | +27.11 [0/16] | +17.03 [0/17] | +27.14 [0/8] | +19.15 [0/8] | +1.31 | +0.00 | 0/0/0 | 0 | 0.77/0.86, 0.09 |
| max_tt_025C_3v30 | +26.84 [0/16] | +16.60 [0/17] | +26.96 [0/8] | +18.99 [0/8] | +1.35 | +0.00 | 0/0/0 | 0 | 0.78/0.88, 0.09 |
| nom_ss_125C_3v00 | +13.99 [0/16] | +1.78 [0/17] | +22.44 [0/8] | +14.44 [0/8] | +2.89 | +0.00 | 94/0/0 | 0 | 1.49/1.66, 0.17 |
| min_ss_125C_3v00 | +14.22 [0/16] | +2.11 [0/17] | +22.59 [0/8] | +14.58 [0/8] | +2.85 | +0.00 | 86/0/0 | 0 | 1.48/1.65, 0.17 |
| max_ss_125C_3v00 | +13.73 [0/16] | +1.34 [0/17] | +22.26 [0/8] | +14.28 [0/8] | +2.93 | +0.00 | 106/0/0 | 0 | 1.51/1.68, 0.18 |
| nom_ff_n40C_3v60 | +32.44 [0/16] | +23.21 [0/17] | +29.02 [0/8] | +21.06 [0/8] | +0.67 | +0.00 | 0/0/0 | 0 | 0.46/0.52, 0.06 |
| min_ff_n40C_3v60 | +32.51 [0/16] | +23.33 [0/17] | +29.07 [0/8] | +21.10 [0/8] | +0.66 | +0.00 | 0/0/0 | 0 | 0.46/0.51, 0.05 |
| max_ff_n40C_3v60 | +32.35 [0/16] | +23.06 [0/17] | +28.96 [0/8] | +20.99 [0/8] | +0.69 | +0.00 | 0/0/0 | 0 | 0.47/0.53, 0.06 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +13.731 ns @ max_ss_125C_3v00: `_816_` → `_823_`
- in2reg: +1.336 ns @ max_ss_125C_3v00: `uio_in[1]` → `_823_`
- reg2out: +22.258 ns @ max_ss_125C_3v00: `_817_` → `uo_out[5]`
- in2out: +14.279 ns @ max_ss_125C_3v00: `ui_in[1]` → `uo_out[5]`
