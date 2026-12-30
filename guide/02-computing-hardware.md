# 2. Quantum computing and hardware

## What is inside a quantum computer?

A quantum computing system comprises much more than its quantum processing unit (QPU):

- A quantum device containing controllable physical systems used as qubits.
- Environmental preparation such as cooling, vacuum or optical stabilization, depending on the technology.
- Control electronics and/or lasers that implement gates and time measurements.
- Readout and signal processing to convert observations into useful classical records.
- Classical software, compilation, resource management, calibration and error-control logic.

A dilution refrigerator is a recognizable part of many superconducting quantum systems because the circuit must operate at cryogenic temperatures. It is not a universal requirement for all qubit technologies. Trapped ions, neutral atoms and photons have different control and environmental requirements.

## Major physical approaches

| Platform | Encoding / control idea | Why it can be attractive | Principal engineering challenge |
|---|---|---|---|
| Superconducting circuits | Engineered circuit energy levels and microwave control | Fast gates and integrated fabrication | Cryogenics, coherence, crosstalk and connectivity |
| Trapped ions | Internal atomic states, electric trapping, often optical control | High-quality operations, flexible coupling in some architectures | Gate time, motion, optical control and scaling |
| Neutral atoms | Individually trapped atoms, Rydberg interactions | Rearrangeable arrays and simulation capabilities | Atom loss, gate/readout fidelity, control complexity |
| Photonic systems | Quantum information in optical modes | Natural communication carrier and optical processing | Loss, probabilistic operations, sources/detection |
| Semiconductor spin qubits | Electron or nuclear spins in engineered structures | Potential compatibility with semiconductor technology | Uniformity, readout, noise and cryogenic integration |
| Emerging topological approaches | Encode information in structures designed to suppress certain local disturbances | Potential intrinsic protection | Demonstrating reliable scalable protected operations |

Neither platform choice nor raw qubit count alone determines useful performance. The intended workload, connectivity, gate fidelity, coherence, native instructions, readout errors, control, system overhead and supported error correction all matter.

## Gates and circuits

A gate is a controlled transformation. Familiar examples include X (bit flip), Z (phase flip), H (Hadamard basis change), parameterized rotations and controlled operations such as CNOT. A circuit describes their sequence, including preparation and measurement. Compilation maps logical instructions onto the device, sometimes introducing additional operations or changing scheduling.

```text
Bell preparation:
q0: |0> -----H-----control-----M
                       |
q1: |0> --------------X-------M
```

The ideal result is an equal coherent superposition of |00⟩ and |11⟩. Computational-basis counts alone are insufficient to establish entanglement: coherence-sensitive measurements are also needed. See the optional demonstrations for a similarly phase-sensitive example.

## Noise, error mitigation and error correction

Decoherence involves loss of quantum information through unwanted interactions. Other errors can arise from imperfect gates, uncertain readout, leakage or environmental fluctuations. Errors accumulate depending on the circuit and hardware, so practical computation is constrained by more than the width of the register.

Error mitigation attempts to reduce some biases in estimates using additional data or modeling; it usually incurs extra costs and is not a replacement for fault tolerance. Quantum error correction distributes a logical qubit across multiple physical systems and extracts error syndromes without directly learning the encoded unknown state. Fault-tolerant techniques seek to make long computations reliable using error correction and carefully engineered operations. Physical-qubit overhead and achievable logical-error rates are critical.

## Engineering evaluation checklist

- Identify native instructions, qubit connectivity and compilation constraints.
- Report circuit depth, two-qubit gates and measurement overhead.
- Compare ideal simulation, noise models and actual observations.
- Distinguish physical and logical qubits; identify the applicable error-control strategy.
- Use repeat experiments and appropriate uncertainty; track calibration, resource use and failure rates.

**Related portfolio topics:** quantum hardware architectures, topological quantum computing and quantum–HPC integration. These provide deeper material beyond this introductory overview.
