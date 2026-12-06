# Verification: tinymac

- upstream commit: `9369a7c4d53967773269a23386da4e52fc70f8a6`
- migration commit: `2e00f8e1e6e6ecac05623110bb5e8b898f63e231` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=9 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=9 failures=0  (/foss/designs/DUTh_TT |
| Standalone SV testbenches | PASS — 2 pass / 0 fail |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/tinymac-proposed/final/precheck/precheck/reports/results.md) |
| Docs check + datasheet PDF (typst 0.13.1) | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 923 |
| synth_cell_count | 923 |
| stdcell_area_um2 | 16031.5 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.308495 |
| setup_ws_worst_ns | 1.3357244577365284 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.6594142640792104 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | inf |
| max_slew_vio | 106 |
| max_cap_vio | 0 |
| max_fanout_vio | 0 |
| route_drc_errors | 0 |
| route_wirelength_um | 18633 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 4 |
| inferred_latches | 0 |
| power_total_W | 0.002213376807048917 |
| setup_ws[max_ff_n40C_3v60] | 20.99344402183187 |
| hold_ws[max_ff_n40C_3v60] | 0.6863029228065239 |
| setup_ws[max_ss_125C_3v00] | 1.3357244577365284 |
| hold_ws[max_ss_125C_3v00] | 2.9309995260457775 |
| setup_ws[max_tt_025C_3v30] | 16.60247630811754 |
| hold_ws[max_tt_025C_3v30] | 1.353578176745068 |
| setup_ws[min_ff_n40C_3v60] | 21.10339163151608 |
| hold_ws[min_ff_n40C_3v60] | 0.6594142640792104 |
| setup_ws[min_ss_125C_3v00] | 2.10571832597459 |
| hold_ws[min_ss_125C_3v00] | 2.851765126983427 |
| setup_ws[min_tt_025C_3v30] | 17.033422265900864 |
| hold_ws[min_tt_025C_3v30] | 1.3103575262409546 |
| setup_ws[nom_ff_n40C_3v60] | 21.059314888013464 |
| hold_ws[nom_ff_n40C_3v60] | 0.6715544421745318 |
| setup_ws[nom_ss_125C_3v00] | 1.7789574761254858 |
| hold_ws[nom_ss_125C_3v00] | 2.8874730090897294 |
| setup_ws[nom_tt_025C_3v30] | 16.837850701422273 |
| hold_ws[nom_tt_025C_3v30] | 1.329842495985711 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/tinymac-proposed/final/harden/tt_submission/`
    9368cf401480ff0b57ba1ce00c55ddca73f47c49045e0f3750dbd9bcb204a3df  tt_um_archbsc_tinymac.gds
    54588eb0401d2501c711e644dcb6cd274351802854084b034b5e4303b29b7c0e  tt_um_archbsc_tinymac.lef
    95d8a9fd86934949b3535cb923634d120718e7ff361bb69e1588553baf206992  tt_um_archbsc_tinymac.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 25.000 MHz | PASS (WNS +16.60 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +1.34 ns) |
| All-corner hold closure | PASS (worst +0.66 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 42.7 MHz / 25.9 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 106 / 0 / 0 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +20.99 | +0.69 |
| max_ss_125C_3v00 | +1.34 | +2.93 |
| max_tt_025C_3v30 | +16.60 | +1.35 |
| min_ff_n40C_3v60 | +21.10 | +0.66 |
| min_ss_125C_3v00 | +2.11 | +2.85 |
| min_tt_025C_3v30 | +17.03 | +1.31 |
| nom_ff_n40C_3v60 | +21.06 | +0.67 |
| nom_ss_125C_3v00 | +1.78 | +2.89 |
| nom_tt_025C_3v30 | +16.84 | +1.33 |

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 25.000 MHz | PASS (WNS +16.60 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +1.34 ns) |
| All-corner hold closure | PASS (worst +0.66 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 42.7 MHz / 25.9 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 106 / 0 / 0 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +20.99 | +0.69 |
| max_ss_125C_3v00 | +1.34 | +2.93 |
| max_tt_025C_3v30 | +16.60 | +1.35 |
| min_ff_n40C_3v60 | +21.10 | +0.66 |
| min_ss_125C_3v00 | +2.11 | +2.85 |
| min_tt_025C_3v30 | +17.03 | +1.31 |
| nom_ff_n40C_3v60 | +21.06 | +0.67 |
| nom_ss_125C_3v00 | +1.78 | +2.89 |
| nom_tt_025C_3v30 | +16.84 | +1.33 |
