# 6. Quantum AI, machine learning and natural language processing

## What is quantum machine learning?

Quantum machine learning (QML) investigates how quantum computation and machine learning may interact. It includes learning with quantum circuits, learning about quantum systems, and hybrid workflows where classical components perform substantial work. Quantum-inspired methods instead borrow mathematical ideas from quantum information but run on classical computing resources. These categories should be distinguished in publications and benchmarks.

| Classical ML | QML / hybrid ML |
|---|---|
| Input features, algorithms and model parameters represented classically | A quantum circuit can encode inputs into states and apply parameterized operations |
| Classical forward pass and learning algorithms (including gradient methods) | Measurements return samples or estimates; a classical procedure commonly updates parameters |
| Strong baselines exist for most established data modalities | Research is investigating settings where quantum resources offer useful new representations or efficiencies |
| Quality measured on held-out data and matched costs | Same requirements, plus encoding, circuit, shot and backend costs |

## From data to circuit

Data encoding is the bridge between classical vectors and quantum states. Choices determine which information is preserved, which model is possible and how costly preparation becomes.

| Encoding | Core idea | Strength | Limitation |
|---|---|---|---|
| Basis | Represent a binary string as a computational basis state | Simple preparation | Requires discretization for continuous features |
| Angle | Map features to rotation angles | Straightforward circuit construction | Scaling and periodicity matter; adding features can require extra qubits or depth |
| Amplitude | Normalize a vector and represent it as amplitudes | n qubits can mathematically represent 2^n amplitudes | Generic preparation and readout can be expensive; normalization loses scale unless retained separately |
| Re-uploading / feature maps | Repeated encoding with chosen gate structure | Flexible design and richer representations | Extra circuit depth, optimization and noise cost |

A quantum feature map may produce a high-dimensional state space, but high dimension alone does not guarantee useful separation, better generalization or computational advantage. The optional demonstration compares a simple single-qubit overlap kernel with its exact classical formula.

![Feature encoding kernel](../figures/feature_kernel.png)

## Model families

- **Variational quantum classifier (VQC) / quantum neural network (QNN):** data encoding, parameterized gates, measurements and a classical optimizer. May include classical neural layers. A circuit is not simply a neural network with gates substituted for nonlinear activations; encoding and measurement structures matter.
- **Quantum kernels:** use overlaps or related quantum-feature similarities as input to a classical kernel method. Evaluate matrix construction cost and compare with classical kernels, including classically tractable equivalents.
- **Quantum convolutional neural networks (QCNN):** circuit architectures inspired by hierarchical convolution/pooling, particularly interesting for quantum data and structured problems. Demonstrations do not automatically generalize to large image datasets.
- **Quantum autoencoders:** learn compact quantum representations or subspaces; classical anomaly detection applications require explicit encoding, reconstruction/score design and fair baselines.
- **Quantum generative models and QGANs:** explore generating distributions or quantum data; the generator, discriminator and output can be classical, quantum or hybrid. Quality, diversity, trainability and sample costs require separate assessment.

## Quantum natural language processing (QNLP)

QNLP is not a single model family. One research stream maps compositional language structures to quantum circuits or tensor diagrams. In DisCoCat (distributional compositional categorical) models, grammatical composition specifies how word meanings combine. A high-level toolkit such as lambeq supports stages from text and syntactic representation to diagrams and circuit/tensor models. These are promising research tools for specific NLP tasks, not established replacements for large language models.

Other research considers quantum feature maps, quantum kernel methods, quantum-inspired embeddings and attention-like transformations. For example, a complex or probability-normalized similarity function could be used as an experimental alignment mechanism in a classical model. If it runs entirely on classical hardware, describe it as quantum-inspired, not as a QPU algorithm. A proposed quantum attention module must account for the cost of preparing large classical representations, evaluating the required outputs, and integrating them with conventional computation.

### Why language and evaluation matter

Performance on English does not guarantee performance on morphologically complex or less-resourced languages. Consider language-specific preprocessing, domain terminology, dataset quality, training/test separation and multilingual baselines. For scientific text summarization, evaluate source fidelity, numerical consistency, unsupported statements and content omissions in addition to automatic textual similarity metrics. A fluent output can be factually incorrect.

## When to use classical ML and when to investigate QML

Classical ML is a sensible default for most production image, speech, text and tabular problems: mature tools, scalable hardware and strong reference methods are already available. Consider QML as a research candidate when there is a specific quantum data source, a hypothesized feature-map advantage, a meaningful physics problem or another clearly justified computational structure.

A fair experiment should specify:
1. Identical data splits, appropriate preprocessing and clear evaluation measures.
2. Matched tuning effort and suitable classical references.
3. Repeated seeds, uncertainty and an explicitly reported selection protocol.
4. Full encoding, optimization, measurement and hardware costs.
5. What would falsify the claimed improvement.

**Research reading:** [Cerezo et al., challenges and opportunities](https://www.nature.com/articles/s43588-022-00311-3), [QNLP pipeline](https://arxiv.org/abs/2005.04147), [lambeq](https://arxiv.org/abs/2110.04236), [QCNN](https://arxiv.org/abs/1810.03787), [quantum adversarial learning](https://arxiv.org/abs/1804.09139).
