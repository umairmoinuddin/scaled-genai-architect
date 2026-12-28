# SCALED architecture and governance

## SCALED for GenAI applications

![Six decisions shape how an application moves from a proposal to a controlled release.](slide-1.png)

Start with the decision a person needs to make.

## How a request moves through the application

![The application checks permissions before retrieval and validates the result before delivery.](slide-2.png)

A model can propose an action. The application decides whether to allow it.

## Governance before and after release

![Each control needs a named owner and a way to check that it works.](slide-3.png)

Keep a decision record with the owner, test result, remaining risk and next review.

## Test-driven agent development

![Define expected behavior before writing the first prompt. Review all nine gates as the design changes.](slide-4.png)

A critical access failure blocks release at any average score.

## Three OWASP lists guide the threat review

![One failure can involve several categories. Record the evidence once and link the relevant risks.](slide-5.png)

The full review guide maps 30 questions to evidence across the three lists.

## A release decision after access changes

![Suppose a user loses access to a document while its search result remains cached.](slide-6.png)

The next test belongs to the data owner and the engineer who controls retrieval.

[Threat review and sources](../skills/scaled-architect/references/threats.md)
