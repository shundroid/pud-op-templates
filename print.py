current_idx = 0
def print_cmd(cmd):
    global current_idx
    print(cmd, end='')
    current_idx += 1
    if current_idx % 4 == 0:
        print("")
    else:
        print(" : ", end='')

def replace_and_print(filename, replace_map):
    with open(filename, "r") as f:
        for line in f:
            cmds = line.split(":")
            for cmd in cmds:
                cmd = cmd.strip()
                for key, value in replace_map.items():
                    cmd = cmd.replace(key, value)
                print_cmd(cmd)

def print_file(filename, placeholders):
    with open(filename, "r") as f:
        for line in f:
            cmds = line.split(":")
            for cmd in cmds:
                cmd = cmd.strip()
                for key, value in placeholders.items():
                    cmd = cmd.replace("$" + key, value)
                print_cmd(cmd)

def mrc(src, dst0, dst1):
    print_file("templates/mrc.txt", {"src": src, "dst0": dst0, "dst1": dst1})

def mrc_hetero(src, dst0, dst1):
    print_file("templates/mrc_hetero.txt", {"src": src, "dst0": dst0, "dst1": dst1})

def frac(row):
    print_file("templates/frac.txt", {"row": row})

def frac_conservative(row):
    print_file("templates/frac_conservative.txt", {"row": row})

def simra(row0, row1):
    print_file("templates/simra.txt", {"row0": row0, "row1": row1})

def simra_conservative(row0, row1):
    print_file("templates/simra_conservative.txt", {"row0": row0, "row1": row1})

def half_rc(dst):
    print_file("templates/half_rc.txt", {"dst": dst})

def half_rc_short(dst):
    print_file("templates/half_rc_short.txt", {"dst": dst})

def pre():
    print_file("templates/pre.txt", {})

def read_row(bank, row):
    print_file("templates/read_row.txt", {"bank": str(bank), "row": str(row)})

# old
def old_rc(src, dst):
    replace_and_print("old/rc.txt", {"$src": src, "$dst": dst})
def old_frac_3(row):
    replace_and_print("old/frac_3.txt", {"$row": row})
def old_simra(row0, row1):
    replace_and_print("old/simra.txt", {"$row0": row0, "$row1": row1})
def old_frac_hetero_3(row0, row1, row2):
    replace_and_print("old/frac_hetero_3.txt", {"$row0": row0, "$row1": row1, "$row2": row2})
def old_half_rc(dst):
    replace_and_print("old/half_rc.txt", {"$dst": dst})

def new_fa16(read_bank=None):
    mrc_hetero("$input_a", "$r1_0", "$r5_1")
    pre()
    mrc_hetero("$input_b_or_not_b", "$r2_0", "$r6_1")
    pre()
    mrc_hetero("$input_c_or_not_c", "$r3_0", "$r7_1")
    pre()
    mrc_hetero("$input_not_a", "$r5_0", "$r1_1")
    pre()
    mrc_hetero("$input_not_b_or_b", "$r6_0", "$r2_1")
    pre()
    mrc_hetero("$input_not_c_or_c", "$r7_0", "$r3_1")
    pre()
    mrc_hetero("$offset_maj3", "$r0_0", "$r0_1")
    pre()
    frac("$r0_0")
    frac("$r0_0")
    frac("$r0_0")
    simra("$r0_0", "$r3_0")
    half_rc("$output_carry_or_not_carry")
    if read_bank is not None:
        read_row(read_bank, "$output_carry_or_not_carry")
    pre()
    frac("$r0_1")
    frac("$r0_1")
    frac("$r0_1")
    simra("$r0_1", "$r3_1")
    half_rc("$output_not_carry_or_carry")
    if read_bank is not None:
        read_row(read_bank, "$output_not_carry_or_carry")
    pre()
    mrc_hetero("$offset_maj5_0", "$r0_0", "$r0_1")
    pre()
    mrc_hetero("$offset_maj5_1", "$r3_0", "$r3_1")
    pre()
    mrc_hetero("$offset_maj5_2", "$r4_0", "$r4_1")
    pre()
    frac("$r0_1")
    frac("$r3_1")
    frac("$r4_1")
    simra("$r0_1", "$r7_1")
    half_rc("$output_sum")
    if read_bank is not None:
        read_row(read_bank, "$output_sum")
    pre()
    frac("$r0_0")
    frac("$r3_0")
    frac("$r4_0")
    simra("$r0_0", "$r7_0")
    half_rc("$output_not_sum")
    if read_bank is not None:
        read_row(read_bank, "$output_not_sum")
    pre()

