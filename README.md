![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# TinyMAC — 4-bit signed MAC accelerator

4-bit signed MAC hardware accelerator

- **Contributors:** TinyMAC Team – DUTH: Alexandros Fragopoulos ([@ArchBsc](https://github.com/ArchBsc)), Klimis Gkougkousis ([@klimisgof](https://github.com/klimisgof)), [@antonisdarlagiannis](https://github.com/antonisdarlagiannis)
- **Top module:** `tt_um_archbsc_tinymac`
- **Technology:** GF180MCU (`gf180mcuD`)
- **Shuttle:** Tiny Tapeout TTGF26c
- **Tiles:** 1x1
- **Clock:** 25 MHz
- **Documentation:** [docs/info.md](docs/info.md)
- **3D viewer:** https://jasondim.github.io/ttgf26c-duth-tinymac/
- **GF180 verification:** [verification/](verification/README.md)
- **Original repository:** [ArchBsc/tinymac](https://github.com/ArchBsc/tinymac)

> **Operating requirement:** `strobe` (`ui_in[0]`) is not synchronised. Use single-step clocking or a strobe synchronous to `clk`, and set operands/opcode at least 2 clock cycles before the strobe. See [OPERATING_CONDITIONS.md](OPERATING_CONDITIONS.md).

*Historical note:* `docs/physical_design.md`, `docs/verification.md` and `results/` describe the original SKY130 implementation. The final GF180MCU results are in [verification/](verification/README.md).

---

A digital ASIC project developed for [Tiny Tapeout](https://tinytapeout.com/).

## Overview

TinyMAC is a **4-bit Multiply-Accumulate (MAC) Accelerator** designed in SystemVerilog.

The circuit performs the following operation:

**ACC = ACC + (A × B)**

It supports signed 4-bit operands, a 16-bit saturating accumulator, bias loading, and basic control operations.

The goal is to design, simulate, verify, and implement a functional MAC accelerator in silicon.

## Project Structure

The design consists of three main modules:

- **`mac_datapath.sv`** — Performs multiplication, accumulation, and bias loading.
- **`mac_controller.sv`** — Controls operations using a Finite State Machine (FSM).
- **`mac_core.sv`** — Integrates the controller and datapath.

Additional files:

- **`project.v`** — Connects the MAC core to the Tiny Tapeout interface.
- **`test/`** — Contains testbenches and verification scripts.
- **`info.yaml`** — Defines the Tiny Tapeout project configuration.
- **`docs/`** — Contains the project documentation.
- **`results/`** — Contains simulation logs, waveforms, physical design reports, and submission files.

## Development & Verification

Each module was developed and tested independently before integration.

Verification includes:

- Functional simulation using SystemVerilog and cocotb.
- Arithmetic and FSM tests.
- Full system integration tests.
- ASIC synthesis and physical design using LibreLane.
- Gate-level simulation.
- DRC, LVS, and Tiny Tapeout Precheck.

### Verification Results

| Test | Result |
|---|---|
| Datapath | 12/12 passed |
| Controller | 10/10 passed |
| RTL Simulation | 9/9 passed |
| Gate-Level Simulation | 9/9 passed |
| Tiny Tapeout Precheck | 17/17 passed |
| DRC | 0 violations |
| LVS | Passed |

The design was originally implemented using the SKY130A PDK and has been migrated to GF180MCU (`gf180mcuD`, Tiny Tapeout shuttle TTGF26c), in a single Tiny Tapeout tile, with a target clock frequency of 25 MHz (reduced from 50 MHz so that timing closes at all GF180 corners).

### Physical Design Results

| Parameter | Result |
|---|---|
| Technology | GF180MCU (`gf180mcuD`, 180 nm), shuttle TTGF26c (originally SKY130A) |
| Tiles | 1x1 |
| Target Clock Frequency | 25 MHz |
| Clock Period | 40 ns |
| Utilization | 23.634% |
| Cell Count (excluding fill and tap cells) | 383 |
| Flip-Flops | 17 |
| Worst Setup Slack | +3.244 ns |
| Worst Hold Slack | +0.124 ns |
| Estimated Nominal Power | 438.16 uW |

All setup and hold timing checks passed. Max slew violations remain in the slow corner and are documented in the physical design results.

![TinyMAC Layout](docs/images/gds_layout.png)

## Resources

- [Project Documentation](docs/info.md)
- [Interface Documentation](docs/interfaces.md)
- [Verification Results](docs/verification.md)
- [Physical Design Results](docs/physical_design.md)
- [Simulation Logs and Reports](results/)
- [Tiny Tapeout Submission](results/submission/tt_submission.zip)
- [Tiny Tapeout](https://tinytapeout.com/)
- [Tiny Tapeout GF180 Verilog Template](https://github.com/TinyTapeout/ttgf-verilog-template)
- [License](LICENSE)

---

**Status:** Implemented and verified.
