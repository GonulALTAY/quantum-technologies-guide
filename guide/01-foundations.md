# 1. Foundations and historical context

## What makes a technology quantum?

Nearly all electronic devices depend on quantum physics in some way. The term *quantum technologies* often emphasizes systems in which individual or collective quantum states can be prepared, controlled, coupled and read out deliberately. This goes beyond relying on the material properties of a conventional transistor.

Quantum information science brings together physics, mathematics, information theory and engineering. Quantum computing is one branch; sensing, communication and quantum simulation are equally important. These technologies do not share one universal measure of success. A sensor might be evaluated by sensitivity; a network by link reliability; a computer by an algorithm's accuracy, time and resource consumption.

## Historical milestones

| Period | Development |
|---|---|
| Early 20th century | Quantum theory established a mathematical account of matter and radiation at microscopic scales. |
| Mid-20th century | Developments in information theory, computation, lasers, semiconductors and atomic clocks laid important foundations. |
| 1980s | Theoretical work, including Feynman's physical simulation idea and Deutsch's quantum computation model, linked quantum mechanics with computation. |
| 1990s | Shor's factoring algorithm, Grover's search algorithm and quantum error-correction concepts clarified both opportunities and requirements. |
| 2000s–2010s | Laboratory control of several physical qubit types advanced; programmable small processors and simulation experiments became increasingly accessible. |
| Recent research | Efforts focus on reliable computation, error correction, networking, sensing, system integration and the conditions for useful quantum advantage. |

The evolution is not a straight line in which all applications mature together. Atomic clocks and quantum-based sensing predate modern programmable quantum computers by decades.

## Bits, qubits and amplitudes

A classical bit represents 0 or 1. A pure qubit can be represented as

$$ |\psi\rangle=\alpha|0\rangle+\beta|1\rangle, \qquad |\alpha|^2+|\beta|^2=1. $$

The amplitudes are complex numbers. A computational-basis measurement yields 0 or 1 with probabilities given by their squared magnitudes. Amplitude is not probability. Relative phase can change subsequent measurements even when the immediate probabilities are identical.

The Bloch sphere represents pure single-qubit states as points on a unit sphere, with |0⟩ and |1⟩ at opposite poles; mixed states lie inside the sphere. A global phase does not change observable physics. Moving from one pure qubit to many gives a state space with 2^n complex amplitudes for n qubits. This powerful mathematical representation does **not** provide direct access to 2^n classical answers: measurement is restricted.

## Three essential phenomena

**Superposition.** A controllable coherent combination of basis states, rather than a bit whose value we merely do not know. A classical fifty-fifty mixture and an equal quantum superposition can both produce half zero and half one when measured in the computational basis. Other measurements distinguish them.

**Interference.** Quantum amplitudes combine with signs and phases, strengthening some possible outcomes and suppressing others. This is a computational resource, not the same thing as environmental noise or a probability of collapse. For example, H followed by H returns |0⟩ to |0⟩; without coherence, the second H does not recreate that deterministic result.

**Entanglement.** Some joint quantum states cannot be described as independent single-system states. A Bell pair has correlated measurement outcomes but is not simply two identical unknown classical bits; appropriate measurements reveal additional correlations. Entanglement is useful for information protocols and quantum algorithms, but cannot send information faster than light.

![Interference compared with an incoherent mixture](../figures/interference.png)

## How to think like an engineer

For any quantum proposal, ask: What state is prepared? What operation changes it? What is observed? Which property is essential? What physical or computational errors influence the result? These questions distinguish a scientifically meaningful proposal from a description based solely on terminology.

**Explore further:** [IBM Basics of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information) and [NIST Quantum information science](https://www.nist.gov/quantum-information-science).
