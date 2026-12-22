# Kubernetes hands-on

Practice notes for the CKAD and CKA exams, one folder per topic:
`k8s-hands-on/<topic>/README.md`, for example `network-policy` or `rbac`.
A folder is created when the topic is studied.

Topics are not split by exam, because many appear in both. Each note says which
exam it applies to; per-exam progress is tracked in the [roadmap](../ROADMAP.md)
and its issues.

## What a topic note holds

- **Exam:** CKAD, CKA or both, and the curriculum domain.
- **Tasks:** each practice task in one or two lines, in exam style.
- **Solution:** the commands or manifests that worked.
- **Mistakes:** what went wrong and why.
- **Time:** how long the task took, against the exam pace.
- **Cleanup:** how the cluster was returned to a clean state.

## Rules

- Use only disposable local clusters; pass the cluster context on every command.
- No credentials, kubeconfigs or environment details.
- No copied exam or simulator questions; write original tasks.