# mrc_hetero("$input_a", "$r0_0", "$r0_1")

def old_fa16():
    old_rc("$input_a", "$r1_0")
    old_rc("$input_b_or_not_b", "$r2_0")
    old_rc("$input_c_or_not_c", "$r3_0")
    old_rc("$offset_maj3", "$r0_0")
    old_frac_3("$r0_0")
    old_simra("$r0_0", "$r3_0")
    old_half_rc("$output_carry_or_not_carry")

    old_rc("$input_not_a", "$r1_1")
    old_rc("$input_not_b_or_b", "$r2_1")
    old_rc("$input_not_c_or_c", "$r3_1")
    old_rc("$offset_maj3", "$r0_1")
    old_frac_3("$r0_1")
    old_simra("$r0_1", "$r3_1")
    old_half_rc("$output_not_carry_or_carry")

    old_rc("$offset_maj5_0", "$r0_0")
    old_rc("$offset_maj5_1", "$r3_0")
    old_rc("$offset_maj5_2", "$r4_0")
    old_rc("$input_not_a", "$r5_0")
    old_rc("$input_not_b_or_b", "$r6_0")
    old_rc("$input_not_c_or_c", "$r7_0")
    old_frac_hetero_3("$r0_0", "$r3_0", "$r4_0")
    old_simra("$r0_0", "$r7_0")
    old_half_rc("$output_not_sum")

    old_rc("$offset_maj5_0", "$r0_1")
    old_rc("$offset_maj5_1", "$r3_1")
    old_rc("$offset_maj5_2", "$r4_1")
    old_rc("$input_a", "$r5_1")
    old_rc("$input_b_or_not_b", "$r6_1")
    old_rc("$input_c_or_not_c", "$r7_1")
    old_frac_hetero_3("$r0_1", "$r3_1", "$r4_1")
    old_simra("$r0_1", "$r7_1")
    old_half_rc("$output_sum")

def maj3_only_fa16(debug=False):
    i = 0
    mrc_hetero("$input_a", "$r1_0", "$r3_5")
    pre()
    mrc_hetero("$input_b_or_not_b", "$r2_0", "$r2_4")
    pre()
    mrc_hetero("$input_c_or_not_c", "$r3_0", "$r3_4")
    pre()
    mrc_hetero("$input_not_a", "$r3_2", "$r1_3")
    pre()
    mrc_hetero("$input_not_b_or_b", "$r2_1", "$r2_3")
    pre()
    mrc_hetero("$input_not_c_or_c", "$r3_1", "$r3_3")
    pre()
    mrc_hetero("$offset_maj3", "$r0_0", "$r0_1")
    half_rc_short("$r0_2")
    half_rc_short("$r0_3")
    half_rc_short("$r0_4")
    half_rc_short("$r0_5")
    pre()
    frac("$r0_0")
    simra("$r0_0", "$r3_0")
    half_rc("$output_carry_or_not_carry")
    half_rc_short("$r1_1")
    half_rc_short("$r1_2")
    if debug:
        read_row(i, "$output_carry_or_not_carry")
    pre()
    frac("$r0_1")
    simra("$r0_1", "$r3_1")
    half_rc("$r2_2")
    pre()
    frac("$r0_2")
    simra("$r0_2", "$r3_2")
    half_rc("$output_not_sum")
    if debug:
        read_row(i, "$output_not_sum")
    pre()
    frac("$r0_3")
    simra("$r0_3", "$r3_3")
    half_rc("$output_not_carry_or_carry")
    half_rc_short("$r1_4")
    half_rc_short("$r1_5")
    if debug:
        read_row(i, "$output_not_carry_or_carry")
    pre()
    frac("$r0_4")
    simra("$r0_4", "$r3_4")
    half_rc("$r2_5")
    pre()
    frac("$r0_5")
    simra("$r0_5", "$r3_5")
    half_rc("$output_sum")
    if debug:
        read_row(i, "$output_sum")
    pre()

# old_fa16()
# new_fa16(3)
maj3_only_fa16()
