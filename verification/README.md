# Verification summary: TinyMAC — 4-bit signed MAC accelerator (`tt_um_archbsc_tinymac`)

GF180MCU (`gf180mcuD`, `gf180mcu_fd_sc_mcu7t5v0`), Tiny Tapeout TTGF26c, 1x1 tile, **25 MHz**.
Local sign-off (DUTh-FET Lab, 2026-12-07): **CONDITIONAL GO**. Verified design commit: `a11fa6d1c7d1133af171b22fc9da44075f690673`
(this publication commit adds documentation only).

| Check | Result |
|---|---|
| RTL vs original student RTL | byte-identical (no functional modification) |
| Synthesis / place & route (LibreLane 3.0.14, as used by `tt-gds-action@ttgf26c`) | PASS: 481 logic cells, 31 % utilisation |
| Setup timing, all 9 corners (TT/SS/FF × nom/min/max RC) | worst +1.34 ns (reg→reg +13.73 ns, in→reg +1.34 ns, reg→out +22.26 ns, in→out +14.28 ns) |
| Hold timing, all corners | worst +0.66 ns |
| DRC / LVS / antenna | clean (route DRC 0, Magic DRC 0, LVS 0, antenna 0) |
| Official Tiny Tapeout precheck (local) | 13/13 PASS (incl. GF180 KLayout DRC) |
| RTL simulation (student cocotb tests) | PASS |
| Gate-level simulation (GF180 cells) | PASS |
| Formal equivalence RTL ↔ final netlist (Yosys) | proven 41/41 |
| Datasheet | [datasheet.pdf](datasheet.pdf) |

Files: `STA_AUDIT.md` (path groups per corner, DRV, clock skew), `IO_REQUIREMENTS.md` (external setup/hold per pin),
`precheck_results.md`, `*_results.xml` (cocotb), `supplemental_tests/` (focused sign-off tests, where used),
`VERIFY_local.md` (local run record; paths refer to the verification workstation).

Official GitHub Actions results for the published commit are shown in the repository's **Actions** tab.

**Operating conditions:** Operating frequency 25 MHz (reduced from the original 50 MHz). strobe (ui_in[0]) is not synchronised: use single-step clocking or a strobe synchronous to clk, and set operands/opcode at least 2 clock cycles before the strobe. See OPERATING_CONDITIONS.md.
