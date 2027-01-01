"""How much of the tower's processors its work takes: load.c run on an emulated core, the Cortex-M7 of
STM32H743 and beside it the Cortex-M33 of the suit's STM32H563.

python3 load.py
    two seconds; needs clang and lld, and from pip numpy, unicorn and capstone

A calculation, nothing is measured on a real chip. The program is translated for the core and run by
instructions; each is charged with the cycles that ARM gives for the Cortex-M4 (its Technical
Reference Manual, 3.3.1 and 7.2.3), an older core that is no faster than either, with every jump at
its longest, and a quarter is added for the flash, the interrupts and the rest of the program. The
points are made up: people 2 to 14 m away with points strewn round them.
"""

import os
import struct
import subprocess
import sys
import tempfile

import numpy as np

try:
    from capstone import CS_ARCH_ARM, CS_MODE_MCLASS, CS_MODE_THUMB, Cs
    from unicorn import UC_ARCH_ARM, UC_HOOK_BLOCK, UC_MODE_MCLASS, UC_MODE_THUMB, Uc
    from unicorn import arm_const as arm
except ImportError:
    sys.exit("pip install numpy unicorn capstone")

HERE = os.path.dirname(os.path.abspath(__file__))
MORE = 1.25  # what is added
BASE, HEAD = 15, 1000 / 55  # looks a second: three radars by five; IWR6843ISK (TIDUE71, table 2)
FLASH, RAM, END = 0x08000000, 0x20000000, 0x08100000
CHIPS = {  # its core for clang and for the emulator, the clocks in Hz (DS12110 Rev 7, DS14258 Rev 6)
    "STM32H743": ("thumbv7em cortex-m7 fpv5-d16", arm.UC_CPU_ARM_CORTEX_M7, (200e6, 480e6)),
    "STM32H563": ("thumbv8m.main cortex-m33 fpv5-sp-d16", arm.UC_CPU_ARM_CORTEX_M33, (250e6,)),
}
WAYS = "-O2 -ffast-math -ffreestanding -fno-jump-tables -fno-builtin"


def build(uc, core, source):
    """The program translated and put into the flash; where its functions are."""
    family, cpu, fpu = core.split()
    kind = f"--target={family}-none-eabihf", f"-mcpu={cpu}", f"-mfpu={fpu}", "-mfloat-abi=hard"
    with tempfile.TemporaryDirectory() as d:
        o, elf, code = (os.path.join(d, n) for n in ("o", "elf", "bin"))
        run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
        run("clang", *kind, *WAYS.split(), "-c", os.path.join(HERE, source), "-o", o)
        run("ld.lld", f"-Ttext={FLASH:#x}", "-e", "0", o, "-o", elf)
        run("llvm-objcopy", "-O", "binary", "--only-section=.text", elf, code)
        with open(code, "rb") as f:
            uc.mem_write(FLASH, f.read())
        names = [n.split() for n in run("llvm-nm", elf).split("\n") if " T " in n]
    return {n: int(a, 16) for a, _, n in names}


def price(i):
    m = i.mnemonic
    if m.startswith(("vdiv", "vsqrt")):
        return 14
    if m.startswith(("sdiv", "udiv")):
        return 12
    if m.startswith(("ldm", "stm", "vldm", "vstm", "push", "pop", "vpush", "vpop")):
        return 9 + 4 * ("pc" in i.op_str)
    if m.startswith(("vmla", "vmls", "vfma", "vfms", "vnml", "vfnm", "ldrd", "strd")):
        return 3
    if m.startswith(("ldr", "str", "vldr", "vstr", "mla", "mls")):
        return 2
    if m.startswith(("cb", "tb")) or m[0] == "b" and not m.startswith(("bic", "bfi", "bfc")):
        return 4
    return 1


