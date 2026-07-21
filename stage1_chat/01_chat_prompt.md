# Stage 1 — Chat UX: Prompt used to generate the API spec

**Tool category:** Chat-based AI (e.g., ChatGPT, Claude chat, Gemini chat)
**Role in workflow:** Generate a *structured, machine-readable contract* (OpenAPI) that the next stage can consume without human rewriting.

## Prompt given to the chat AI

> You are an API designer for a capital-markets platform. Design a small REST API
> for placing and retrieving investor trade orders.
>
> Requirements:
> - `GET /v1/health` — liveness probe, returns `{ "status": "ok" }`.
> - `POST /v1/orders` — place an order. Body: `symbol` (non-empty string),
>   `side` (`buy` or `sell`), `quantity` (integer > 0), `price` (number > 0).
>   The server computes `notional = quantity * price`, assigns an `order_id`
>   (UUID) and a `status` of `accepted`. Reject invalid input with HTTP 422.
> - `GET /v1/orders/{order_id}` — retrieve a previously placed order, or 404 if
>   it does not exist.
>
> Output ONLY a valid OpenAPI 3.1 document in YAML. No prose. Use precise schemas
> with validation constraints (minLength, exclusiveMinimum, enum) so that a
> downstream code generator can scaffold the models and validation directly.

## Why this stage is a good fit for a chat UX

Chat interfaces are strong at open-ended *design* work: you describe intent in
natural language and iterate conversationally ("add a `price` field", "make
quantity an integer"). The deliverable is deliberately a **structured artifact
(OpenAPI YAML)** rather than prose — that structure is the "hand-off contract"
that makes the next UX stage able to act on the output automatically.

The exact chat tool does not matter: any chat assistant that can emit YAML works.
The workflow depends on the *format* of the output, not the vendor.
