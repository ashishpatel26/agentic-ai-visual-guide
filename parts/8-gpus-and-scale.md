# Part 8: GPUs and Scale

The hardware, and how to spread work across it.

<img src="../images/parts/8-gpus-and-scale.png" width="100%" alt="">

[← Part 7: Model Training](7-model-training.md) · [Home](../README.md) · [Part 9: Putting It Together →](9-putting-it-together.md)

- [CPU vs GPU](#cpu-vs-gpu)
- [CUDA](#cuda)
- [VRAM and HBM](#vram-and-hbm)
- [Tensor Cores](#tensor-cores)
- [Memory Bandwidth](#memory-bandwidth)
- [FLOPs](#flops)
- [Data Parallelism](#data-parallelism)
- [Tensor Parallelism](#tensor-parallelism)
- [Pipeline Parallelism](#pipeline-parallelism)
- [Expert Parallelism](#expert-parallelism)
- [Sequence Parallelism](#sequence-parallelism)
- [ZeRO and FSDP](#zero-and-fsdp)
- [NCCL](#nccl)
- [NVLink and InfiniBand](#nvlink-and-infiniband)
- [TPUs](#tpus)
- [MIG](#mig)
- [Kubernetes for GPUs](#kubernetes-for-gpus)
- [Serving Engines](#serving-engines)
- [Capacity Planning](#capacity-planning)

---

## CPU vs GPU

A few strong cores, or thousands of simpler ones.

<a href="../images/104-cpu-vs-gpu.png"><img src="../images/104-cpu-vs-gpu.png" width="560" alt="CPU vs GPU: A few strong cores, or thousands of simpler ones."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Two expert chefs versus a hundred people peeling potatoes.
- **Why it helps:** GPUs make deep learning practical.
- **Watch out:** A GPU waiting for data is wasted money.

</details>

---

## CUDA

NVIDIA’s platform for running code on its GPUs.

<a href="../images/105-cuda.png"><img src="../images/105-cuda.png" width="560" alt="CUDA: NVIDIA’s platform for running code on its GPUs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** The operating manual and language a factory machine understands.
- **Why it helps:** A mature set of tools that most AI software supports.
- **Watch out:** Version mismatches between driver and library are common.

</details>

---

## VRAM and HBM

The GPU’s own memory; HBM is its very fast type.

<a href="../images/106-vram-and-hbm.png"><img src="../images/106-vram-and-hbm.png" width="560" alt="VRAM and HBM: The GPU’s own memory; HBM is its very fast type."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Your kitchen counter: small, close and precious.
- **Why it helps:** Decides which models fit at all.
- **Watch out:** Plan for the cache, not only the weights.

</details>

---

## Tensor Cores

GPU units made for fast matrix multiply-add.

<a href="../images/107-tensor-cores.png"><img src="../images/107-tensor-cores.png" width="560" alt="Tensor Cores: GPU units made for fast matrix multiply-add."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A machine that stamps a whole sheet of cookies.
- **Why it helps:** Large speed-up for AI maths.
- **Watch out:** You need supported number formats and kernels.

</details>

---

## Memory Bandwidth

How fast data moves between memory and compute.

<a href="../images/108-memory-bandwidth.png"><img src="../images/108-memory-bandwidth.png" width="560" alt="Memory Bandwidth: How fast data moves between memory and compute."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A wide highway versus a narrow lane to the factory.
- **Why it helps:** Often the real limit for token generation.
- **Watch out:** More FLOPs alone may not speed up your model.

</details>

---

## FLOPs

Count of floating point operations; a measure of work.

<a href="../images/109-flops.png"><img src="../images/109-flops.png" width="560" alt="FLOPs: Count of floating point operations; a measure of work."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Kilometres versus kilometres per hour.
- **Why it helps:** Rough estimate of training time and cost.
- **Watch out:** Peak figures are rarely reached in practice.

</details>

---

## Data Parallelism

Each GPU holds the whole model and takes part of the data.

<a href="../images/110-data-parallelism.png"><img src="../images/110-data-parallelism.png" width="560" alt="Data Parallelism: Each GPU holds the whole model and takes part of the data."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Three teachers marking different piles with one answer key.
- **Why it helps:** Simple and fast to scale training.
- **Watch out:** The model must fit on one GPU.

</details>

---

## Tensor Parallelism

Split each layer’s matrices across GPUs.

<a href="../images/111-tensor-parallelism.png"><img src="../images/111-tensor-parallelism.png" width="560" alt="Tensor Parallelism: Split each layer’s matrices across GPUs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Several people carrying one heavy table together.
- **Why it helps:** Runs layers too big for one GPU.
- **Watch out:** GPUs talk constantly, so they need fast links.

</details>

---

## Pipeline Parallelism

Different GPUs hold different layers.

<a href="../images/112-pipeline-parallelism.png"><img src="../images/112-pipeline-parallelism.png" width="560" alt="Pipeline Parallelism: Different GPUs hold different layers."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An assembly line with one station each.
- **Why it helps:** Fits very deep models.
- **Watch out:** Some GPUs sit idle while waiting. Use micro-batches.

</details>

---

## Expert Parallelism

Place different MoE experts on different GPUs.

<a href="../images/113-expert-parallelism.png"><img src="../images/113-expert-parallelism.png" width="560" alt="Expert Parallelism: Place different MoE experts on different GPUs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Specialists in different rooms of a hospital.
- **Why it helps:** Very large MoE models become practical.
- **Watch out:** A popular expert can overload its GPU.

</details>

---

## Sequence Parallelism

Split a long sequence across GPUs.

<a href="../images/114-sequence-parallelism.png"><img src="../images/114-sequence-parallelism.png" width="560" alt="Sequence Parallelism: Split a long sequence across GPUs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Proofreading a long book by sharing chapters.
- **Why it helps:** Lowers memory per GPU for long inputs.
- **Watch out:** Parts still need to share information.

</details>

---

## ZeRO and FSDP

Shard weights, gradients and optimizer state across GPUs.

<a href="../images/115-zero-and-fsdp.png"><img src="../images/115-zero-and-fsdp.png" width="560" alt="ZeRO and FSDP: Shard weights, gradients and optimizer state across GPUs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Flatmates splitting one set of books instead of buying three.
- **Why it helps:** Trains much larger models on the same hardware.
- **Watch out:** Extra communication can slow a weak network.

</details>

---

## NCCL

NVIDIA’s library for GPUs to exchange data.

<a href="../images/116-nccl.png"><img src="../images/116-nccl.png" width="560" alt="NCCL: NVIDIA’s library for GPUs to exchange data."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A group chat with fixed rules so messages arrive fast.
- **Why it helps:** Efficient multi-GPU and multi-node work.
- **Watch out:** One slow or broken link stalls the whole job.

</details>

---

## NVLink and InfiniBand

Fast connections inside and between servers.

<a href="../images/117-nvlink-and-infiniband.png"><img src="../images/117-nvlink-and-infiniband.png" width="560" alt="NVLink and InfiniBand: Fast connections inside and between servers."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Corridors inside an office, highway between offices.
- **Why it helps:** Keeps parallel GPUs busy.
- **Watch out:** Place tightly linked work on tightly linked GPUs.

</details>

---

## TPUs

Google’s chips designed for tensor maths.

<a href="../images/118-tpus.png"><img src="../images/118-tpus.png" width="560" alt="TPUs: Google’s chips designed for tensor maths."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A bread machine versus a full oven.
- **Why it helps:** Another strong option for large workloads.
- **Watch out:** Moving code between platforms takes work.

</details>

---

## MIG

Split one supported NVIDIA GPU into isolated parts.

<a href="../images/119-mig.png"><img src="../images/119-mig.png" width="560" alt="MIG: Split one supported NVIDIA GPU into isolated parts."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Dividing a hall into separate rooms.
- **Why it helps:** Small workloads share costly hardware safely.
- **Watch out:** Each slice has limited memory. Big models won’t fit.

</details>

---

## Kubernetes for GPUs

Schedule GPU workloads across a cluster.

<a href="../images/120-kubernetes-for-gpus.png"><img src="../images/120-kubernetes-for-gpus.png" width="560" alt="Kubernetes for GPUs: Schedule GPU workloads across a cluster."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A hotel desk assigning free rooms.
- **Why it helps:** Sharing, scaling and recovery in one place.
- **Watch out:** GPU pods start slowly because models are large.

</details>

---

## Serving Engines

Software built to run LLMs efficiently.

<a href="../images/121-serving-engines.png"><img src="../images/121-serving-engines.png" width="560" alt="Serving Engines: Software built to run LLMs efficiently."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A professional kitchen instead of a home stove.
- **Why it helps:** Far better throughput than a plain script.
- **Watch out:** Benchmark with your own traffic before choosing.

</details>

---

## Capacity Planning

Estimate GPUs needed for your traffic.

<a href="../images/122-capacity-planning.png"><img src="../images/122-capacity-planning.png" width="560" alt="Capacity Planning: Estimate GPUs needed for your traffic."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Ordering food for a wedding from the guest count.
- **Why it helps:** Avoids both outages and idle spend.
- **Watch out:** Averages hide peaks. Load test.

</details>

---

[← Part 7: Model Training](7-model-training.md) · [Home](../README.md) · [Part 9: Putting It Together →](9-putting-it-together.md)
