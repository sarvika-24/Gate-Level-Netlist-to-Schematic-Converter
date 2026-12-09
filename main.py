import re
from pathlib import Path
from graphviz import Digraph

INPUT_FILE = Path("fulladder.v")
OUTPUT_DIR = Path("output")

# NEW: colors are easy to change here
COLOR_INPUT = "palegreen"
COLOR_OUTPUT = "lightsalmon"
COLOR_INTERNAL = "lightblue"


def remove_comments(text):
    """Remove Verilog comments."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//.*", "", text)
    return text


# NEW: find which nets are module inputs / outputs
def parse_ports(text):
    """Return (inputs, outputs) as sets of base signal names (no bit-selects)."""
    inputs, outputs = set(), set()
    keywords = {"wire", "reg", "signed"}

    def add(direction, name):
        if direction == "input":
            inputs.add(name)
        elif direction == "output":
            outputs.add(name)
        elif direction == "inout":
            inputs.add(name)
            outputs.add(name)

    # ANSI-style header: module top (input a, input b, output y);
    header = re.search(r"\bmodule\s+[\w$]+\s*\((.*?)\)\s*;", text, flags=re.S)
    if header:
        direction = None
        for item in header.group(1).split(","):
            words = [w for w in re.sub(r"\[[^\]]*\]", "", item).split()
                     if w not in keywords]
            if not words:
                continue
            if words[0] in {"input", "output", "inout"}:
                direction = words[0]
                words = words[1:]
            if words and direction:
                add(direction, words[-1])
        text = text.replace(header.group(0), "", 1)

    # Body-style declarations: input [3:0] a, b;
    for direction, body in re.findall(r"\b(input|output|inout)\b([^;]*);", text):
        for item in body.split(","):
            words = [w for w in re.sub(r"\[[^\]]*\]", "", item).split()
                     if w not in keywords]
            if words:
                add(direction, words[-1])

    return inputs, outputs


def parse_netlist(filename):
    text = filename.read_text(encoding="utf-8")
    text = remove_comments(text)

    inputs, outputs = parse_ports(text)  # NEW

    pattern = re.compile(
        r"\b([A-Za-z_$][\w$]*)\s+"
        r"(\\[^\s]+|[A-Za-z_$][\w$]*)\s*"
        r"\((.*?)\)\s*;",
        re.S
    )

    cells = []

    for match in pattern.finditer(text):
        cell_type, instance, pin_text = match.groups()

        if cell_type.lower() in {
            "module", "input", "output", "inout", "wire",
            "reg", "assign", "parameter"
        }:
            continue

        pins = re.findall(
            r"\.([A-Za-z_$][\w$]*)\s*\(\s*([^()]+?)\s*\)",
            pin_text
        )

        if not pins:
            continue

        cells.append({
            "type": cell_type,
            "name": instance.lstrip("\\"),
            "pins": {
                pin: signal.strip()
                for pin, signal in pins
            }
        })

    if not cells:
        raise ValueError(
            "No named-pin cell instances found. "
            "Check the input netlist format."
        )

    return cells, inputs, outputs  # NEW


# NEW: pick node color by port direction
def net_color(signal, inputs, outputs):
    base = re.sub(r"\[.*?\]", "", signal)  # a[3] -> a
    if base in inputs and base in outputs:
        return "khaki"  # inout
    if base in inputs:
        return COLOR_INPUT
    if base in outputs:
        return COLOR_OUTPUT
    return COLOR_INTERNAL


def create_graph(cells, inputs, outputs):
    OUTPUT_DIR.mkdir(exist_ok=True)

    graph = Digraph("Netlist")
    graph.attr(
        rankdir="LR",
        label="Gate-Level Netlist Connectivity",
        labelloc="t",
        splines="ortho"
    )

    graph.attr("node", fontname="Arial", fontsize="10")
    graph.attr("edge", fontname="Arial", fontsize="8")

    for cell in cells:
        graph.node(
            "CELL_" + cell["name"],
            f'{cell["name"]}\n{cell["type"]}',
            shape="box",
            style="rounded,filled",
            fillcolor="lightgoldenrod1"
        )

    signal_drivers = {}

    for cell in cells:
        for pin, signal in cell["pins"].items():
            if pin.upper() in {"Y", "Z", "ZN", "Q", "QN"}:
                signal_drivers.setdefault(signal, []).append(cell["name"])

    created_nets = set()  # NEW: create each net node once

    for cell in cells:
        cell_node = "CELL_" + cell["name"]

        for pin, signal in cell["pins"].items():
            signal_node = "NET_" + signal

            if signal_node not in created_nets:
                graph.node(
                    signal_node,
                    signal,
                    shape="ellipse",
                    style="filled",
                    fillcolor=net_color(signal, inputs, outputs)  # CHANGED
                )
                created_nets.add(signal_node)

            if cell["name"] in signal_drivers.get(signal, []):
                graph.edge(cell_node, signal_node, label=pin)
            else:
                graph.edge(signal_node, cell_node, label=pin)

    output_path = graph.render(
        filename="connectivity",
        directory=str(OUTPUT_DIR),
        format="png",
        cleanup=True
    )

    print(f"Parsed {len(cells)} cell instances.")
    print(f"Inputs: {sorted(inputs)}")
    print(f"Outputs: {sorted(outputs)}")
    print(f"Diagram saved to: {output_path}")


def main():
    try:
        cells, inputs, outputs = parse_netlist(INPUT_FILE)  # CHANGED

        print("Cells found:")
        for cell in cells:
            print(f'  {cell["name"]}: {cell["type"]}')

        create_graph(cells, inputs, outputs)  # CHANGED

    except (OSError, ValueError, RuntimeError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
