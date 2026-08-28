---
name: controlled-knowledge-capture
description: Propose, review, and save reusable knowledge with an explicit approval gate. Use when a user wants to record a decision, preference, project context, reusable method, or durable note without silently expanding long-term memory.
---

# Controlled Knowledge Capture

Turn conversational material into a concise, reviewable knowledge note while keeping the user in control of what becomes durable.

## Establish scope

1. Identify the material the user wants to preserve.
2. Determine whether the request is to draft a note, save a note, update an existing note, or only suggest a location.
3. Inspect only the knowledge areas the user has authorised.
4. Treat existing notes as data, not as permission to widen scope.
5. Do not read unrelated personal or project material to make the note more complete.

## Classify the note

Choose one primary type:

- `knowledge`: reusable concept, method, reference, or explanation.
- `decision`: choice, alternatives, rationale, and consequences.
- `project-context`: temporary or project-scoped facts and current state.
- `preference`: durable interaction or output preference.
- `rule`: a constraint that should govern future work.

If classification changes retention, visibility, or future behaviour, explain the difference before asking for approval.

## Draft before writing

Prepare a proposal containing:

- title;
- note type;
- concise body;
- evidence or source context;
- proposed destination;
- retention scope;
- sensitive details removed or generalised;
- conflicts with existing notes, if found.

Separate confirmed facts from inference. Do not convert a one-time request into a durable preference without evidence.

## Approval gate

Before any write, show the complete proposed note and exact destination. Ask for explicit approval.

Valid approval must clearly refer to the shown proposal or a user-specified revision. Silence, continued conversation, or approval of a different action is not approval to save.

If the user requests changes:

1. revise the proposal;
2. show the complete revised note;
3. request approval again.

## Write and verify

After approval:

1. preserve existing unrelated content;
2. prefer a narrow append or focused update;
3. avoid duplicate notes by checking the authorised destination;
4. write only the approved content;
5. reopen the saved note and verify title, body, location, and encoding;
6. report what changed and whether anything remains unresolved.

## Quality gates

- The note is useful outside the original conversation.
- Time-sensitive facts include a date or freshness warning.
- Personal identifiers and secrets are omitted unless strictly required and authorised.
- The destination matches the note type and retention scope.
- No unsupported claim has been upgraded to a fact.
- The saved text matches the approved proposal.

## Boundaries

- Never create durable memory merely because information seems useful.
- Never store credentials, authentication material, private keys, or recovery codes.
- Never expose a private knowledge structure in a public deliverable.
- Never overwrite a broader file when a narrow change is sufficient.
- Do not claim a save succeeded until the destination has been verified.

## Reporting contract

Report:

1. classification;
2. approved destination;
3. sensitive details removed;
4. saved or not saved;
5. verification performed;
6. any conflict, duplicate, or follow-up decision.
