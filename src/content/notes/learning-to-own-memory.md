---
title: 'Chapter zero: learning to think about memory'
description: A proposed first experiment for the systems log — distinguish values, addresses, lifetimes, and ownership.
date: 2026-11-12
kind: systems
tags: [memory, first-principles, systems]
draft: true
---

**Starter outline, not a completed experiment.** Replace this with your own code, output, and observations before publishing.

## The question

What does it mean for a value to live somewhere, and who is responsible for how long it remains valid?

## A small experiment

Begin with a local value and a pointer to it. Inspect the value and its address. Then explain why returning a pointer to a function's local variable would be unsafe in C.

```c
#include <stdio.h>

int main(void) {
    int value = 42;
    int *address = &value;
    printf("value=%d address=%p\n", *address, (void *)address);
    return 0;
}
```

Compile with warnings enabled. Record the compiler and flags you used. This example only reads the pointer while its target is alive.

## What to record

- What did you expect?
- What did the program actually print?
- Which details are guaranteed by the language, and which depend on this environment?
- What is your next experiment?

## The next question

How does explicit allocation change the lifetime, and what mistakes become possible when ownership is unclear?
