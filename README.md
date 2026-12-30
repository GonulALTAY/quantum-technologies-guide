# Quantum Technologies: A Practical Guide for Engineers

**From quantum information to computing, communication, sensing and machine learning**

Quantum technology is a family of approaches for controlling and exploiting quantum phenomena to process information, communicate and measure the physical world. Understanding where these approaches genuinely help is as important as knowing how to program a circuit.

This English-language educational guide connects the underlying principles with engineering use cases, realistic benefits, practical limitations, research choices and a suggested learning pathway. It is intended for engineers, computer scientists, educators and students beginning their journey into quantum technology.

**Repository maintainer:** Dr. Gönül Altay ([GitHub profile](https://github.com/GonulALTAY)). Proposed independent educational resource; review before publishing or teaching.

## Where do quantum technologies fit?

| Technology | What it does | Main potential benefit | What it does not imply |
|---|---|---|---|
| Quantum computing | Controls quantum states to implement algorithms | New methods for selected computational tasks | Every program runs faster |
| Quantum simulation | Models the behavior of quantum systems | Insight into difficult many-body systems and materials | Reliable industrial molecular predictions are automatic |
| Quantum communication | Distributes quantum states or correlations | New communication and key-establishment capabilities | Unconditional security or faster-than-light communication |
| Quantum sensing and metrology | Measures physical quantities using quantum properties | Precision, sensitivity or new measurement regimes | Every sensor must use a quantum computer |
| Quantum machine learning | Uses quantum operations within learning methods | New representations or methods to learn from quantum data | General superiority to classical AI |

Ordinary computers, networks and sensors remain indispensable. Quantum processors and classical resources are complementary.

## Explore the guide

| Chapter | Questions answered |
|---|---|
| [1. Foundations and history](guide/01-foundations.md) | What is a qubit? What do superposition, interference and entanglement really mean? |
| [2. Computing and hardware](guide/02-computing-hardware.md) | How are physical qubits controlled? Which hardware platforms exist? |
| [3. Algorithms and hybrid computing](guide/03-algorithms-hybrid.md) | Which problems motivate quantum algorithms? Where does HPC fit? |
| [4. Communication, security and sensing](guide/04-communication-sensing.md) | What is quantum networking? What is post-quantum cryptography? What can sensors measure? |
| [5. Applications and potential benefits](guide/05-applications.md) | How might quantum technology help science, energy, industry, health and education? |
| [6. AI, QML and QNLP](guide/06-ai-qml-qnlp.md) | How does quantum learning differ from classical ML, and what remains uncertain? |
| [7. Programming tools and ecosystem](guide/07-programming-tools.md) | Which frameworks should an engineer learn and how should experiments be verified? |
| [8. Learning and research roadmap](guide/08-roadmap.md) | What should students study next? How can a meaningful research problem be formulated? |
| [Glossary](guide/glossary.md) | Definitions in one place. |

## Three small, reproducible illustrations

![Interference illustration: phase transforms into measurement probability](figures/interference.png)

- **Interference:** two different relative phases can give the same Z-basis probabilities but different probabilities after a Hadamard. A classical mixture lacks that coherence.
- **Quantum sensing:** a simplified Ramsey-style phase measurement shows why interrogation time and contrast matter.
- **Quantum features:** overlapping encoded qubit states gives a simple kernel; we demonstrate that the same kernel can also be evaluated classically.

![Quantum feature map illustration](figures/feature_kernel.png)

The demonstrations use local NumPy calculations and seeded synthetic counts. They do not require credentials or claim hardware measurements or quantum advantage. Try:

```bash
python -m pip install -r requirements.txt
python -m demos.run
python -m unittest discover -s tests -v
```

[Walkthrough and expected observations](demos/README.md) · [Actual local validation log](results/test_log.txt)

## Scientific approach

This guide differentiates established mathematical results, laboratory demonstrations, standardized technology, and exploratory application proposals. A potential benefit is not a proven advantage. Resource requirements, accuracy, classical baselines, uncertainty, data access, and system-level cost must be evaluated together.

[Academic references and official documentation](REFERENCES.md).

No third-party presentation, image, private research code or dataset is redistributed. No license has been selected for this prepared repository; the maintainer may choose one before public distribution.
