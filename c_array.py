import sys
if len(sys.argv) != 2 and len(sys.argv) != 3:
    print("Usage: python parse_cmd_seq2.py <input_file> [strict]")
    sys.exit(1)
filename = sys.argv[1]
strict = len(sys.argv) == 3 and sys.argv[2] == "strict"
track_rows = {
    "input_a": 0,
    "input_not_a": 1,
    "input_b": 2,
    "input_not_b": 3,
    "input_c": 4,
    "input_not_c": 5,
    "output_carry": 6,
    "output_not_carry": 7,
    "output_sum": 8,
    "output_not_sum": 9,
    "input_b_or_not_b": 10,
    "input_not_b_or_b": 11,
    "input_c_or_not_c": 12,
    "input_not_c_or_c": 13,
    "output_carry_or_not_carry": 14,
    "output_not_carry_or_carry": 15,
    "r0_0": 0x220,
    "r1_0": 0x221,
    "r2_0": 0x222,
    "r3_0": 0x223,
    "r4_0": 0x208,
    "r5_0": 0x209,
    "r6_0": 0x20a,
    "r7_0": 0x20b,
    "r0_1": 0x240,
    "r1_1": 0x241,
    "r2_1": 0x242,
    "r3_1": 0x243,
    "r4_1": 0x20c,
    "r5_1": 0x20d,
    "r6_1": 0x20e,
    "r7_1": 0x20f,
    "r0_2": 0x260,
    "r1_2": 0x261,
    "r2_2": 0x262,
    "r3_2": 0x263,
    "r0_3": 0x270,
    "r1_3": 0x271,
    "r2_3": 0x272,
    "r3_3": 0x273,
    "r0_4": 0x2a0,
    "r1_4": 0x2a1,
    "r2_4": 0x2a2,
    "r3_4": 0x2a3,
    "r0_5": 0x2c0,
    "r1_5": 0x2c1,
    "r2_5": 0x2c2,
    "r3_5": 0x2c3,
    "offset_maj3": 0x300,
    "offset_maj5_0": 0x301,
    "offset_maj5_1": 0x302,
    "offset_maj5_2": 0x303,
}

def parse_cmd(text):
    cmd = 0
    if text.startswith("!"):
        cmd |= 0x80000000
        text = text[1:]

    if text.startswith("NOP"):
        return cmd
    if text.startswith("PRE(ALL)"):
        cmd |= (1 << 7)
        cmd |= 1
        return cmd
    if text.startswith("PRE("):
        parens_close = text.find(")")
        bank = int(text[4:parens_close])
        assert 0 <= bank < 16
        cmd |= bank << 3
        cmd |= 1
        return cmd
    if text.startswith("ACT("):
        parens_close = text.find(")")
        parts = text[4:parens_close].split(",")
        bank = int(parts[0])
        assert 0 <= bank < 16
        row = parts[1].strip()
        if row.startswith("$"):
            row = track_rows[row[1:]]
            cmd |= (1 << 30) # Dynamic row
        else:
            row = int(row)
            assert 0 <= row < 0x10000
        cmd |= (bank << 3)
        cmd |= (row << 7)
        cmd |= 2
        return cmd
    if text.startswith("RD(") and text.endswith(")"):
        parts = text[3:-1].split(",")
        bank = int(parts[0])
        col = int(parts[1])
        assert 0 <= bank < 16
        assert 0 <= col < 0x400
        cmd |= (bank << 3)
        cmd |= (col << 7)
        cmd |= 3
        return cmd
    if text.startswith("WR(") and text.endswith(")"):
        parts = text[3:-1].split(",")
        bank = int(parts[0])
        col = int(parts[1])
        assert 0 <= bank < 16
        assert 0 <= col < 0x400
        cmd |= (bank << 3)
        cmd |= (col << 7)
        cmd |= 4
        return cmd
    if not text.strip():
        return cmd
    raise ValueError(f"Invalid command: {text}")

cmd_count = 0
with open(filename, "r") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        if line.startswith("//"):
            print(line)
            continue
        cmds = line.split(":")
        for cmd in cmds:
            cmd = cmd.strip()
            cmd = parse_cmd(cmd)
            if strict:
                print(f"0x{(cmd | 0x80000000):08x}u,", end=" ")
            else:
                print(f"0x{cmd:08x}u,", end=" ")
            cmd_count += 1
        for _ in range(4 - len(cmds)):
            print("0,", end=" ")
            cmd_count += 1
        print("")
if strict:
    print("0, 0, 0, 0,")
    cmd_count += 4

# Print cmd_count to stderr
print(f"Total commands / 4: {cmd_count / 4}", file=sys.stderr)
