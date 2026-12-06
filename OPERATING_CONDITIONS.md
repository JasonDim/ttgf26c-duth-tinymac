# REQUIRED OPERATING CONDITIONS: TinyMAC (tt_um_archbsc_tinymac), TTGF26c

Classification: **CONDITIONAL GO**. Clock: **25 MHz** (approved; reduced from 50 MHz). Timing closes at all
9 GF180 corners.

## Strobe requirement
`strobe` (`ui_in[0]`) is **not synchronised** inside the design. If it changes at a random moment relative to the
clock (a push-button, or a GPIO not synchronised to `clk`), its edge can land in a window of up to about 13 ns in
which part of the logic sees it and part does not. That is roughly 15–30 % of presses at 25 MHz, and the result can
be a **double or corrupted MAC**. Therefore:
- Use the **single-step (manual) clock** of the Tiny Tapeout board, **or** drive `strobe` synchronously with `clk`.
- Set the operands (`uio_in`) and opcode (`ui_in[7:6]`) **at least 2 clock cycles before** raising `strobe`.
  Keep them stable until `strobe` has been sampled. Hold `strobe` for at least 1 clock, then release it for at
  least 1 clock before the next operation.
- Worst-case setup at the tile pins (slow corner): operands 28.8 ns, strobe 13.0 ns before the capturing edge;
  hold at most 0.3 ns.

Verified at RTL and GF180 gate level: 400 random operations against a saturating golden model, negative
operands, bias load, ±saturation, back-to-back operations, a held strobe (executes once) and reset.
