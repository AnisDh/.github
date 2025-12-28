# CyberRangeCZ repositories: roles & notes

This is a best-effort scan of each repository’s *intent/role* based on:

- GitHub description
- README content (if present)
- A small set of common manifest files (e.g., `pom.xml`, `package.json`, `go.mod`, `main.tf`, `Chart.yaml`, `Dockerfile`)

It does **not** clone every repository or read every source file.

## Core tooling & organization

### `.github`

- **URL**: https://github.com/cyberrangecz/.github
- **Role**: Organization-wide GitHub configuration (community health files, templates, policies).

### `actions-templates`

- **URL**: https://github.com/cyberrangecz/actions-templates
- **GitHub description**: This repository contains reusable GitHub actions templates
- **Role**: Reusable GitHub Actions workflow/action templates for org repositories.
- **Primary languages (GitHub)**: Shell

### `docs`

- **URL**: https://github.com/cyberrangecz/docs
- **Role**: Source for official documentation site/content.
- **Primary languages (GitHub)**: HTML
- **README excerpt**: * `python3.10` (with all dependencies using **python 3.10**) * `pipenv`

### `go-client`

- **URL**: https://github.com/cyberrangecz/go-client
- **Role**: Go client SDK for CyberRangeCZ Platform APIs.
- **Primary languages (GitHub)**: Go
- **README excerpt**: Create a client with username and password: ```go client, err := czcrp.NewClient("https://your.crczp.ex", "CRCZP-Client", "username", "password") if err != nil { log.Fatalf("Failed to create CRCZP client: %v", err) } ```

### `issues`

- **URL**: https://github.com/cyberrangecz/issues
- **GitHub description**: Repository for issues and discussions that can't be assitgned directly to any other repository.
- **Role**: Central tracker for cross-repo issues and discussions.
- **README excerpt**: Welcome to the CyberRangeCZ issues repository.

## DevOps / platform deployment

### `devops-crczp-lite`

- **URL**: https://github.com/cyberrangecz/devops-crczp-lite
- **Role**: Repository supporting the CyberRangeCZ ecosystem.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: The following steps will deploy OpenStack into a single KVM VM and set up CyberRangeCZ Platform inside the OpenStack instance.

### `devops-helm`

- **URL**: https://github.com/cyberrangecz/devops-helm
- **Role**: Helm-based hub to deploy/configure the platform on Kubernetes (services, training definitions, networking, PoC workflows).
- **README excerpt**: Technology | URL to Download | Version ---------- | --------------- | ------- VirtualBox | https://www.virtualbox.org/wiki/Downloads | 5.2.34+ Vagrant | https://www.vagrantup.com/downloads.html | 2.0.2+ Vagrant Disk Plugin | https://github.com/sprotheroe/vagrant-disksize | 0.1.3+

### `devops-mkdocs-swagger-ui-plugin` (archived)

- **URL**: https://github.com/cyberrangecz/devops-mkdocs-swagger-ui-plugin
- **Role**: Repository supporting the CyberRangeCZ ecosystem.
- **Primary languages (GitHub)**: Jinja, Python
- **README excerpt**: and store YAML files in `/docs/reference/` directory.

### `devops-tf-deployment`

- **URL**: https://github.com/cyberrangecz/devops-tf-deployment
- **Role**: Provisioning of cloud infrastructure (OpenStack/AWS) using Terraform/OpenTofu to support platform installs.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: This repository provides tools for deploying CyberRangeCZ Platform to OpenStack or AWS clouds using OpenTofu.

## Terraform modules

### `tf-module-flavors`

- **URL**: https://github.com/cyberrangecz/tf-module-flavors
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 0.13 |

### `tf-module-helm`

