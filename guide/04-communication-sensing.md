# 4. Quantum communication, cybersecurity and sensing

## Beyond computing

Quantum technologies are not restricted to running algorithms. Communication engineers investigate how to transmit quantum states or correlations. Metrology engineers exploit physical sensitivity to measure time, fields, acceleration, temperature and other quantities.

## Quantum communication

Photons can carry quantum information through optical links or free space. A quantum communication network must prepare, transmit, detect and sometimes store quantum states with sufficient performance. Loss, noise, distance, synchronization and device interfaces matter.

**Quantum key distribution (QKD)** aims to establish keys using quantum signals and an authenticated classical channel. Security analyses rely on protocol assumptions, device models and implementation details; equipment trust, authentication, key management and endpoint security remain relevant. QKD does not automatically provide a secure network.

**Quantum teleportation** transfers an unknown quantum state using shared entanglement plus classical communication. It does not physically transport matter, duplicate arbitrary quantum states or enable faster-than-light messaging.

**Quantum repeaters and quantum memories** are investigated to extend entanglement distribution and support future quantum networks. Practical performance depends on loss, memory lifetime, success probability and repeatable interfaces. A lab demonstration is not necessarily a scalable network infrastructure.

## Quantum computing and cryptography

Large fault-tolerant quantum computers could affect some widely deployed public-key schemes. Different classical cryptographic constructions have different implications, so generalized claims that quantum computers can immediately break all encryption are misleading.

Post-quantum cryptography (PQC) employs **classical** cryptographic algorithms designed to resist attacks by classical and quantum adversaries under stated security assumptions. It does not require quantum hardware or a quantum link. NIST approved FIPS 203, 204 and 205 in August 2024 (key encapsulation and digital signature standards); check current official guidance for actual migrations.

| QKD | PQC |
|---|---|
| Uses quantum signals and specialized communication equipment | Runs on conventional computing and network infrastructure |
| Addresses key establishment in specific protocol/settings | Includes classical algorithm families for key establishment and signatures |
| Needs authenticated channels, device security and operational validation | Needs integration, protocol upgrades, implementation and migration testing |

For real systems use established security guidance, standards, risk assessment and vetted implementations rather than teaching examples. See [NIST PQC standards](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography).

## Quantum sensing and metrology

The measurement principle is to connect a physical quantity to a change in a controlled quantum system. For example, an external field may change a spin's phase, and a measurement converts that phase into a measurable signal. Atomic clocks exploit precise atomic transitions; atomic interferometers can measure acceleration or gravity; suitable spin systems can detect magnetic fields. Many quantum-based sensors already exist; newer architectures pursue better precision, sensitivity or miniaturization.

**Illustrative Ramsey-style experiment.** A phase develops as a quantity is sensed over time. A final basis-change pulse converts phase into measurement probabilities. In the simplest idealized model, higher interrogation time gives a more rapidly changing signal with frequency. If coherence is lost, contrast falls. Sensitivity depends on both factors and readout noise; the best measurement time is not necessarily the longest. The local demonstration uses a generic exponential contrast model, not a calibrated sensor.

![Illustrative Ramsey fringes](../figures/ramsey.png)

| Potential application | Potential benefit | What still matters |
|---|---|---|
| Timing and synchronization | Stable time/frequency reference | Drift, transport, calibration and infrastructure |
| Navigation / geophysics | Sensitive inertial or gravity measurements | Vibration, field ambiguity, size, cost and integration |
| Biomedical research | Measurement of weak magnetic signals | Specificity, calibration, shielding and clinical validation |
| Materials and electronics | Local characterization of field or spin effects | Probe resolution, coupling, environmental robustness |

A quantum sensor can improve a measurement regime without accelerating a computer. It must still compete with classical sensors on sensitivity, dynamic range, repeatability, size, cost and operational reliability.

Sources: [NIST Quantum communications](https://www.nist.gov/quantum-communications) and [NIST Quantum Sensing Explained](https://www.nist.gov/quantum-information-science/quantum-sensing-explained).
