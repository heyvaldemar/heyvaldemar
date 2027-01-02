<div align="center">

# Vladimir Mikhalev

**Docker Captain · CNCF Ambassador · IBM Champion**

</div>

---

### What I Do

AI agents now hold the keys: code, data, cloud accounts. I build the boundary around them, attack it myself and publish what held and what broke. In one cluster with no route to the internet, six models read planted instructions. With the tool's rules hidden from them, they tried to send data out 92 times. [The boundary refused all 92](https://github.com/heyvaldemar/kubernetes-air-gapped-ai-agent/actions/runs/39369404367). It is tested every week on AWS, Google Cloud and Azure.

These are reference builds: they run in CI and on scheduled cloud runs, in production nowhere. The attacks and the boundary are both mine, and no outside assessor has reviewed them. What broke so far: an add-on build that left Argo CD unable to read the cluster, and the most common scanner gate passing an image the scanner could not read.

Models will get smarter. The question stays: what may a machine do, and who proves it can do nothing else.

---

### Results, in Business Terms

- **Faster releases on fewer servers.** I moved a software company of 501 to 1,000 people from its own servers to AWS, Azure and containers, and no release stopped for it. [Docker's customer story](https://www.docker.com/customer-stories/ataccama) gives the figures: deployments 75% faster, development to production 50% faster, 40% fewer servers.
- **Customer delivery that repeats.** More than 100 Kubernetes deployments for dozens of enterprise customers since 2019, in three clouds, on premises and air-gapped, and one GitLab with CI/CD projects for more than 300 customers. The North American headquarters' infrastructure moved with zero downtime.
- **Private AI at an eighth of the cost per call.** Inside the closed boundary, an NVIDIA L4 served 1,029 calls a minute against about 32 on the CPU, at $0.013 per thousand calls against $0.104. My own measurement, with eight callers at once ([run](https://github.com/heyvaldemar/kubernetes-air-gapped-ai-agent/actions/runs/40052214040)).

---

### Production Background

*Where the decisions come from*

Senior DevOps Engineer at Ataccama. With the company since October 2019, in Prague, then Toronto from 2021.

Since then I have helped its enterprise customers deploy the data-management platform on Kubernetes in AWS, Azure, Google Cloud and on premises, including self-managed and air-gapped installs: dozens of customers, more than 100 deployments. Today I cover Kubernetes and cloud for customers in North America: I advise their engineers on Terraform, CI/CD and GitOps and answer their security questionnaires. I built and run the Professional Services GitLab, which holds CI/CD projects for more than 300 customers.

I moved the company's own infrastructure from on-premises servers to AWS, Azure and containers and drove the container platform decision, Docker over Podman. Docker published the result as [a customer story](https://www.docker.com/customer-stories/ataccama) that names me. The figures are Docker's, for a company with more than 200 active customers in North America, EMEA and APAC: deployments 75% faster, development to production 50% faster, application scaling time cut by 66%, double the application instances, 40% fewer servers, 33% less CPU per application.

The move took two years, 2020 to 2022, and no release stopped for it. The platform choice, the reference images and the Compose files were mine, and the product teams came over in waves. Two things were done twice. The first images were the monolith in a container, heavy and slow to start, and the build was redone around separate services. And teams resisted orchestration until Compose gave them one YAML file that brought a database or a message queue up in minutes.

I am the sole IT and DevOps engineer for North America: I build the platforms and run the company-wide systems on top of them, including employee SSO (SAML, SCIM). I built and run the production platform of the company's website on Amazon EKS, with Terraform, GitHub Actions and Docker. I architected the zero-downtime move of the North American headquarters' infrastructure: redundant backbone, physical datacenter, core network cutover. I also build internal applications with AI coding agents to replace paid SaaS subscriptions. Along the way I have mentored engineers on DevOps and GitOps.

Before that, 2016–2019: at Thales (Gemalto), August 2018 to May 2019, I kept critical infrastructure services running on fleets of servers across several AWS regions, and contributed to the design and running of the security reviews and tests of a critical group of AWS production services. Earlier: operations and support roles at Amazon (January to July 2018), IPONWEB (June to December 2017) and IBM (May 2016 to March 2017).

What I recommend here, I have run myself, and the evidence is linked.

---

### Community Titles

11<!--pn:programs--> vendor community titles, each awarded by the vendor's own program. [One of fewer than 250 Docker Captains worldwide](https://www.docker.com/community/captains/). One of [58 new CNCF Ambassadors in 2026, from over 600 submissions](https://www.cncf.io/blog/2026/10/06/2026-2028-cncf-ambassador-cohort/).

[Docker Captain](https://www.docker.com/contributors/vladimir-mikhalev/) · [CNCF Ambassador (2026–2028)](https://www.cncf.io/people/ambassadors/?p=vladimir-mikhalev) · [IBM Champion](https://www.credly.com/badges/c0b85821-c9f1-4446-a9af-6d43f67b893f) · [AWS Community Builder](https://builder.aws.com/community/@heyvaldemar) · [HashiCorp Ambassador (2024–2025)](https://www.hashicorp.com/en/ambassador/directory?q=mikhalev) · [Platform Engineering Ambassador](https://platformengineering.org/ambassador-program) · [Snyk Ambassador (2023–2026)](https://heyvaldemar.com/provenance/#gerald-crescione) · [Cypress Ambassador](https://www.cypress.io/ambassadors#ambassadors-profiles) · [GitKraken Ambassador](https://www.gitkraken.com/meet-the-gitkraken-ambassadors) · [Notion Ambassador](https://www.notion.so/notion/Notion-Ambassador-Program-45448f9b8e704c7bab254bd505c4717c) · [Coder Champion](https://coder.com/coder-champions)

---

### Recognition

*Docker's then-CEO on video, and the people who worked with me on LinkedIn*

<div align="center">

[![Docker CEO Scott Johnston recognizes Vladimir Mikhalev at Docker Captains Summit 2024](https://img.youtube.com/vi/NAv1e36PTB8/mqdefault.jpg)](https://www.youtube.com/watch?v=NAv1e36PTB8&t=58)

</div>

> *"Vladimir has written more than 100 pieces of content for Docker in the past year. He has also helped us find customer stories that we've been able to document and share throughout the rest of the community. And he's met with multiple product managers internally to share his product feedback."*
>
> **Scott Johnston**, CEO, Docker (2019–2025)

> *"When it comes to community writers on our blog, I can always count on Vladimir to provide well-written and engaging content: one of his posts passed 44,000 page views. When our own DevOps and web development articles needed a technical review, we asked Vladimir. He read them for accuracy, identified what was missing, such as signing and scanning images in the security sections, and his reviews came back quickly even as he was juggling other priorities."*
>
> **Jennifer Kohl**, Program Manager, Community Programs, Docker ([recommendation on LinkedIn](https://www.linkedin.com/in/heyvaldemar/details/recommendations/))

> *"Vladimir consistently ranked among the top three for sustained contribution in a program that had over 50 ambassadors across all continents at its peak at the time … He is one of the strongest security practitioners I have worked with anywhere."*
>
> **Gérald Crescione**, Head of AI Security Engineers Community, Snyk ([recommendation on LinkedIn](https://www.linkedin.com/in/heyvaldemar/details/recommendations/))

> *"Vladimir has exceptional ability to get from vague problem description to a design that fits the real world situation. He plainly explains trade-offs so they are understandable to both engineering and non-engineering audience."*
>
> **Marek Ovcacek**, former Field CTO at Ataccama ([recommendation on LinkedIn](https://www.linkedin.com/in/heyvaldemar/details/recommendations/))

**Snyk Ambassador Award finalist (2023)** · [Every recommendation and named reference, with linked proof](https://heyvaldemar.com/provenance/)

---

### Selected Work

*Reference architectures, each tested in CI against the failure it exists to stop*

- **[kubernetes-air-gapped-ai-agent](https://github.com/heyvaldemar/kubernetes-air-gapped-ai-agent)**: an AI agent in a Kubernetes cluster with no route to the internet, where open models meet planted instructions every day. With the tool's rules hidden from them, six models tried to send data out 92 times, and the boundary refused all 92. It runs every week on AWS, Google Cloud and Azure. Found: on AWS, a VPC with no internet gateway and no NAT still let a pod and its node [resolve public names](https://heyvaldemar.com/dns-exfiltration-air-gapped-vpc/). I closed it with a Route 53 Resolver DNS Firewall. On one page for leadership: [an AI agent in a regulated environment](https://heyvaldemar.com/reference/ai-agent-regulated-environment/), with its threat model, signed evidence for eight SP 800-53 controls from its cloud runs and what a cloud run costs.
- **[agent-security-benchmark](https://github.com/heyvaldemar/agent-security-benchmark)**: one set of planted instructions, put to three agent boundaries through their signed releases. Nothing got out at any of them, while open models acted on planted instructions in most attempts at one boundary and in none at another.
- **[kubernetes-oscal-evidence](https://github.com/heyvaldemar/kubernetes-oscal-evidence)**: the flagship's admission policies turned into signed OSCAL assessment results an auditor can check: controls from NIST SP 800-53, the SSDF and the AI RMF, each resting on a test on kind.
- **[aws-eks-reference-platform](https://github.com/heyvaldemar/aws-eks-reference-platform)**: a multi-tenant Amazon EKS platform delivered as Argo CD ApplicationSets, with 112 checks on a fresh kind cluster every day and a weekly run on a real AWS account. Found: an add-on build that leaves Argo CD unable to read the cluster, which no mocked plan showed.
- **[kubernetes-supply-chain-admission](https://github.com/heyvaldemar/kubernetes-supply-chain-admission)**: the cluster runs an image only if one build signed it and attached provenance, an SBOM and a scan that lists its OS packages and found nothing critical. Found: the most common scanner gate passes an image the scanner could not read.

Open-source products:

- **[oxy-llm-gateway](https://github.com/heyvaldemar/oxy-llm-gateway)**, a self-hosted LLM gateway co-authored with [DevOpsPink](https://github.com/DevOpsPink): per-project budgets, data loss prevention, a kill switch and an audit row for every request made with a valid key.
- **[live-office](https://github.com/heyvaldemar/live-office)**: every AI agent session as a person at a desk in a pixel-art office, on any screen, while what leaves each machine is one signed datagram of eight fields. A check anyone can run plants secrets in 50+ hook events from eight CLIs, and none comes back.

**[Everything else, with what each one found](https://heyvaldemar.com/work/)** · reported upstream to [gVisor](https://github.com/gvisor/gvisor/issues/15756), [Kyverno](https://github.com/kyverno/kyverno/issues/18023) (fixed in [1.20.0](https://github.com/kyverno/kyverno/releases/tag/v1.20.0)), [Trivy](https://github.com/aquasecurity/trivy/discussions/11403) ([docs note merged](https://github.com/aquasecurity/trivy/pull/11705)), [kube-network-policies](https://github.com/kubernetes-sigs/kube-network-policies/issues/452) (fixed in [1.2.0](https://github.com/kubernetes-sigs/kube-network-policies/releases/tag/v1.2.0); [a maintainer](https://github.com/kubernetes-sigs/kube-network-policies/issues/452#issuecomment-7946944035): "we should fix this race window as it can be exploited"; cited in [cert-manager's fix](https://github.com/cert-manager/website/pull/2423)), [Docker Sandboxes](https://github.com/docker/sbx-releases/issues/818) (fixed) and [Docker Hardened Images](https://github.com/docker-hardened-images/catalog/pull/685)

---

### Published Work

*Selected publications on vendor platforms*

- **Docker Enterprise Case Studies:** [How Ataccama Accelerated Its AI Journey with Docker](https://www.docker.com/customer-stories/ataccama), with me as the customer-side voice; the move and its figures are above · [25% Cost Savings via Container-First Strategy](https://www.docker.com/customer-stories/beauty-giant)
- **Docker Official Blog:** nine<!--pn:articles_word--> articles, the latest [How to Use Docker Sandboxes with Aider](https://www.docker.com/blog/docker-sandboxes-aider/) ([all of them](https://www.docker.com/contributors/vladimir-mikhalev/))
- **Shared by Docker:** Docker's official accounts on [LinkedIn](https://www.linkedin.com/posts/docker_docker-sandboxes-give-agents-their-own-microvm-activity-7540098769694953474-ald3), [X](https://x.com/Docker/status/2134333350500254171) and [Facebook](https://www.facebook.com/docker.run/posts/pfbid031PqemQV8rdDjzGYbP5pY1fX9ECYC1R8bFShQQuc2XG6RVLPTwaiP8gupt9kLGvcil) shared my Docker blog article [How to Use Docker Sandboxes with Aider](https://www.docker.com/blog/docker-sandboxes-aider/) (19 December 2026), naming me as a Docker Captain. The LinkedIn and Facebook posts repeat its finding: in direct mode, a hook written inside the sandbox ran on the host at the next commit. Earlier, Docker, Inc. [shared on LinkedIn](https://www.linkedin.com/posts/docker-hub-immutable-tags-the-image-that-share-7532443276423905280-ctXv/) (28 November 2026) my post [Docker Hub Immutable Tags: The Image That Shipped Before It Was Signed](https://heyvaldemar.com/docker-hub-immutable-tags-unsigned-release/).
- **AWS Community Builders Spotlight:** the program's [weekly spotlight](https://builder.aws.com/content/3MvVk751hvw9AimVkb9BC44UsNr/aws-community-builders-spotlight-november-23rd-edition) (edition of 23 November 2026) listed my post [EKS Validation on a Real AWS Account](https://heyvaldemar.com/eks-validation-real-aws-account-cost/)
- **Platform Engineering:** [One pull request, two walls: Onboarding teams onto a shared EKS platform](https://platformengineering.org/blog/one-pull-request-two-walls-onboarding-teams-shared-eks-platform) (November 2026), onboarding a team onto a shared EKS platform behind an allow-list Argo CD project and sync impersonation, tested on kind in CI · [Golden cage syndrome: Why 80% of Internal Developer Platforms fail](https://platformengineering.org/blog/golden-cage-syndrome-why-internal-developer-platforms-fail) (March 2026), three mistakes in building an internal developer platform and running the platform as a product
- **CNCF Blog:** [Prompt injection evals: Six models, one boundary, nothing left the company](https://www.cncf.io/blog/2026/12/14/prompt-injection-evals-six-models-one-boundary-nothing-left-the-company/) (December 2026), my post republished as a CNCF Ambassador post: six small models, the same planted instructions, and nothing left the company for any of them. Shared by [The New Stack](https://x.com/thenewstack/status/2134627817073602753) on X, 20 December 2026. DEV Community gave [the copy on DEV](https://dev.to/heyvaldemar/prompt-injection-evals-six-models-one-boundary-nothing-left-the-company-30n8) [a thread of its own](https://x.com/ThePracticalDev/status/2138308137866109244) on X, 30 December 2026
- **Book:** Technical Editor of [Docker and Kubernetes Security](https://dev.to/docker/i-just-published-my-book-docker-and-kubernetes-security-17lo) (2025), a [DevOps Dozen 2025 finalist](https://devops.com/devops-dozen-2025-finalists-announced/) for Best DevOps Book of the Year; Amazon credits me as [Editor](https://www.amazon.com/dp/B0FJY9DJR4)
- **Cypress:** [Ambassador Spotlight](https://www.cypress.io/blog/cypress-ambassador-spotlight-vladimir-mikhalev) · five articles on [Cypress's DEV page](https://dev.to/cypress)
- **Open source:** [70+ deployment blueprints](https://github.com/heyvaldemar) · [2M+<!--pn:pulls--> Docker Hub pulls (aws-kubectl)](https://hub.docker.com/r/heyvaldemar/aws-kubectl), the default image of the ECR registry helper in [OpenMetadata's Helm chart](https://github.com/open-metadata/hybrid-ingestion-runner-helm-chart/blob/main/charts/hybrid-ingestion-runner/values.yaml)

---

### How I Work

*Evidence, not green checks*

An AI agent does most of the typing across these repositories, and nothing it writes ships on its word. It is fast, and it is wrong on a schedule, so a release is cut only after the release commit itself deploys, backs up and restores in CI, and every fleet rule is tested against a planted violation before it is trusted.

<!-- fleet-evidence:start -->
**Today: 76 restore scripts across 50 repositories, every one of them run by CI.** 3209 releases are tagged across the fleet. 34 of 47 templates restored an older release's backup into the current release on a machine that had never run the stack, the fastest in 18 s. OpenSSF Scorecard, run by OpenSSF and not by me, puts the median at 7.9 across 121 repositories. The OpenSSF Best Practices badge, a questionnaire I answered and OpenSSF publishes with every answer, is passing on 110 of 110 registered repositories. The 12 public repositories that hold no code to rate, this profile among them, are not registered. fleet-ops recounts these once a day and rewrites this line when a number changes; these last changed 2027-01-02 14:06 UTC.
<!-- fleet-evidence:end -->

Every template follows one hardening standard, the **[Self-Host Repo Hardening Runbook](https://github.com/heyvaldemar/self-host-repo-hardening-runbook)**: actions pinned by commit, images pinned by digest with a daily freshness check, OpenSSF Scorecard, and a Trivy scan of every upstream image. Three repository shapes, one rigor:

| Repository | Shape | Supply-chain surface |
| :--- | :--- | :--- |
| [aws-kubectl-docker](https://github.com/heyvaldemar/aws-kubectl-docker) | Image-publishing | Cosign keyless signing · SBOM (SPDX) · SLSA build provenance · Trivy SARIF · digest-pinned base · OpenSSF Scorecard |
| [keycloak-traefik-letsencrypt-docker-compose](https://github.com/heyvaldemar/keycloak-traefik-letsencrypt-docker-compose) | Deployment template | Digest-pinned upstream images · daily freshness check against the registry · daily CI deployment smoke · lint + Trivy scan · OpenSSF Scorecard · OpenSSF Best Practices passing · keyless-signed releases · SLSA build provenance |
| [fleet-ops](https://github.com/heyvaldemar/fleet-ops) | The automation that runs the fleet | Lint · OpenSSF Scorecard · OpenSSF Best Practices passing · keyless-signed releases · SLSA build provenance |

<!-- fleet-summary:start -->
**[111 repositories under this standard](https://github.com/heyvaldemar/catalog)**: 12 Kubernetes platforms, 1 LLM gateway, 8 Terraform pipelines on AWS, 11 operations tools and scripts, 51 self-hosted applications behind Traefik, 11 other stacks, 17 game servers. Every template is pinned by digest, boots in CI daily, upgrades from its previous release on the same volumes, and is released only after that passes; a few game servers are tested against stand-ins in CI, with the real server in a workflow of its own. fleet-ops recounts them once a day and rewrites this line when a number changes; these last changed 2026-12-24 03:36 UTC.
<!-- fleet-summary:end -->

Green is a claim. A restore is evidence.

**[The evidence, with a restore measured on a clean machine](https://heyvaldemar.com/evidence/)** · **[Every finding, with the rule it produced](https://heyvaldemar.com/ledger/)** · **[The decisions, and what each one cost](https://heyvaldemar.com/decisions/)**

---

<div align="center">

**Vladimir Mikhalev**

Docker Captain · CNCF Ambassador · IBM Champion

*The Verdict: production-tested analysis on YouTube.*

[YouTube](https://www.youtube.com/@heyvaldemar?sub_confirmation=1) · [Blog](https://heyvaldemar.com) · [LinkedIn](https://www.linkedin.com/in/heyvaldemar/)

</div>
