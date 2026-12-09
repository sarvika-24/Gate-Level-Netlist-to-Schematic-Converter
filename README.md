<img width="986" height="235" alt="image" src="https://github.com/user-attachments/assets/13358ae1-801e-47c7-a193-dd1786205aa0" /># Gate-Level Netlist to Schematic Converter

## 📌 Project Overview

Developed a Python-based tool to convert gate-level Verilog netlists into schematic-style connectivity diagrams using Graphviz.

The tool parses gate instances, identifies input/output ports and internal signals, maps gate-level connections, and automatically generates a graphical representation of the circuit.

## 🛠️ Technologies Used

- Python
- Verilog HDL
- Graphviz
- Regular Expressions (Regex)

## ⚙️ Project Workflow

1. Read the gate-level Verilog netlist.
2. Remove Verilog comments from the source file.
3. Extract module input and output ports.
4. Parse standard-cell instances and their named pin connections.
5. Identify signal drivers and gate connectivity.
6. Generate a schematic-style connectivity diagram using Graphviz.
7. Export the generated diagram as a PNG image.

## ✨ Key Features

- Automated Verilog netlist parsing.
- Gate instance and pin extraction.
- Input, output, and internal signal identification.
- Gate-to-signal connectivity mapping.
- Color-coded graphical representation.
- Automatic PNG schematic generation.

## 🎨 Color Representation

| Color | Description |
|---|---|
| Pale Green | Input signals |
| Light Salmon | Output signals |
| Light Blue | Internal signals |
| Khaki | Inout signals |
| Light Goldenrod | Logic gate instances |

## 📂 Project Structure

```text
Gate-Level-Netlist-to-Schematic-Converter/
│
├── src/
│   └── main.py
├── netlist/
│   └── fulladder.v
├── output/
│   └── connectivity.png
├── requirements.txt
└── README.md
```

## 🚀 Execution

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install Graphviz

Install Graphviz and configure its executable path in the system environment variables.

### Step 3: Provide the Verilog Netlist

Place the gate-level Verilog netlist in the input directory.

### Step 4: Execute the Python Script

```bash
python main.py
```

### Step 5: View the Output

The generated schematic-style connectivity diagram is saved as:

```text
output/connectivity.png
```
for example ,fulladder output:
<img width="632" height="210" alt="image" src="https://github.com/user-attachments/assets/669d0fea-85d5-4d30-8cd0-be3693ac5142" />


## 🎓 Learning Outcomes

- Understanding gate-level Verilog netlists.
- Python-based netlist parsing.
- Regular expression-based text processing.
- Logic gate connectivity analysis.
- Graph-based circuit visualization.
- Automated schematic generation.

## 🔮 Future Improvements

- Support for different gate-level netlist formats.
- Support for positional port connections.
- Improved handling of bus signals.
- Visualization of larger digital circuits.
- Support for multiple standard-cell libraries.

## 🧰 Tools

Python | Verilog HDL | Graphviz
