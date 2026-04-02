import sys
filename = sys.argv[1] 

def parse_cmd(text, cycle, offset):
    cmd = ""
    if text.startswith("!"):
        cmd += "!"
        text = text[1:]

    if text.startswith("NOP"):
        cmd += "NOP"
        return cmd, text[3:]
    if text.startswith("PRE(ALL)"):
        cmd += "PRE(ALL)"
        return cmd, text[8:]
    if text.startswith("PRE("):
        parens_close = text.find(")")
        bank = int(text[4:parens_close])
        cmd += f"PRE({bank})"
        return cmd, text[parens_close + 1:]
    if text.startswith("ACT("):
        parens_close = text.find(")")
        parts = text[4:parens_close].split(",")
        bank = int(parts[0])
        row = parts[1].strip()
        cmd += f"ACT({bank}, {row})"
        return cmd, text[parens_close + 1:]
    # if text.startswith("RD(") and text.endswith(")"):
    #     parts = text[3:-1].split(",")
    #     bank = int(parts[0])
    #     col = int(parts[1])
    #     assert 0 <= bank < 16
    #     assert 0 <= col < 0x400
    #     cmd |= (bank << 3)
    #     cmd |= (col << 7)
    #     cmd |= 3
    #     return cmd
    # if text.startswith("WR(") and text.endswith(")"):
    #     parts = text[3:-1].split(",")
    #     bank = int(parts[0])
    #     col = int(parts[1])
    #     assert 0 <= bank < 16
    #     assert 0 <= col < 0x400
    #     cmd |= (bank << 3)
    #     cmd |= (col << 7)
    #     cmd |= 4
    #     return cmd
    raise ValueError(f"Invalid command: {text}")

with open(filename, "r") as f:
    cycle = 0
    for line in f:
        line = line.strip()
        if line == "":
            continue
        if line.startswith("//"):
            continue
        cmd_text = line.strip()
        cmds = []
        for offset in range(4):
            cmd, remaining_text = parse_cmd(cmd_text, cycle, offset)
            cmds.append(cmd)
            cmd_text = remaining_text.strip()
        print(" : ".join(cmds))
        cycle += 1
