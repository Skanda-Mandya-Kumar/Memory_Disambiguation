# Memory Disambiguation
## Motivation
While exploring register renaming and speculative execution, I became curious about a dependency that cannot be resolved just by looking at register names: two instructions might access the same memory location without knowing it at dispatch. I wanted to understand how a CPU can keep independent loads moving without sacrificing correctness.
## Problem Statement
Waiting for every older store address wastes parallelism, but bypassing an unresolved store can expose stale data. The challenge is to predict dependencies, forward the youngest older store's bytes, and recover when speculation fails.
## Architecture
```mermaid
flowchart LR
 Trace --> LSQ --> Predictor --> Load
 LSQ --> Forwarding --> Load
 Load --> Validate --> Replay
 Validate --> Retire --> Memory
```
Educational single-core trace model; not a full RISC-V CPU or RVWMO implementation.
## Reference
Chrysos and Emer, Memory Dependence Prediction Using Store Sets, ISCA 1998, https://doi.org/10.1109/ISCA.1998.694770
