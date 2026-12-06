# TinyMAC external protocol verification (RTL + GF180 GL) against a saturating golden model.
# Protocol under test: set opcode + operands, keep them stable >= SETTLE cycles, raise strobe (changes applied
# at the falling edge, i.e. synchronously with clk), hold >= 1 cycle, release, >= 1 cycle low between operations.
import random, cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, Timer
IDLE, BIAS, MAC, RSV = 0, 1, 2, 3
def s4(v): return ((v & 0xF) ^ 0x8) - 0x8
def s8(v): return ((v & 0xFF) ^ 0x80) - 0x80
class Model:
    def __init__(s): s.acc = 0
    def op(s, opc, uio):
        if opc == BIAS: s.acc = s8(uio)
        elif opc == MAC: s.acc = max(-32768, min(32767, s.acc + s4(uio) * s4(uio >> 4)))
def ui(opc, strobe, sel=0): return (opc << 6) | (sel << 1) | strobe
async def setup(dut, period=20):
    cocotb.start_soon(Clock(dut.clk, period, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = 0; dut.uio_in.value = 0; dut.rst_n.value = 0
    await ClockCycles(dut.clk, 3); dut.rst_n.value = 1; await FallingEdge(dut.clk)
async def read(dut):
    vals = []
    for sel in (0, 1):
        dut.ui_in.value = (int(dut.ui_in.value) & 0xF9) | (sel << 1); await Timer(1, unit="ns"); vals.append(int(dut.uo_out.value))
    return s8(0) + ((vals[1] << 8) | vals[0]) - (65536 if vals[1] & 0x80 else 0)
async def op(dut, m, opc, uio, settle=2, hold=1, low=1):
    dut.ui_in.value = ui(opc, 0); dut.uio_in.value = uio
    for _ in range(settle): await FallingEdge(dut.clk)
    dut.ui_in.value = ui(opc, 1)
    for _ in range(hold): await FallingEdge(dut.clk)
    dut.ui_in.value = ui(opc, 0)
    for _ in range(low): await FallingEdge(dut.clk)
    m.op(opc, uio)
    got = await read(dut); assert got == m.acc, f"op={opc} uio={uio:#04x}: acc={got} expected {m.acc}"

@cocotb.test()
async def test_protocol_random_golden(dut):
    await setup(dut); m = Model()
    assert int(dut.uio_oe.value) == 0 and int(dut.uio_out.value) == 0, "all uio are inputs"
    assert await read(dut) == 0
    rng = random.Random(42)
    for n in range(400):
        opc = rng.choice([BIAS, MAC, MAC, MAC, IDLE, RSV])
        await op(dut, m, opc, rng.randrange(256), settle=rng.choice([1, 2, 3]), hold=rng.choice([1, 2, 5]), low=rng.choice([1, 2]))

@cocotb.test()
async def test_negative_saturation_backtoback_reset(dut):
    await setup(dut); m = Model()
    await op(dut, m, BIAS, 0x80)                      # bias -128
    for _ in range(40): await op(dut, m, MAC, 0x88)   # (-8)*(-8)=+64, back-to-back (1 low cycle)
    for _ in range(700): await op(dut, m, MAC, 0x77, settle=1)   # +49 each -> saturate at +32767
    assert m.acc == 32767
    for _ in range(1400): await op(dut, m, MAC, 0x87, settle=1)  # 7*(-8) = -56 -> towards -32768 saturation
    assert m.acc == -32768
    # long-held strobe executes exactly once; operand change while held has no effect
    await op(dut, m, BIAS, 0x05)
    dut.ui_in.value = ui(MAC, 0); dut.uio_in.value = 0x33; await FallingEdge(dut.clk); await FallingEdge(dut.clk)
    dut.ui_in.value = ui(MAC, 1)
    for k in range(20):
        await FallingEdge(dut.clk); dut.uio_in.value = rng = (k * 37) & 0xFF
    dut.ui_in.value = ui(MAC, 0); await FallingEdge(dut.clk)
    m.op(MAC, 0x33); assert await read(dut) == m.acc == 14, "held strobe must execute once with operands at the strobe edge"
    # reset mid-sequence
    dut.ui_in.value = ui(MAC, 1); dut.rst_n.value = 0; await FallingEdge(dut.clk)
    assert await read(dut) == 0
    dut.ui_in.value = ui(MAC, 0); await FallingEdge(dut.clk); dut.rst_n.value = 1; await FallingEdge(dut.clk)
    m = Model(); await op(dut, m, MAC, 0x9F)          # (-1)*(-7) = 7 after reset
