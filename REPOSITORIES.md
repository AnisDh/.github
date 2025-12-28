# CyberRangeCZ repository roles

This document summarizes the purpose (“role”) of each repository in the **CyberRangeCZ** GitHub organization.
It is generated from repository names + descriptions, so treat it as a high-level map.

## Quick orientation

- **Deploy the platform**: start with `devops-helm`, then (optionally) `devops-tf-deployment` + `tf-module-*` for infrastructure provisioning.
- **Platform services**: mainly `backend-*` + `frontend-*`.
- **Infrastructure/config building blocks**: `tf-module-*`, `ansible-role-*`, `docker-*`, `image-*`.
- **Training content**: `library-*`.

## Core tooling & organization

- [`.github`](https://github.com/cyberrangecz/.github): Organization-wide GitHub configuration (community health files, templates, policies).
- [`actions-templates`](https://github.com/cyberrangecz/actions-templates): Reusable GitHub Actions workflow/action templates for org repositories. — This repository contains reusable GitHub actions templates
- [`docs`](https://github.com/cyberrangecz/docs): Source for official documentation site/content.
- [`go-client`](https://github.com/cyberrangecz/go-client): Go client SDK for CyberRangeCZ Platform APIs.
- [`issues`](https://github.com/cyberrangecz/issues): Central tracker for cross-repo issues and discussions. — Repository for issues and discussions that can't be assitgned directly to any other repository.

## DevOps / platform deployment

- [`devops-crczp-lite`](https://github.com/cyberrangecz/devops-crczp-lite): Repository supporting the CyberRangeCZ ecosystem.
- [`devops-helm`](https://github.com/cyberrangecz/devops-helm): Helm-based hub to deploy/configure the platform on Kubernetes (services, training definitions, networking, PoC workflows).
- [`devops-mkdocs-swagger-ui-plugin`](https://github.com/cyberrangecz/devops-mkdocs-swagger-ui-plugin) (archived): Repository supporting the CyberRangeCZ ecosystem.
- [`devops-tf-deployment`](https://github.com/cyberrangecz/devops-tf-deployment): Provisioning of cloud infrastructure (OpenStack/AWS) using Terraform/OpenTofu to support platform installs.

## Terraform modules

- [`tf-module-flavors`](https://github.com/cyberrangecz/tf-module-flavors): Reusable Terraform module used by platform deployment/provisioning.
- [`tf-module-helm`](https://github.com/cyberrangecz/tf-module-helm): Terraform module(s) for driving Helm-based platform deployments.
- [`tf-module-images`](https://github.com/cyberrangecz/tf-module-images): Reusable Terraform module used by platform deployment/provisioning.
- [`tf-module-kubernetes-cluster`](https://github.com/cyberrangecz/tf-module-kubernetes-cluster): Terraform module to provision Kubernetes clusters used by the platform.
- [`tf-module-monitoring`](https://github.com/cyberrangecz/tf-module-monitoring): Terraform module(s) for monitoring stack used alongside platform deployments.
- [`tf-module-openstack-base`](https://github.com/cyberrangecz/tf-module-openstack-base): Reusable Terraform module used by platform deployment/provisioning.
- [`tf-module-proxy-jump`](https://github.com/cyberrangecz/tf-module-proxy-jump): Reusable Terraform module used by platform deployment/provisioning.

## Terraform (topologies/providers/examples)

- [`terraform-crczp-image-testing-topology`](https://github.com/cyberrangecz/terraform-crczp-image-testing-topology): Terraform topology/example for creating sandboxes or testing images.
- [`terraform-crczp-sandbox`](https://github.com/cyberrangecz/terraform-crczp-sandbox): Terraform configuration/module wrapper for sandbox provisioning.
- [`terraform-provider-crczp`](https://github.com/cyberrangecz/terraform-provider-crczp): Terraform provider for interacting with CyberRangeCZ Platform APIs/resources.
- [`terraform-testing-definition`](https://github.com/cyberrangecz/terraform-testing-definition): Terraform configuration/examples related to the platform.

## Backend services & shared libs

- [`backend-adaptive-smart-assistant`](https://github.com/cyberrangecz/backend-adaptive-smart-assistant): Backend microservice/library used by the platform.
- [`backend-adaptive-training`](https://github.com/cyberrangecz/backend-adaptive-training): Backend microservice/library used by the platform.
- [`backend-ansible-runner`](https://github.com/cyberrangecz/backend-ansible-runner): Backend microservice/library used by the platform.
- [`backend-answers-storage`](https://github.com/cyberrangecz/backend-answers-storage): Backend service for storing/validating trainee answers/flags.
- [`backend-automated-problem-generation-lib`](https://github.com/cyberrangecz/backend-automated-problem-generation-lib): Shared backend library/client used by platform services.
- [`backend-aws-lib`](https://github.com/cyberrangecz/backend-aws-lib): Shared backend library/client used by platform services. — Library for aws connection
- [`backend-elasticsearch-documents`](https://github.com/cyberrangecz/backend-elasticsearch-documents): Elasticsearch integration services and/or document definitions.
- [`backend-elasticsearch-service`](https://github.com/cyberrangecz/backend-elasticsearch-service): Elasticsearch integration services and/or document definitions.
- [`backend-guacamole`](https://github.com/cyberrangecz/backend-guacamole): API layer/integration around Apache Guacamole for remote access. — An API layer between Guacd and CyberRangeCZ Platform
- [`backend-guacamole-quickconnect`](https://github.com/cyberrangecz/backend-guacamole-quickconnect) (archived): API layer/integration around Apache Guacamole for remote access.
- [`backend-mitre-technique-service`](https://github.com/cyberrangecz/backend-mitre-technique-service): Backend service exposing MITRE technique mapping/support.
- [`backend-openstack-lib`](https://github.com/cyberrangecz/backend-openstack-lib): Shared backend library/client used by platform services. — Library for openstack connection
- [`backend-python-commons`](https://github.com/cyberrangecz/backend-python-commons): Shared backend library used across services.
- [`backend-sandbox-service`](https://github.com/cyberrangecz/backend-sandbox-service): Backend service for sandbox orchestration/lifecycle management.
- [`backend-security-commons`](https://github.com/cyberrangecz/backend-security-commons): Shared backend library used across services.
- [`backend-terraform-client`](https://github.com/cyberrangecz/backend-terraform-client): Shared backend library/client used by platform services.
- [`backend-topology-definition`](https://github.com/cyberrangecz/backend-topology-definition): Backend microservice/library used by the platform.
- [`backend-training`](https://github.com/cyberrangecz/backend-training): Backend microservice/library used by the platform.
- [`backend-training-feedback`](https://github.com/cyberrangecz/backend-training-feedback): Backend service capturing/serving training feedback and telemetry.
- [`backend-user-and-group`](https://github.com/cyberrangecz/backend-user-and-group): Backend service for user/group management and related APIs.

## Frontend apps & UI libraries

- [`frontend-adaptive-instance-simulator`](https://github.com/cyberrangecz/frontend-adaptive-instance-simulator) (archived): Frontend application/component library for platform UI.
- [`frontend-assessments-results-visualization`](https://github.com/cyberrangecz/frontend-assessments-results-visualization) (archived): Frontend application/component library for platform UI.
- [`frontend-clustering-visualization`](https://github.com/cyberrangecz/frontend-clustering-visualization) (archived): Frontend application/component library for platform UI.
- [`frontend-command-visualizations`](https://github.com/cyberrangecz/frontend-command-visualizations) (archived): Frontend application/component library for platform UI.
- [`frontend-d3-service`](https://github.com/cyberrangecz/frontend-d3-service) (archived): Frontend application/component library for platform UI.
- [`frontend-hurdling-visualization`](https://github.com/cyberrangecz/frontend-hurdling-visualization) (archived): Frontend application/component library for platform UI.
- [`frontend-overview-visualization`](https://github.com/cyberrangecz/frontend-overview-visualization) (archived): Frontend application/component library for platform UI.
- [`frontend-platform`](https://github.com/cyberrangecz/frontend-platform): Primary platform frontend application. — cyberrangecz platform frontend repository
- [`frontend-sandbox-agenda`](https://github.com/cyberrangecz/frontend-sandbox-agenda) (archived): Frontend application/component library for platform UI.
- [`frontend-sandbox-api`](https://github.com/cyberrangecz/frontend-sandbox-api) (archived): Frontend application/component library for platform UI.
- [`frontend-sandbox-model`](https://github.com/cyberrangecz/frontend-sandbox-model) (archived): Frontend application/component library for platform UI.
- [`frontend-statistical-visualizations`](https://github.com/cyberrangecz/frontend-statistical-visualizations) (archived): Frontend application/component library for platform UI.
- [`frontend-theme`](https://github.com/cyberrangecz/frontend-theme): Shared UI theme/styles library for frontend apps. — Repository unifying theme and styles across frontend.
- [`frontend-topology-graph`](https://github.com/cyberrangecz/frontend-topology-graph) (archived): Frontend application/component library for platform UI.
- [`frontend-topology-graph-model`](https://github.com/cyberrangecz/frontend-topology-graph-model) (archived): Frontend application/component library for platform UI.
- [`frontend-training-agenda`](https://github.com/cyberrangecz/frontend-training-agenda) (archived): Frontend application/component library for platform UI.
- [`frontend-training-api`](https://github.com/cyberrangecz/frontend-training-api) (archived): Frontend application/component library for platform UI.
- [`frontend-training-model`](https://github.com/cyberrangecz/frontend-training-model) (archived): Frontend application/component library for platform UI.
- [`frontend-training-portal`](https://github.com/cyberrangecz/frontend-training-portal) (archived): Frontend application/component library for platform UI.
- [`frontend-user-and-group-agenda`](https://github.com/cyberrangecz/frontend-user-and-group-agenda) (archived): Frontend application/component library for platform UI.
- [`frontend-user-and-group-api`](https://github.com/cyberrangecz/frontend-user-and-group-api) (archived): Frontend application/component library for platform UI.
- [`frontend-user-and-group-model`](https://github.com/cyberrangecz/frontend-user-and-group-model) (archived): Frontend application/component library for platform UI.
- [`frontend-visualization-dashboard`](https://github.com/cyberrangecz/frontend-visualization-dashboard) (archived): Frontend application/component library for platform UI.
- [`frontend-walkthrough-visualization`](https://github.com/cyberrangecz/frontend-walkthrough-visualization) (archived): Frontend application/component library for platform UI.

## Ansible playbooks & stage definitions

- [`ansible-stage-one`](https://github.com/cyberrangecz/ansible-stage-one): Ansible playbooks/stage definitions to prepare environments and run platform-related automation.
- [`ansible-stage-one-testing-definition`](https://github.com/cyberrangecz/ansible-stage-one-testing-definition): Ansible playbooks/stage definitions to prepare environments and run platform-related automation.

## Ansible roles

- [`ansible-role-blackbox-exporter`](https://github.com/cyberrangecz/ansible-role-blackbox-exporter): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-chrony`](https://github.com/cyberrangecz/ansible-role-chrony): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-common`](https://github.com/cyberrangecz/ansible-role-common): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-disable-qxl`](https://github.com/cyberrangecz/ansible-role-disable-qxl): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-docker`](https://github.com/cyberrangecz/ansible-role-docker): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-docker-compose`](https://github.com/cyberrangecz/ansible-role-docker-compose): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-guacamole`](https://github.com/cyberrangecz/ansible-role-guacamole): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-hosts-aliases`](https://github.com/cyberrangecz/ansible-role-hosts-aliases): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-interface`](https://github.com/cyberrangecz/ansible-role-interface): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-iptables`](https://github.com/cyberrangecz/ansible-role-iptables): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-k3s`](https://github.com/cyberrangecz/ansible-role-k3s): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-man-logging-forward`](https://github.com/cyberrangecz/ansible-role-man-logging-forward): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-node-exporter`](https://github.com/cyberrangecz/ansible-role-node-exporter): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-prometheus`](https://github.com/cyberrangecz/ansible-role-prometheus): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-sandbox-logging`](https://github.com/cyberrangecz/ansible-role-sandbox-logging): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-sandbox-logging-bash`](https://github.com/cyberrangecz/ansible-role-sandbox-logging-bash): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-sandbox-logging-forward`](https://github.com/cyberrangecz/ansible-role-sandbox-logging-forward): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-sandbox-logging-msf`](https://github.com/cyberrangecz/ansible-role-sandbox-logging-msf): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-user-access`](https://github.com/cyberrangecz/ansible-role-user-access): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-user-access-windows`](https://github.com/cyberrangecz/ansible-role-user-access-windows): Reusable Ansible role used for configuring hosts/VMs in platform environments.
- [`ansible-role-windows-exporter`](https://github.com/cyberrangecz/ansible-role-windows-exporter): Reusable Ansible role used for configuring hosts/VMs in platform environments.

## Docker images & build tooling

- [`docker-curl`](https://github.com/cyberrangecz/docker-curl): Docker image or containerized utility used by platform/deployment pipelines.
- [`docker-dependencies-mirror`](https://github.com/cyberrangecz/docker-dependencies-mirror): Mirrors/pins third-party Docker dependencies for reproducible builds.
- [`docker-image-builder`](https://github.com/cyberrangecz/docker-image-builder): Tooling to build/publish Docker images used by the platform.
- [`docker-nova-libvirt`](https://github.com/cyberrangecz/docker-nova-libvirt): Docker image or containerized utility used by platform/deployment pipelines.
- [`docker-psql-db-init`](https://github.com/cyberrangecz/docker-psql-db-init): Docker image or containerized utility used by platform/deployment pipelines.

## VM/base images (Packer or build recipes)

- [`image-debian-10`](https://github.com/cyberrangecz/image-debian-10): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-debian-11-man`](https://github.com/cyberrangecz/image-debian-11-man): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-kali`](https://github.com/cyberrangecz/image-kali): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-opnsense`](https://github.com/cyberrangecz/image-opnsense): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-rocky-8`](https://github.com/cyberrangecz/image-rocky-8): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-ubuntu-22.04`](https://github.com/cyberrangecz/image-ubuntu-22.04): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-ubuntu-noble-man`](https://github.com/cyberrangecz/image-ubuntu-noble-man): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-windows-10`](https://github.com/cyberrangecz/image-windows-10): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-windows-7`](https://github.com/cyberrangecz/image-windows-7): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-windows-server-2019`](https://github.com/cyberrangecz/image-windows-server-2019): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-xubuntu-18.04`](https://github.com/cyberrangecz/image-xubuntu-18.04): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-xubuntu-22.04`](https://github.com/cyberrangecz/image-xubuntu-22.04): Build recipes/assets for a specific VM/base image used in sandboxes.
- [`image-xubuntu-noble`](https://github.com/cyberrangecz/image-xubuntu-noble): Build recipes/assets for a specific VM/base image used in sandboxes.

## Images documentation

- [`images-wiki`](https://github.com/cyberrangecz/images-wiki): Documentation/wiki-style content for image building and usage.

## Training/scenario libraries

- [`library-demo-training`](https://github.com/cyberrangecz/library-demo-training): A reusable training/scenario library (topologies, content, and definitions).
- [`library-demo-training-adaptive`](https://github.com/cyberrangecz/library-demo-training-adaptive): A reusable training/scenario library (topologies, content, and definitions).
- [`library-junior-hacker`](https://github.com/cyberrangecz/library-junior-hacker): A reusable training/scenario library (topologies, content, and definitions).
- [`library-junior-hacker-adaptive`](https://github.com/cyberrangecz/library-junior-hacker-adaptive): A reusable training/scenario library (topologies, content, and definitions).
- [`library-locust-3302`](https://github.com/cyberrangecz/library-locust-3302): A reusable training/scenario library (topologies, content, and definitions).
- [`library-secret-laboratory`](https://github.com/cyberrangecz/library-secret-laboratory): A reusable training/scenario library (topologies, content, and definitions).

## Other

- [`ci-images`](https://github.com/cyberrangecz/ci-images): Repository supporting the CyberRangeCZ ecosystem.

