"""Port reordering touches only the subcircuit it was asked to fix."""
from mbg.checks import fix_port_order, remove_shorted_mos, schematic_ports

CHILD = ".subckt pad_cell VDD VSS gate\nR0 VDD gate 1k\n.ends\n"
TOP = ".subckt top b a\n+ c\nX0 a b c pad_cell\n.ends\n"


def test_reorders_named_cell_and_leaves_earlier_subcircuit(tmp_path):
    net = tmp_path / 'layout.spice'
    net.write_text(CHILD + TOP)
    fix_port_order(net, ['a', 'b', 'c'], cell='top')
    assert net.read_text() == CHILD + ".subckt top a b c\nX0 a b c pad_cell\n.ends\n"


def test_single_subcircuit_needs_no_cell_name(tmp_path):
    net = tmp_path / 'layout.spice'
    net.write_text(TOP)
    fix_port_order(net, ['A', 'B', 'C'])
    assert net.read_text().startswith(".subckt top A B C\nX0")


def test_different_port_sets_are_not_overwritten(tmp_path):
    net = tmp_path / 'layout.spice'
    net.write_text(CHILD + TOP)
    fix_port_order(net, ['a', 'b', 'missing'], cell='top')
    assert net.read_text() == CHILD + TOP


def test_ambiguous_file_without_cell_name_is_left_alone(tmp_path):
    net = tmp_path / 'layout.spice'
    net.write_text(CHILD + TOP)
    fix_port_order(net, ['a', 'b', 'c'])
    assert net.read_text() == CHILD + TOP


def test_schematic_ports_come_from_the_requested_top_cell():
    assert schematic_ports(CHILD + TOP, 'TOP') == ['b', 'a', 'c']
    assert schematic_ports(TOP, 'other_name') == ['b', 'a', 'c']
    assert schematic_ports(CHILD + TOP, 'absent') == []


def test_only_mos_with_all_four_terminals_shorted_is_removed():
    kept = ("M1 out g vss vss nfet_03v3 w=1u\n"        # real transistor
            "X2 vdd g vdd vdd pfet_03v3 w=1u\n"        # MOS capacitor
            "X3 out vss vss vss nfet_03v3 w=1u\n"      # off device on a signal
            "R4 vss vss 1k\n"
            "X5 vss vss vss vss some_block\n")
    dummies = ("X0 vss vss vss vss nfet_03v3 w=1u\n+ l=1u\n"
               "M6 VDD vdd Vdd vdd pfet_03v3 w=1u\n")
    text, removed = remove_shorted_mos(".subckt c out g vdd vss\n" + dummies + kept + ".ends\n")
    assert removed == 2
    assert text == ".subckt c out g vdd vss\n" + kept + ".ends\n"
