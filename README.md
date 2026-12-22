# Career Automation | n8n, Telegram & Gmail

**Business Analysis Portfolio | December 2026**

A personal project demonstrating requirements analysis, business process automation, system integration, rule-based filtering, data mapping, test design, and iteration. AI assisted the design and implementation process; vacancy filtering in the observed workflow was rule-based, not an LLM runtime.

## Business problem

Job seekers repeatedly monitor multiple public channels and mailboxes, encounter duplicate vacancies and irrelevant posts, and may miss relevant opportunities. The project designed a private notification process that reduces repetitive manual review.

## Observed solution architecture

```mermaid
flowchart TD
    T[Schedule / manual trigger] --> A[Channel list]
    A --> B[Fetch public channel page]
    B --> C[Extract posts and split digests]
    C --> D{Relevant vacancy?}
    D -- No --> X[Skip]
    D -- Yes --> E{Already saved?}
    E -- Yes --> X
    E -- No --> F[Save to job vacancies table]
    F --> G[Format vacancy alert]
    G --> H[Private Telegram]
    I[On workflow error] --> J[Send private error alert]
    K[Gmail / Webhook] --> L[Career message filter]
    L --> M[Private Telegram]
```

The Job Monitor was configured for six Telegram sources and a two-hour schedule. Gmail processing is a separate workflow. No automatic recruiter outreach is performed.

| Requirement | Acceptance criterion |
|---|---|
| Collect vacancies | Retrieve public posts; skip unreachable sources. |
| Filter relevant jobs | Keep BA, ERP/BAS, finance, accounting, legal roles. Exclude dating, chat operator and suspicious ads. |
| Prevent duplicates | Previously stored and repeated digest items do not generate alerts. |
| Persist data | Store source, post URL, source text, timestamps, categories. |
| Notify owner privately | Build role, company, location, salary, requirements, source summary. |
| Handle errors | Send a private error alert when a monitored workflow fails. |

## Business Analyst contribution

- Defined the business problem, target scope and notification fields.
- Designed the process and data mappings between public Telegram sources, n8n Data Tables, a private Telegram delivery channel, and a separate email workflow.
- Defined exclusions and duplicate-prevention criteria, requested tests, reviewed reported defects and iteration results, and approved publication.

## Validation evidence (historical n8n project)

- Execution 22 reportedly stored 15 rows and sent 15 alerts; five digest duplicates were subsequently identified.
- Execution 23 reportedly found 27 matches already saved, with zero new alerts.
- Error alert delivery was tested using a simulated failure.
- 48 rows were displayed in the table on 22 December 2026; this is not a unique vacancy count.
- Outstanding: real automatic schedule run, real failure handling, verification of company name extraction, and historical duplicate cleanup.

## Portfolio resources

- [Logical workflow model (JSON)](docs/workflow-model.json)

### Offline illustrative demo

The `demo/` folder is a **newly created, simplified offline demonstration**, not the original n8n workflow export. It uses fictional inputs and makes no network requests. It has no credentials, email addresses, bot tokens, chat IDs, or private vacancy data.

```bash
python3 demo/monitor_demo.py
python3 -m unittest discover -s demo -p 'test_*.py'
```

The demo evaluates three posts, saves one new relevant mock vacancy, excludes an unrelated advertisement, skips a previously saved post, and creates a simulated notification. No actual Telegram or Gmail messages are sent.

## Original n8n export status

The original n8n exports are deliberately **not included**: they have not been independently reviewed or sanitized. This repository contains a transparent logical reconstruction and a safe offline example, not an importable n8n backup.
