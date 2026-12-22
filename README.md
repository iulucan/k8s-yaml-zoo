# k8s-yaml-zoo

<p align="center">
  <img src="assets/k8s-zoo-bw-containers.gif" alt="Animated monochrome Kubernetes zoo with Deployment, Pod, Secret and CronJob containers" width="900" />
</p>

A personal Kubernetes practice space for certification preparation, YAML exercises
and troubleshooting. Start small, explain each manifest and verify cleanup.

[DevOps Zoo](https://github.com/iulucan/devops-zoo) covers the broader DevOps learning path.

## Kubernetes certifications

### CKA — Certified Kubernetes Administrator

Cluster administration, workloads, networking, storage and troubleshooting.

[Official CKA information](https://www.cncf.io/training/certification/cka/)

### CKAD — Certified Kubernetes Application Developer

Application configuration, deployment, observability and Kubernetes workload design.

[Official CKAD information](https://www.cncf.io/training/certification/ckad/)

### CKS — Certified Kubernetes Security Specialist

Cluster and workload security, hardening and runtime security practice.

[Official CKS information](https://www.cncf.io/training/certification/cks/)

## Practice approach

Read the current official objectives, reproduce a bounded scenario, introduce a
controlled fault, diagnose it and verify recovery. Keep personal notes and real
practice outcomes separate from CI results. Use only disposable clusters and
public-safe examples; never commit credentials, kubeconfigs or environment details.

The schedule and daily routine are in the [study roadmap](ROADMAP.md).
Practice notes live in [k8s-hands-on](k8s-hands-on/README.md), one folder per topic. There are no exam dumps or claimed certifications here.
