# 3. Quantum algorithms and hybrid systems

## Why use a quantum computer?

A quantum computer manipulates amplitudes according to a mathematical program. A useful algorithm exploits structure, interference, entanglement or access to quantum data in a way that changes how resources scale or enables a new task. An exponentially large state space does not imply an exponential speedup for every problem.

| Algorithm family | Problem or research purpose | Benefit under appropriate assumptions | Caveat |
|---|---|---|---|
| Deutsch–Jozsa / Bernstein–Vazirani | Promise and hidden-information problems | Clear examples of reduced oracle queries | Special input promises and oracle models |
| Grover search | Find a marked item in an unstructured space | Quadratic query reduction for a single marked item | Oracle construction and total cost can dominate |
| Shor factoring | Integer factoring / discrete logarithms | Polynomial-time quantum algorithms with implications for public-key cryptography | Large reliable fault-tolerant computing required for threatening practical key sizes |
| Phase estimation | Estimate eigenphase of a unitary | Useful component of quantum simulation and other algorithms | State preparation, controlled evolution and desired precision can be costly |
| Variational quantum eigensolver (VQE) | Find a low-energy state of a Hamiltonian | Hybrid experimental design for quantum systems | Trainability, sampling cost, ansatz and classical competition |
| QAOA and quantum annealing | Explore structured optimization formulations | Alternative approaches to hard optimization problems | No general proof of superior practical performance across optimization tasks |

Quantum annealing, gate-based algorithms and analog quantum simulators have different computational models. Avoid treating results from one as proof of the capabilities of another. A classical simulation of a quantum circuit is a useful correctness reference, not physical QPU performance.

## Quantum simulation

The quantum systems governing molecules and materials may be difficult to describe with classical methods at certain scales. Quantum simulation can represent relevant dynamics more naturally in suitable problem models. The eventual goal is improved scientific insight into energy spectra, reaction pathways, materials or complex many-body behavior. Resource estimates, noise, verification and accuracy compared with reliable classical approaches remain essential.

## Hybrid quantum–classical workflow

```mermaid
flowchart LR
    A[Classical data and problem] --> B[Encoding and circuit design]
    B --> C[Quantum processor or simulator]
    C --> D[Measurement and estimates]
    D --> E[Classical evaluation or optimizer]
    E -->|Updated parameters| B
    E --> F[Validated result]
```

Most practical workflows require classical processing. CPUs and GPUs prepare data and optimize parameters; HPC infrastructure can manage multiple experiments, perform simulations and support data handling. Whether physical quantum resources add value depends on the selected task and system-level costs.

For a variational model, initialize parameters, prepare the state, measure an objective, and update parameters. Each update can require many circuits and shots. Data preparation, queueing, transfer, postprocessing and repeated evaluations may dominate wall-clock time. For independent circuit sweeps, batching can reduce some overhead; dependent iterations require results before the next update.

## Evaluating advantage

1. Define the input, output, quality metric and required precision.
2. Select a strong classical baseline, including reasonable preprocessing and tuning.
3. Count circuit preparation, compilation, physical execution, repeated shots and classical postprocessing.
4. Account for hardware and simulator uncertainty, errors and resources.
5. Report problem sizes, run distributions and limitations, not only the best run.

A mathematically proven query improvement is different from a hardware experiment showing lower time at a matched accuracy. Both are different from a production system delivering lower total cost or better scientific value.

**Further reading:** [Preskill, NISQ era and beyond](https://arxiv.org/abs/1801.00862); [Grover's original search paper](https://arxiv.org/abs/quant-ph/9605043).
