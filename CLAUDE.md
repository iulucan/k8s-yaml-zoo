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

## Cluster safety

- Practise only on disposable local `kind` clusters.
- Pass `--context kind-<name>` on every `kubectl` and `helm` command. Never run
  anything against another context.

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
