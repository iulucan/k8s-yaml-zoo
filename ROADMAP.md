# CKAD and CKA roadmap

Goal: pass **CKAD**, then **CKA**, at two hours of study a day.
Target exams: CKAD in April 2027, CKA in July 2027. Latest date for both: September 2027.

## Schedule

| Window (2027) | Phase | Issues |
| --- | --- | --- |
| 4 – 10 Jan | Lab setup | #4 |
| 11 – 17 Jan | Baseline assessment | #5 |
| 18 – 31 Jan | CKAD: design and build (20%) | #6 |
| 1 – 21 Feb | CKAD: environment, configuration and security (25%) | #7 |
| 22 – 28 Feb | CKAD: deployment (20%) | #8 |
| 1 – 14 Mar | CKAD: services and networking (20%) | #9 |
| 15 – 21 Mar | CKAD: observability and maintenance (15%) | #10 |
| 22 Mar – 11 Apr | CKAD mock exams | #11 |
| 12 – 18 Apr | **CKAD exam** | #12 |
| 19 Apr – 9 May | CKA: architecture, installation, configuration (25%), including the kubeadm lab | #13, #35 |
| 10 – 16 May | CKA: workloads and scheduling (15%) | #14 |
| 17 – 23 May | CKA: services and networking (20%) | #15 |
| 24 – 30 May | CKA: storage (10%) | #16 |
| 31 May – 20 Jun | CKA: troubleshooting (30%) | #17 |
| 21 Jun – 11 Jul | CKA mock exams | #18 |
| 12 – 18 Jul | **CKA exam** | #19 |
| 19 Jul – 30 Sep | Buffer and retakes | |

The baseline assessment may move time between topics. It does not move the exam targets.

## Lab

Disposable clusters, one node first.

| Phase | Tool | Cluster | Size | When |
| --- | --- | --- | --- | --- |
| CKAD | minikube, vfkit driver, profile `training` | one node, containerd, Calico | 2 vCPU, 3 GB RAM, 20 GB disk | from the setup week |
| CKA | Multipass VMs with kubeadm | `k8s-cp1`, workers `k8s-w1` and `k8s-w2` when a topic needs them | 2 vCPU each, 2 to 3 GB RAM | from the CKA phase |

Kubernetes follows the exam version. For the CKA upgrade practice the cluster is
rebuilt one minor version behind it. Ingress, Gateway API, StorageClass and Metrics
Server are added with their topics. Setup and teardown steps are kept under
`k8s-hands-on/`.

## A two-hour session

| Minutes | Activity |
| --- | --- |
| 20 | Timed `kubectl` drills on earlier topics |
| 80 | Hands-on tasks for the current topic |
| 20 | Write down what failed, commit, clean up |

Weekly rhythm: five days on the current topic, one day of timed mixed tasks,
one day to repeat failures and catch up.

## Rules for progress

- A box is ticked only when a commit or note shows the task was done.
- A topic counts as learned when its tasks can be solved without notes, within time.
- If a topic overruns its window, its open tasks move to the weekly catch-up day.

## Exam facts

Checked on 21 December 2026. Recheck before buying, as they change.

| | CKAD and CKA |
| --- | --- |
| Format | Online, proctored, performance-based, command line |
| Duration | 2 hours |
| Passing score | 66% |
| Kubernetes version | 1.37 |
| List price | USD 445 each |
| Included | One retake, two simulator attempts (36 hours of access each) |
| Eligibility | 12 months from purchase to take the exam |
| Certificate validity | 2 years |

During the exam: `kubernetes.io/docs`, `kubernetes.io/blog`, `helm.sh/docs` and
links in the task's Quick Reference box; CKA also allows `gateway-api.sigs.k8s.io`.

Sources: [exam FAQ](https://docs.linuxfoundation.org/tc-docs/certification/faq-cka-ckad-cks),
[allowed resources](https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed),
[curriculum](https://github.com/cncf/curriculum).
