# Decision log

Whenever we choose between real alternatives and the choice would take more than an hour to undo, we record it here. Ten minutes per decision is enough. We never delete rows: if we change our mind, we mark the old row "Replaced by D-0xx"—those usually make the best interview stories.

The rows marked "Proposed" come from the guides. We discuss each one before that work starts and change its status to "Agreed." Once we have evidence, it becomes "Confirmed" or "Replaced."

| ID | Week | Decision | Rejected | Why | Reconsider when | Date | Status |
|---|---|---|---|---|---|---|---|
| D-001 | 1 | Main metric: [[ ]] | [[ ]] | [[ ]] | [[ ]] | | Open |
| D-002 | 1 | Split at August 11, 2021 and July 16, 2022, the same for everybody | Hold out each user's last product | The alternative lets the model learn from the future | Too few users in the test period | | Proposed |
| D-003 | 1 | Public: product ID, name, score. Reviews behind a login | Show reviews in the demo | The dataset doesn't come with a license | We switch to data that has one | | Proposed |
| D-004 | 2 | 4 and 5 stars count as liked | Any review, or rating above the person's average | Simple and easy to understand | Many 5-star reviews are only about shipping | | Proposed |
| D-005 | 3 | A first-time customer sees [[ ]] | [[ ]] | [[ ]] | [[ ]] | | Open |
| D-006 | 4 | Cloud Run for the public service | Kubernetes, a virtual machine | Almost no traffic, nothing to maintain | Several services must run continuously | | Replaced by D-013 |
| D-007 | 4 | We roll back when [[one number]] | | | | | Open |
| D-008 | 5 | The service uses lists from [[ALS or Two-Tower]] | [[ ]] | [[ ]] | [[ ]] | | Open |
| D-009 | 6 | A taste goes into the text only with a review behind it | Everything the LLM infers | Every claim can be checked | | | Proposed |
| D-010 | 7 | AI reordering is worth it if [[number, fixed before the results]] | | | Never, for this comparison | | Open |
| D-011 | 7 | Code checks price and console, not the LLM | Let the LLM judge | The limit has to hold every time | | | Proposed |
| D-012 | 6 | PostgreSQL with pgvector locally; the service keeps its file | A cloud database, a separate vector database, no database at all | We learn to switch models without a deployment, at zero cost | Lists have to change without a deployment | | Proposed |
| D-013 | 4 | Docker Compose locally. Cloud Run and Kubernetes are optional | Cloud Run for a public URL, Kubernetes | We start small: no bill, no cloud account, and the same image can move later | Someone outside our network needs the URL | | Proposed |

## Two decisions we'd like to be asked about

### [[D-0xx. The decision in one sentence]]

| Option | Pros | Cons | Cost | Evidence |
|---|---|---|---|---|
| [[ ]] | [[ ]] | [[ ]] | [[ ]] | [[ ]] |

Why we chose it, and what we gave up: [[ ]]

The best argument against it, and what we'd say: [[ ]]