- **URL**: https://github.com/cyberrangecz/tf-module-helm
- **Role**: Terraform module(s) for driving Helm-based platform deployments.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="provider_helm"></a> [helm](#provider\_helm) | n/a | | <a name="provider_random"></a> [random](#provider\_random) | n/a |

### `tf-module-images`

- **URL**: https://github.com/cyberrangecz/tf-module-images
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 0.13 |

### `tf-module-kubernetes-cluster`

- **URL**: https://github.com/cyberrangecz/tf-module-kubernetes-cluster
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL, Smarty
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 0.13 |

### `tf-module-monitoring`

- **URL**: https://github.com/cyberrangecz/tf-module-monitoring
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="provider_helm"></a> [helm](#provider\_helm) | n/a | | <a name="provider_http"></a> [http](#provider\_http) | n/a | | <a name="provider_kubernetes"></a> [kubernetes](#provider\_kubernetes) | n/a | | <a name="provider_random"></a> [r…

### `tf-module-openstack-base`

- **URL**: https://github.com/cyberrangecz/tf-module-openstack-base
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 0.13 |

### `tf-module-proxy-jump`

- **URL**: https://github.com/cyberrangecz/tf-module-proxy-jump
- **Role**: Reusable Terraform module used by platform deployment/provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 0.13 |

## Terraform (topologies/providers/examples)

### `terraform-crczp-image-testing-topology`

- **URL**: https://github.com/cyberrangecz/terraform-crczp-image-testing-topology
- **Role**: Terraform topology/example for creating sandboxes or testing images.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: Terraform module which extends [sandbox module](https://github.com/cyberrangecz/terraform-crczp-sandbox) to be used for testing CRCZP images.

### `terraform-crczp-sandbox`

- **URL**: https://github.com/cyberrangecz/terraform-crczp-sandbox
- **Role**: Terraform configuration/module wrapper for sandbox provisioning.
- **Primary languages (GitHub)**: HCL
- **README excerpt**: | Name | Version | |------|---------| | <a name="requirement_crczp"></a> [crczp](#requirement\_crczp) | >= 0.2.0 |

### `terraform-provider-crczp`

- **URL**: https://github.com/cyberrangecz/terraform-provider-crczp
- **Role**: Terraform provider for interacting with CyberRangeCZ Platform APIs/resources.
- **Primary languages (GitHub)**: Go, Makefile
- **README excerpt**: Terraform provider for CRCZP allows [Terraform](https://www.terraform.io/) to manage [CRCZP]() resources.

### `terraform-testing-definition`

- **URL**: https://github.com/cyberrangecz/terraform-testing-definition
- **Role**: Terraform configuration/examples related to the platform.

## Backend services & shared libs

### `backend-adaptive-smart-assistant`

- **URL**: https://github.com/cyberrangecz/backend-adaptive-smart-assistant
- **Role**: Backend microservice/library used by the platform.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell

### `backend-adaptive-training`

- **URL**: https://github.com/cyberrangecz/backend-adaptive-training
- **Role**: Backend microservice/library used by the platform.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: The repository is structured with packages as follows:

### `backend-ansible-runner`

- **URL**: https://github.com/cyberrangecz/backend-ansible-runner
- **Role**: Backend microservice/library used by the platform.
- **Primary languages (GitHub)**: Python, Shell, Dockerfile
- **README excerpt**: `docker build -t crczp-ansible-runner .`

### `backend-answers-storage`

- **URL**: https://github.com/cyberrangecz/backend-answers-storage
- **Role**: Backend service for storing/validating trainee answers/flags.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: | Technology | URL to Download | |------------|----------------------------------| | Docker | https://docs.docker.com/install/ |

### `backend-automated-problem-generation-lib`

- **URL**: https://github.com/cyberrangecz/backend-automated-problem-generation-lib
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Python
- **README excerpt**: A generator library is a Python package that generates random data within set restrictions for you. A generator library is a Python package that generates random data within set restrictions for you. When you need to generate random individual values into a game for various playe…

### `backend-aws-lib`

- **URL**: https://github.com/cyberrangecz/backend-aws-lib
- **GitHub description**: Library for aws connection
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Python, Jinja
- **README excerpt**: Python library that serves as AWS driver for the sandbox-service (the Django microservice). It is meant to be an installable component, not stand-alone library.

### `backend-elasticsearch-documents`

- **URL**: https://github.com/cyberrangecz/backend-elasticsearch-documents
- **Role**: Elasticsearch integration service and/or document definitions.
- **Primary languages (GitHub)**: Java
- **README excerpt**: Add this Maven dependency to your `pom.xml`: ``` <dependency> <groupId>cz.cyberrange.platform</groupId> <artifactId>elasticsearch-documents</artifactId> <version>${elasticsearch-documents-version-of-choice}</version> </dependency> ``` NOTE: Change version to currently released ve…

### `backend-elasticsearch-service`

- **URL**: https://github.com/cyberrangecz/backend-elasticsearch-service
- **Role**: Elasticsearch integration service and/or document definitions.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: 1. Project modules 2. Build and Start the Project Using Docker

### `backend-guacamole`

- **URL**: https://github.com/cyberrangecz/backend-guacamole
- **GitHub description**: An API layer between Guacd and CyberRangeCZ Platform
- **Role**: API layer/integration around Apache Guacamole for remote access.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: The main purpose of this service is to provide authenticated connection to Guacd in sandboxes.

### `backend-guacamole-quickconnect` (archived)

- **URL**: https://github.com/cyberrangecz/backend-guacamole-quickconnect
- **Role**: API layer/integration around Apache Guacamole for remote access.
- **Primary languages (GitHub)**: Java, JavaScript, Dockerfile
- **README excerpt**: > This repository has been archived. Ongoing development for Guacamole is now maintained in the [backend-guacamole](https://github.com/cyberrangecz/backend-guacamole) repository.

### `backend-mitre-technique-service`

- **URL**: https://github.com/cyberrangecz/backend-mitre-technique-service
- **Role**: Backend service exposing MITRE technique mapping/support.
- **Primary languages (GitHub)**: HTML, Jinja, Python
- **README excerpt**: `pipenv run python manage.py runserver 8001`

### `backend-openstack-lib`

- **URL**: https://github.com/cyberrangecz/backend-openstack-lib
- **GitHub description**: Library for openstack connection
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Python, HCL, Jinja
- **README excerpt**: * ostack_client - a client that provides all necessary functions for heat stack manipulation * utils - some common functions * exceptions - used exceptions

### `backend-python-commons`

- **URL**: https://github.com/cyberrangecz/backend-python-commons
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Python

### `backend-sandbox-service`

- **URL**: https://github.com/cyberrangecz/backend-sandbox-service
- **Role**: Backend service for sandbox orchestration/lifecycle management.
- **Primary languages (GitHub)**: Python, Shell, Dockerfile
- **README excerpt**: 1. [Sandbox Service](#sandbox-service) 1. [Authors](#authors) 2. [Installation](#installation) 3. [Project Modules](#project-modules) 3. [Wiki](#wiki)

### `backend-security-commons`

- **URL**: https://github.com/cyberrangecz/backend-security-commons
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Java
- **README excerpt**: This project represents the commons project for other back-end projects. This project adds security configuration and manages the roles of groups in other projects.

### `backend-terraform-client`

- **URL**: https://github.com/cyberrangecz/backend-terraform-client
- **Role**: Shared backend library used across services.
- **Primary languages (GitHub)**: Python, Jinja

### `backend-topology-definition`

- **URL**: https://github.com/cyberrangecz/backend-topology-definition
- **Role**: Backend microservice/library used by the platform.
- **Primary languages (GitHub)**: Python
- **README excerpt**: Package that defines CyberRange Topology

### `backend-training`

- **URL**: https://github.com/cyberrangecz/backend-training
- **Role**: Backend microservice/library used by the platform.
- **Primary languages (GitHub)**: Java, Shell, Dockerfile
- **README excerpt**: 1. Project Modules 2. Build and Start the Project Using Docker

### `backend-training-feedback`

- **URL**: https://github.com/cyberrangecz/backend-training-feedback
- **Role**: Backend service capturing/serving training feedback and telemetry.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: The project represents back-end for automated feedback to participants of cybersecurity training. Application provides data for the visualizations of various graphs in the CyberRangeCZ Platform.

### `backend-user-and-group`

- **URL**: https://github.com/cyberrangecz/backend-user-and-group
- **Role**: Backend service for user/group management and related APIs.
- **Primary languages (GitHub)**: Java, Dockerfile, Shell
- **README excerpt**: The repository is structured with packages as follows:

## Frontend apps & UI libraries

### `frontend-adaptive-instance-simulator` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-adaptive-instance-simulator
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-assessments-results-visualization` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-assessments-results-visualization
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-clustering-visualization` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-clustering-visualization
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-command-visualizations` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-command-visualizations
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-d3-service` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-d3-service
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-hurdling-visualization` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-hurdling-visualization
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-overview-visualization` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-overview-visualization
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-platform`

- **URL**: https://github.com/cyberrangecz/frontend-platform
- **GitHub description**: cyberrangecz platform frontend repository
- **Role**: Primary platform frontend application.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: Nx monorepo containing the CyberRangeCZ Platform frontend.

### `frontend-sandbox-agenda` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-sandbox-agenda
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-sandbox-api` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-sandbox-api
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-sandbox-model` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-sandbox-model
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-statistical-visualizations` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-statistical-visualizations
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-theme`

- **URL**: https://github.com/cyberrangecz/frontend-theme
- **GitHub description**: Repository unifying theme and styles across frontend.
- **Role**: Shared UI theme/styles library for frontend apps.
- **Primary languages (GitHub)**: SCSS, TypeScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-topology-graph` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-topology-graph
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-topology-graph-model` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-topology-graph-model
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-training-agenda` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-training-agenda
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-training-api` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-training-api
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-training-model` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-training-model
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-training-portal` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-training-portal
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, SCSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-user-and-group-agenda` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-user-and-group-agenda
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, HTML, CSS
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-user-and-group-api` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-user-and-group-api
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-user-and-group-model` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-user-and-group-model
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-visualization-dashboard` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-visualization-dashboard
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, CSS, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

### `frontend-walkthrough-visualization` (archived)

- **URL**: https://github.com/cyberrangecz/frontend-walkthrough-visualization
- **Role**: Frontend application/component library for platform UI.
- **Primary languages (GitHub)**: TypeScript, JavaScript, HTML
- **README excerpt**: > The code from this repository has been integrated to the [frontend-platform monorepo](https://github.com/cyberrangecz/frontend-platform), where development and maintenance continue.

## Ansible playbooks & stage definitions

### `ansible-stage-one`

- **URL**: https://github.com/cyberrangecz/ansible-stage-one
- **Role**: Ansible playbooks/stage definitions to prepare environments and run platform-related automation.

### `ansible-stage-one-testing-definition`

- **URL**: https://github.com/cyberrangecz/ansible-stage-one-testing-definition
- **Role**: Ansible playbooks/stage definitions to prepare environments and run platform-related automation.

## Ansible roles

### `ansible-role-blackbox-exporter`

- **URL**: https://github.com/cyberrangecz/ansible-role-blackbox-exporter
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

### `ansible-role-chrony`

- **URL**: https://github.com/cyberrangecz/ansible-role-chrony
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: - `chrony_timezone` - timezone to be set. Default: `Etc/UTC` - `chrony_ntp_server` - NTP server/pool to use for synchronization. Default: `1.debian.pool.ntp.org`

### `ansible-role-common`

- **URL**: https://github.com/cyberrangecz/ansible-role-common
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: This role is not supposed to be called but rather used to import its internal macros.

### `ansible-role-disable-qxl`

- **URL**: https://github.com/cyberrangecz/ansible-role-disable-qxl
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: This role disables kernel module QXL and restarts the target machine. Tested only on Debian-like operating systems.

### `ansible-role-docker`

- **URL**: https://github.com/cyberrangecz/ansible-role-docker
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

### `ansible-role-docker-compose`

- **URL**: https://github.com/cyberrangecz/ansible-role-docker-compose
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: * This role requires root access, so you either need to specify `become` directive as a global or while invoking the role.

### `ansible-role-guacamole`

- **URL**: https://github.com/cyberrangecz/ansible-role-guacamole
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

### `ansible-role-hosts-aliases`

- **URL**: https://github.com/cyberrangecz/ansible-role-hosts-aliases
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: - `hosts_aliases_nodes_ip` - dictionary of nodes with corresponding IP address, which is added to `/etc/hosts`

### `ansible-role-interface`

- **URL**: https://github.com/cyberrangecz/ansible-role-interface
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: This role serves for network interface configuration on debian-based systems.

### `ansible-role-iptables`

- **URL**: https://github.com/cyberrangecz/ansible-role-iptables
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: This role sets iptable rules and makes them persistent.

### `ansible-role-k3s`

- **URL**: https://github.com/cyberrangecz/ansible-role-k3s
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

### `ansible-role-man-logging-forward`

- **URL**: https://github.com/cyberrangecz/ansible-role-man-logging-forward
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: This role configures the device to listen to syslog messages from devices running `sandbox-logging-forward`. It also forwards the logs to `head` using TCP (using the standard defined in `RFC5424`).

### `ansible-role-node-exporter`

- **URL**: https://github.com/cyberrangecz/ansible-role-node-exporter
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja

### `ansible-role-prometheus`

- **URL**: https://github.com/cyberrangecz/ansible-role-prometheus
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

### `ansible-role-sandbox-logging`

- **URL**: https://github.com/cyberrangecz/ansible-role-sandbox-logging
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: This role represents the master Ansible role for the logging configuration of the hosts. It facilitate the usage of the following Ansible roles:

### `ansible-role-sandbox-logging-bash`

- **URL**: https://github.com/cyberrangecz/ansible-role-sandbox-logging-bash
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Shell
- **README excerpt**: Ansible role - Sandbox Logging Commands =========

### `ansible-role-sandbox-logging-forward`

- **URL**: https://github.com/cyberrangecz/ansible-role-sandbox-logging-forward
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: This role provides forwarding of the local logs from the sandbox host to the specified remote host.

### `ansible-role-sandbox-logging-msf`

- **URL**: https://github.com/cyberrangecz/ansible-role-sandbox-logging-msf
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **Primary languages (GitHub)**: Jinja
- **README excerpt**: This role provides local Metasploit command logging.

### `ansible-role-user-access`

- **URL**: https://github.com/cyberrangecz/ansible-role-user-access
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: This role was specially designed for sandbox. It sets user-access public SSH key as authorized key and optionally sets password to a user.

### `ansible-role-user-access-windows`

- **URL**: https://github.com/cyberrangecz/ansible-role-user-access-windows
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.
- **README excerpt**: This role was specially designed for sandbox. It sets user-access public SSH key as authorized key and optionally sets password to a user.

### `ansible-role-windows-exporter`

- **URL**: https://github.com/cyberrangecz/ansible-role-windows-exporter
- **Role**: Reusable Ansible role used for configuring hosts/VMs in platform environments.

## Docker images & build tooling

### `docker-curl`

- **URL**: https://github.com/cyberrangecz/docker-curl
- **Role**: Docker image or containerized utility used by platform/deployment pipelines.
- **Primary languages (GitHub)**: Dockerfile

### `docker-dependencies-mirror`

- **URL**: https://github.com/cyberrangecz/docker-dependencies-mirror
- **Role**: Mirrors/pins third-party Docker dependencies for reproducible builds.
- **README excerpt**: To ensure reliable builds and avoid Docker Hub rate limiting, this project maintains mirrors of upstream images on the GitHub Container Registry (GHCR).

### `docker-image-builder`

- **URL**: https://github.com/cyberrangecz/docker-image-builder
- **Role**: Tooling to build/publish Docker images used by the platform.
- **Primary languages (GitHub)**: HCL, Shell, Dockerfile
- **README excerpt**: This repository contains definition of a Docker image with QEMU, Packer, Ansible and OpenTofu.

### `docker-nova-libvirt`

- **URL**: https://github.com/cyberrangecz/docker-nova-libvirt
- **Role**: Docker image or containerized utility used by platform/deployment pipelines.
- **Primary languages (GitHub)**: Jinja

### `docker-psql-db-init`

- **URL**: https://github.com/cyberrangecz/docker-psql-db-init
- **Role**: Docker image or containerized utility used by platform/deployment pipelines.
- **Primary languages (GitHub)**: Shell, Dockerfile

## VM/base images

### `image-debian-10`

- **URL**: https://github.com/cyberrangecz/image-debian-10
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Debian 10.10 amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-debian-11-man`

- **URL**: https://github.com/cyberrangecz/image-debian-11-man
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Debian 11 amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-kali`

- **URL**: https://github.com/cyberrangecz/image-kali
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Kali Linux amd64 base image for QEMU/OpenStack using GitHub Actions.

### `image-opnsense`

- **URL**: https://github.com/cyberrangecz/image-opnsense
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building OPNsense amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-rocky-8`

- **URL**: https://github.com/cyberrangecz/image-rocky-8
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Rocky Linux 8 amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-ubuntu-22.04`

- **URL**: https://github.com/cyberrangecz/image-ubuntu-22.04
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Ubuntu 22.04 LTS Jammy Jellyfish amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-ubuntu-noble-man`

- **URL**: https://github.com/cyberrangecz/image-ubuntu-noble-man
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: HCL, Shell
- **README excerpt**: This repo contains Packer files for building ubuntu noble man preinstalled image from Ubuntu noble base image for QEMU/OpenStack using GitHub Actions.

### `image-windows-10`

- **URL**: https://github.com/cyberrangecz/image-windows-10
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: PowerShell, HCL, Batchfile
- **README excerpt**: This repo contains Packer files for building Windows 10 amd64 base image for QEMU/OpenStack.

### `image-windows-7`

- **URL**: https://github.com/cyberrangecz/image-windows-7
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: PowerShell, HCL, Batchfile
- **README excerpt**: This repo contains Packer files for building Windows 7 amd64 base image for QEMU/OpenStack using Gitlab CI/CD.

### `image-windows-server-2019`

- **URL**: https://github.com/cyberrangecz/image-windows-server-2019
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: PowerShell, HCL, Batchfile
- **README excerpt**: This repo contains Packer files for building Windows Server 2019 amd64 Standard Desktop base image for QEMU/OpenStack.

### `image-xubuntu-18.04`

- **URL**: https://github.com/cyberrangecz/image-xubuntu-18.04
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: Shell, HCL
- **README excerpt**: This repo contains Packer files for building Xubuntu 18.04 Bionic Beaver desktop amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-xubuntu-22.04`

- **URL**: https://github.com/cyberrangecz/image-xubuntu-22.04
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: HCL, Shell
- **README excerpt**: This repo contains Packer files for building Xubuntu 22.04 Jammy Jellyfish desktop amd64 base image for QEMU/OpenStack and for VirtualBox/Vagrant using Gitlab CI/CD.

### `image-xubuntu-noble`

- **URL**: https://github.com/cyberrangecz/image-xubuntu-noble
- **Role**: Build recipes/assets for a specific VM/base image used in sandboxes.
- **Primary languages (GitHub)**: HCL, Shell
- **README excerpt**: This repo contains Packer files for building Xubuntu from Ubuntu noble base image for QEMU/OpenStack using GitHub Actions.

## Images documentation

### `images-wiki`

- **URL**: https://github.com/cyberrangecz/images-wiki
- **Role**: Documentation/wiki-style content for image building and usage.
- **README excerpt**: Get image for OpenStack * [How to get image for OpenStack](./How-to-get-image-for-OpenStack.md)

## Training/scenario libraries

### `library-demo-training`

- **URL**: https://github.com/cyberrangecz/library-demo-training
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **README excerpt**: Linear game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/).

### `library-demo-training-adaptive`

- **URL**: https://github.com/cyberrangecz/library-demo-training-adaptive
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **README excerpt**: Adaptive game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/).

### `library-junior-hacker`

- **URL**: https://github.com/cyberrangecz/library-junior-hacker
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **README excerpt**: Linear game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/).

### `library-junior-hacker-adaptive`

- **URL**: https://github.com/cyberrangecz/library-junior-hacker-adaptive
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **README excerpt**: Adaptive game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/).

### `library-locust-3302`

- **URL**: https://github.com/cyberrangecz/library-locust-3302
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **Primary languages (GitHub)**: Ruby, PowerShell, Shell
- **README excerpt**: Linear game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/).

### `library-secret-laboratory`

- **URL**: https://github.com/cyberrangecz/library-secret-laboratory
- **Role**: Reusable training/scenario library (topologies, content, and definitions).
- **Primary languages (GitHub)**: Shell
- **README excerpt**: Linear game for [CyberRangeCZ Platform](https://docs.platform.cyberrange.cz/) with [APG](https://docs.platform.cyberrange.cz/user-guide-advanced/trainings/trainings-overview/#automatic-generation-problem-apg-in-linear-training-definition).

## Other

### `ci-images`

- **URL**: https://github.com/cyberrangecz/ci-images
- **Role**: Repository supporting the CyberRangeCZ ecosystem.
- **README excerpt**: This repository contains definitions of Github Actions workflows for CRCZP images.
