# 7. Programming tools and ecosystem

An engineer should select a tool that fits the scientific task, not a framework based on brand popularity or advertised speed. Several ecosystems can express similar circuits; their APIs, simulation methods, native-gate conventions, classical interfaces and supported devices differ.

| Tool | Good starting use | Official learning material |
|---|---|---|
| Qiskit | Circuit construction, operators, measurement and transpilation; quantum backend workflows | [Qiskit docs](https://quantum.cloud.ibm.com/docs/en/qiskit) |
| PennyLane | Differentiable circuits, variational learning, hybrid Python models and quantum chemistry | [PennyLane docs](https://docs.pennylane.ai/en/stable/) |
| Cirq | Circuit-level development and device-oriented modeling | [Cirq docs](https://quantumai.google/cirq/start/intro) |
| Amazon Braket | Quantum SDK, local simulation and supported cloud execution | [Local simulator docs](https://docs.aws.amazon.com/braket/latest/developerguide/braket-send-to-local-simulator.html) |
| Q# and Quantum Development Kit | Quantum language, local development and resource estimation | [Microsoft Learn](https://learn.microsoft.com/en-us/azure/quantum/overview-what-is-qsharp-and-qdk) |
| Qibo | Quantum simulation and hardware/software middleware | [Qibo](https://qibo.science/qibo/latest/) |
| CUDA-Q | Hybrid programming for heterogeneous CPU/GPU/QPU environments | [CUDA-Q docs](https://nvidia.github.io/cuda-quantum/) |
| lambeq | Compositional language representations and QNLP research workflows | [lambeq paper](https://arxiv.org/abs/2110.04236) |

Other specialized ecosystems include TensorFlow Quantum for Cirq/TensorFlow workflows, photonic continuous-variable libraries such as Strawberry Fields, and Quil/PyQuil tools. Consult their maintained documentation and dependency requirements before selecting them; this guide does not make compatibility, current active-service, hardware availability or price claims.

OpenQASM is a quantum circuit description/intermediate language, not a general replacement for host-side Python or C++. It can support instructions and real-time classical control, depending on language version and implementation. Check [OpenQASM documentation](https://openqasm.com/intro.html) and backend support rather than assuming that every language construct can execute on every device.

## Recommended first steps

1. **Foundations:** learn linear algebra, probability, complex numbers, qubit states and measuring in different bases.
2. **Circuit programming:** implement small H, X, CNOT and rotation circuits. Check wire order, normalization and expected probabilities on a local simulator.
3. **Algorithms:** complete state preparation, Deutsch, Grover and teleportation exercises with mathematical checks.
4. **Tool specialization:** use PennyLane for differentiable hybrid models or Qiskit/Cirq for detailed circuit development. Learn only the APIs needed for the task.
5. **Research practice:** preserve environment versions, instrument resource use, compare results and study failure modes.
6. **Hardware:** use authorized facilities, adhere to provider policies, validate small circuits and record backend calibration and compilation data before larger runs.

## Simulator versus device

A statevector simulator computes a mathematical vector on classical hardware. A density-matrix simulator represents mixed states at a higher memory cost. Specialized methods such as stabilizer or tensor-network simulation exploit circuit structure and can be more efficient for appropriate examples. A physical QPU runs supported gates and measurements; access may require credentials, permissions, queueing and resources.

A simulator that returns exact probabilities is not demonstrating the same observation as a finite-shot physical device. Use a consistent comparison protocol. The guide's demonstrations require only NumPy and Matplotlib; none of the listed SDKs were run as part of this repo, and no credentials or cloud access are requested.
