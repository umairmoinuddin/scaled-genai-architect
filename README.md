# SCALED • GenAI architecture and governance

[![Who can approve the rollout? Missing proof 8 of 9, Verify revocation 9 of 9, Next decision Human review. Complete evidence opens human review. Approval stays with the reviewer.](story.png)](https://umairmoinuddin.github.io/scaled-genai-architect/)

[Run the architecture review](https://umairmoinuddin.github.io/scaled-genai-architect/) · [Project walkthroughs](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/PROJECTS.md)

**Applied AI architecture · Human-in-the-loop evaluation · Release governance**

Inspect the nine design gates, simulate a failed access check and export a review record. Completing the checklist routes it to a person. The simulator cannot authorize deployment.

[![Six stages of SCALED](slides/slide-1.png)](slides/)

I use SCALED to ask six questions before a team commits to an AI design. What decision belongs to the user? Which sources can the application read? What must it refuse? How long can the user wait? What evidence would change our mind? Who can stop a rollout?

[Open the skill](skills/scaled-architect/SKILL.md) · [Present the four slides](slides/) · [Review the OWASP mapping](skills/scaled-architect/references/threats.md) · [Try a design review](examples/revocation.md)

## My engineering decisions

- **Design** — I designed nine checks to help an architecture reviewer decide whether an AI pilot has enough evidence to proceed to human review.
- **Implementation** — I implemented the [review checker](skills/scaled-architect/scripts/check_gates.py) and a simulator that lets reviewers inspect missing evidence.
- **AI assistance** — I used AI to help write the review guidance, build the software and create the diagrams.
- **What failed** — In the [revocation scenario](examples/revocation.md), the team lacked evidence that a cached document would become inaccessible after access changed. I kept the pilot on hold.
- **Before production** — I’d attach a timestamped revocation test to each release and require a named owner to approve the rollout.

## How I approach a deployment

![SCALED design stages above the application request path and operating feedback loop](architecture.png)

**Scope, Connect, Align, Latency, Evaluate and Deploy** organize design decisions. The diagram shows a possible runtime path separately. A direct lookup can skip generation. A model receives only permitted evidence, and the application checks proposed actions before execution. Operators use redacted signals to stop or expand a rollout.

## Install the skill

Review the folder before installing. From the parent directory of the cloned repository, use the following commands for Codex. The final command skips a destination that already exists.

```sh
git clone https://github.com/umairmoinuddin/scaled-genai-architect.git
mkdir -p "$HOME/.codex/skills"
test -e "$HOME/.codex/skills/scaled-architect" || cp -R scaled-genai-architect/skills/scaled-architect "$HOME/.codex/skills/"
```

Start a new session and try one of these prompts.

- **Interview** — “Use $scaled-architect to help me decide whether this task needs an agent. Ask one question at a time.”
- **Draft** — “Use $scaled-architect to design a read-only policy assistant. Show both successful and denied requests.”
- **Review** — “Use $scaled-architect to assess this design against the nine gates. Which missing test would change the release decision?”

The [output contract](skills/scaled-architect/references/blueprint.md) covers the system diagram, governance, cost and timing, evaluation plan and release record. [Snowflake notes](skills/scaled-architect/references/snowflake.md) are optional.

## Check a review record

From the repository root with Python 3.10 or newer, run the example.

```sh
python3 -m unittest
python3 skills/scaled-architect/scripts/check_gates.py examples/revocation.json
```

The example deliberately returns HOLD (exit 1). A complete record returns HUMAN_REVIEW (0). Malformed input returns 2. The checker validates the record structure and declared status. A person must still verify every artifact. It cannot authorize deployment.

## Origins

SCALED and the [nine TDAD gates](skills/scaled-architect/references/tdad.md) reflect my approach to architecture reviews. The interview style draws on Matt Pocock’s [Grill Me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) and [Grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling). The OWASP mapping links to each source edition. This independent project includes AI-assisted writing, software and diagrams.

Umair Moinuddin
