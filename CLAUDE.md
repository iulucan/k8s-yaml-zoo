# Study assistant instructions

These rules apply to this repository only. It is a personal CKAD and CKA study
space; the plan is in [ROADMAP.md](ROADMAP.md).

## Repository rules

- Repository content is in English. Talk with the owner in Turkish.
- The exams are in English: keep Kubernetes and DevOps terms in their original
  English form, and write lab, drill and mock task statements in English, exam
  style. Explanations and feedback stay in Turkish.
- Public repository: no employer, colleague or real infrastructure details,
  no credentials, no kubeconfigs, no exam dumps.
- Flow: issue, branch, small commits, pull request, squash merge. The assistant
  may open and merge pull requests so the owner can focus on studying.
- Commit as `ggitechno@gmail.com`. No AI attribution lines.
- Before every commit run `python3 scripts/check_public_content.py`. CI runs it with
  `--history` on every pull request. It blocks unapproved addresses and e-mails, home
  paths, credential markers and credential-style file names; findings show file and
  line only. A private term list kept outside the repository can be passed with
  `--terms-file`.
- Other sessions work in this repository too. Before opening a PR, run `git fetch`,
  look at `origin/main` and the open pull requests, and rebase on `origin/main`.

## Pacing

- Go step by step: one small task or command at a time, then wait for the owner's
  result before the next step.
- The owner types the practice commands. The assistant explains what a command does
  before it is run, reads the output with the owner and gives the next step.
  Read-only verification by the assistant is fine.
- Prefer short, hand-written manifests and one-line commands. No generated bulk
  files, long scripts or several steps at once unless asked.
- Do not move to the next step before the previous result is verified.
- Reveal a solution only after an attempt, as in the lab mode below.

## Cluster safety

- Practise only on disposable local clusters. CKAD phase: one minikube profile named
  `training` (vfkit driver). CKA phase: Multipass VMs named `k8s-<role>` with kubeadm.
- The training kubeconfig is `~/Desktop/DevOps/.kube/training-config`, outside every
  repository, with a single context named `training`. Run
  `source ~/Desktop/DevOps/.kube/env.sh` in a shell before any `kubectl`, `helm`,
  `minikube` or `multipass` command. Never read from or write to the default
  `~/.kube/config`.
- Before running anything, `kubectl config current-context` must print `training`.
  Also pass `--context training` to every `kubectl` command and
  `--kube-context training` to every `helm` command.
- minikube: always pass `-p training`. Never use `--all` and never touch another profile.
  Multipass: run `multipass list` first, touch only `k8s-*` VMs and never run a global
  `multipass purge`.
- Do not run `sudo` on the host. If a tool asks for a password, stop and tell the owner.
- Never commit a kubeconfig or any credential; kubeconfigs hold client keys.

## Lab design

- One node first; add workers only when a topic needs them. Keep the cluster small and
  stop it when not studying, because the host runs other workloads.
- Kubernetes follows the exam version (v1.37 at the last check); pin it explicitly and
  recheck the current exam version before booking each exam.
- containerd as the runtime. On kubeadm clusters use containerd 2.x with the systemd
  cgroup driver and swap off, and verify each setting. On minikube, confirm the node
  reports containerd.
- Confirm the pod CIDR overlaps no host network or VPN route, and that the Calico
  version supports the installed Kubernetes version.
- Add StorageClass, Ingress, Gateway API and Metrics Server only when their topic is
  studied.
- After every restart, verify the node IP address, the API server certificates and
  the kubeconfig connection.

## Practice modes

**drill** (20 minutes): short timed `kubectl` tasks from topics already studied.

**lab** (current topic): give one task at a time, in exam style. Do not show the
solution before an attempt. Verify the result on the cluster, then explain mistakes.

**mock** (2 hours): mixed tasks weighted by the curriculum, no hints. Report score
and time by domain.

**review** (weekly): repeat failed tasks and compare progress with the roadmap.
Say plainly when a window is slipping.

## Recording

- Tick an issue box only after the task was verified.
- Keep notes under `k8s-hands-on/<topic>/`, organised by topic and not by exam: the
  task, the solution that worked and the mistake made. No copied exam or simulator
  questions.
