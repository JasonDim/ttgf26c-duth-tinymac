# Authors and attribution

## Original student designers and authors
**TinyMAC — 4-bit signed MAC accelerator** (`tt_um_archbsc_tinymac`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- Alexandros Fragopoulos
- Klimis Gkougkousis
- antonisdarlagiannis (GitHub commit author; full name not stated in the repository)

Source of the names: info.yaml lists the team as "TinyMAC Team - DUTH"; individual designers are identified from the genuine Git commit authors of the original repository.

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@ArchBsc](https://github.com/ArchBsc): repository owner; commits as ArchBsc / Alexandros Fragopoulos
- [@klimisgof](https://github.com/klimisgof): commit author Klimis Gkougkousis
- [@antonisdarlagiannis](https://github.com/antonisdarlagiannis): commit author

## Original repository
- Original repository: **[ArchBsc/tinymac](https://github.com/ArchBsc/tinymac)** (owner: [@ArchBsc](https://github.com/ArchBsc))
- Original commit that this adaptation is based on: `9369a7c4d53967773269a23386da4e52fc70f8a6`
- Original contribution: 4-bit signed multiply-accumulate accelerator (controller FSM, saturating datapath, bias loading, strobe protocol), module-level and cocotb testbenches and design documentation (TinyMAC Team - DUTH).

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **25 MHz**; one 1x1 GF180 tile. Local sign-off status: **CONDITIONAL GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `a11fa6d`; see the Git history for details):

- `.devcontainer/Dockerfile`
- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `README.md`
- `docs/info.md`
- `info.yaml`
- `src/config.json`
- `test/Makefile`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/`, `OPERATING_CONDITIONS.md` (publication documentation)
