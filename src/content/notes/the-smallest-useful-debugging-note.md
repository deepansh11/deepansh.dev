---
title: The smallest useful debugging note
description: A reusable outline for turning a solved bug into knowledge you can use again.
date: 2026-11-11
kind: fieldnote
tags: [debugging, engineering]
draft: true
---

**Starter template.** Add a real, non-confidential example and your own perspective before publishing.

## Symptom

Describe what was observable. Include expected behavior and actual behavior, not an assumed cause.

## Competing explanations

List two or three plausible explanations and the smallest check that could distinguish them.

| Hypothesis | Evidence needed | Result |
| --- | --- | --- |
| A stale value | Compare the stored value with the request | To be recorded |
| A timing issue | Reproduce with controlled ordering | To be recorded |

## The fix and the guardrail

Explain the change, then identify the regression test or measurement that would catch the problem next time.

## What I would do differently

This is the part your future self will thank you for. What check would have saved the most time?