class Chip:
    def __init__(self, core, model, source="load.c"):
        self.uc = uc = Uc(UC_ARCH_ARM, UC_MODE_THUMB | UC_MODE_MCLASS)
        uc.ctl_set_cpu_model(model)
        uc.mem_map(FLASH, 0x200000)
        uc.mem_map(RAM, 0x200000)
        uc.reg_write(arm.UC_ARM_REG_C1_C0_2, uc.reg_read(arm.UC_ARM_REG_C1_C0_2) | 0xF << 20)
        uc.reg_write(arm.UC_ARM_REG_FPEXC, 0x40000000)
        uc.mem_write(END, b"\x00\xbf\x00\xbf")
        self.at, self.cost, self.cycles, self.used = build(uc, core, source), {}, 0, 0
        self.words = Cs(CS_ARCH_ARM, CS_MODE_THUMB | CS_MODE_MCLASS)
        uc.hook_add(UC_HOOK_BLOCK, self.block)

    def block(self, uc, a, n, _):
        if (a, n) not in self.cost:
            self.cost[a, n] = sum(price(i) for i in self.words.disasm(bytes(uc.mem_read(a, n)), a))
        self.cycles += self.cost[a, n]

    def put(self, a):
        p, self.used = RAM + self.used, self.used + (a.nbytes + 7 & ~7)
        self.uc.mem_write(p, a.tobytes())
        return p

    def call(self, name, *args):
        """Its answer, the cycles and the bytes of data that it was given."""
        uc, sp, self.cycles = self.uc, RAM + 0x200000 - 64, 0
        for r, v in zip((arm.UC_ARM_REG_R0, arm.UC_ARM_REG_R1, arm.UC_ARM_REG_R2, arm.UC_ARM_REG_R3), args):
            uc.reg_write(r, v)
        for k, v in enumerate(args[4:]):
            uc.mem_write(sp + 4 * k, struct.pack("<I", v))
        uc.reg_write(arm.UC_ARM_REG_SP, sp)
        uc.reg_write(arm.UC_ARM_REG_LR, END | 1)
        uc.emu_start(self.at[name] | 1, END)
        return uc.reg_read(arm.UC_ARM_REG_R0), self.cycles, self.used


def cloud(chip, rng, n, people):
    """n points round so many people, with the places for what is made of them."""
    f32, chip.used = (lambda x: np.asarray(x, np.float32)), 0
    away, side = rng.uniform(2, 14, people), rng.uniform(-1, 1, people)
    up, speed = rng.uniform(-0.05, 0.05, people), rng.uniform(-3, 3, people)
    w, noise = rng.integers(0, people, n), (lambda s: rng.normal(0, s, n))
    seen = away[w] + noise(0.2), side[w] + noise(0.2) / away[w], up[w] + noise(0.4) / away[w]
    parts = [f32(x) for x in (*seen, speed[w] + noise(0.2))]
    parts += [np.zeros(n, np.float32)] * 3 + [np.zeros(n, np.int32)] * 2
    parts += [np.full(1000, 99, np.float32)] + [np.zeros(64, np.float32)] * 3
    c = chip.put(np.array([chip.put(p) for p in parts], np.uint32))
    persons = np.zeros((people, 151), np.float32)
    persons[:, 0], persons[:, 1], persons[:, 2] = away * np.sin(side), away * np.cos(side), away * up
    persons[:, 9:90:10] = 0.5
    return c, persons


def solve(name, core, model, clocks):
    chip, rng = Chip(core, model), np.random.default_rng(1)
    found, follow = {}, {}
    print(name)
    for n, people in ((120, 5), (500, 20)):
        c, _ = cloud(chip, rng, n, people)
        k, found[n], used = chip.call("base_frame", c, n)
        print(f"  a look of {n} points, {people} people: {k} clusters, {found[n]:,} cycles, {used:,} bytes")
    for n, people in ((250, 5), (1000, 20)):
        c, persons = cloud(chip, rng, n, people)
        w, room = chip.put(persons), chip.put(np.zeros(400, np.float32))
        chip.uc.reg_write(arm.UC_ARM_REG_S0, struct.unpack("<I", struct.pack("<f", 0.055))[0])
        _, follow[n], used = chip.call("track_frame", c, n, w, people, room)
        now = np.frombuffer(bytes(chip.uc.mem_read(w, persons.nbytes)), np.float32).reshape(persons.shape)
        off = np.linalg.norm(now[:, :3] - persons[:, :3], axis=1).max()
        print(f"  following {people} by {n} points: {follow[n]:,} cycles, {used:,} bytes, off {off:.2f} m")
    t, chip.used = np.arange(19040), 0  # a cycle of 62.5 ms, 16 looks at every bit of the suits, 19 040 Bd
    wave = 1000.0 * (t // 16 % 3 == 0) + rng.normal(0, 60, t.size)
    places = chip.put(wave.astype(np.int16)), t.size
    places += chip.put(np.zeros(2048, np.int32)), chip.put(np.zeros(8, np.uint32))
    _, light, used = chip.call("light", *places)
    print(f"  reading the light for one cycle, by a processor of its own: {light:,} cycles, {used:,} bytes")
    for clock in clocks:
        share = lambda cycles, often: 100 * cycles * often * MORE / clock
        usual, most = share(found[120] + follow[250], BASE), share(found[500] + follow[1000], BASE)
        print(
            f"  at {clock / 1e6:.0f} MHz the base: {usual:.0f} % in a usual game, {most:.0f} % at the very most"
        )
        usual, most = share(follow[250], HEAD), share(follow[1000], HEAD)
        print(f"    the head: {usual:.0f} %, {most:.0f} % if it did all the tracking of its radar by itself")
        print(f"    the light: {share(light, 16):.0f} %")


if __name__ == "__main__":
    for name, what in CHIPS.items():
        solve(name, *what)
