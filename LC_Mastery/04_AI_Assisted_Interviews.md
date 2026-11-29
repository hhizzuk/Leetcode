# AI-Assisted Interviews and Prompting

## What's happening

Meta started piloting **AI-enabled coding interviews** in October 2025: *"It's not 'cheating,' it's how the job is evolving"* ([Meta](https://www.linkedin.com/posts/meta_metacareers-interviewing-softwareengineering-activity-7386046074240737280-wnwA)). Other companies have started doing similar rounds. At Meta the onsite still includes a **classic no-AI coding round** too, so you need both skills. AI doesn't replace the LC work in the other files.

## How Meta's round works (as candidates report it)

From [Hello Interview](https://www.hellointerview.com/blog/meta-ai-enabled-coding) (ex-Meta founders, interviews with E5–E7 candidates):

- **Environment:** CoderPad, a **multi-file existing codebase** you didn't write, and an AI chat panel that can see the files but **can't edit them**. You write or paste the code yourself. You can pick the model (Claude, GPT, Gemini, Llama).
- **Phase 1, bug fix:** find and fix a bug. AI may or may not be allowed.
- **Phase 2, implement:** the main feature, harder than an LC medium (~120+ lines). AI is expected here.
- **Phase 3, optimize:** bigger test inputs break your solution; you have to recognize what algorithm change is needed.
- Not finishing phase 3 is fine. Candidates have gotten offers without it.

## What's graded (it's NOT prompt cleverness)

Same four areas as the classic round:
1. **Problem solving:** you pick the approach, not the AI.
2. **Code quality:** clean, and **you can explain every line the AI produced.**
3. **Verification:** you run tests often and check AI output before moving on.
4. **Communication:** you keep the interviewer in the loop while working with the AI.

The closest thing to an answer key, from an internal Meta source quoted by Hello Interview:
> **"Should use AI, but need to show you understand the code. Explain the output. Test before using. Don't prompt your way out of it."**

A Meta engineering manager on the [Brave podcast](https://brave.com/podcast/e138/) put it this way: treat the AI like **a very ambitious junior engineer**. You wouldn't let them write tons of code without reading it.

A former Meta interviewer on LeetCode Discuss: *"I have failed candidates for using LLM as a crutch for everything."*

## Why your LC skills matter MORE here

The best candidate in the Hello Interview write-up **already knew** the problem was DFS + backtracking, said so, and used the AI only to write the trie. They finished all 3 phases in 40 minutes. Candidates who asked *"how should I solve this?"* lost time evaluating whatever the AI suggested.

**So the 01 process comes first. The AI comes after you've decided the approach.**

---

## How strong engineers prompt (applies in and out of interviews)

From Addy Osmani (Google), Simon Willison, and Anthropic's Claude Code guide. They agree on almost everything:

1. **Plan before generating.** *"Don't just throw wishes at the LLM"* (Osmani). Decide the approach, then ask for code.
2. **Small, focused chunks.** One function, one bug, one feature at a time. Big asks produce a *"jumbled mess."*
3. **Context is king** (Willison). Show it the relevant files, the data model, the constraints, and what *not* to do. Start a fresh chat when the current one goes wrong.
4. **Explore → plan → code** (Anthropic). Ask it to read the code and explain it *before* writing anything.
5. **Give it a target to check against.** Tests or expected input/output make the AI far more reliable.
6. **Review everything like a junior dev's PR.** Willison: treat it as *"over-confident and prone to mistakes."* Osmani: *"If you can't explain what a module does, it doesn't go in."*

## The interview loop

```
UNDERSTAND   read the code yourself; ask the AI to summarize files to go faster
DECIDE       say your approach out loud to the interviewer (you, not the AI)
PROMPT       one small, specific step, with context and constraints
REVIEW       read the output; narrate: "this looks right, but it's not handling X"
RUN          run tests after every meaningful change
REPEAT
```

## Prompt examples: weak vs strong

| ❌ Weak | ✅ Strong |
|---|---|
| "Solve this problem." | "I'm doing BFS from the start cell, since edges are unweighted. Write just the BFS loop using `grid.neighbors(cell)` from `grid.py`. Return the distance dict. Don't touch other files." |
| "Fix the bug." | "`test_empty_cart` fails with `TypeError: 'NoneType' object is not iterable` in `Cart.total()` line 42. Read `cart.py` and `item.py` and explain the likely cause. Don't write a fix yet." |
| "Make it faster." | "This is O(n²) because of the nested loop over `words`. I want to replace the inner scan with a HashSet lookup. Show only the changed method." |
| "Is this correct?" | "List the edge cases this function doesn't handle: empty input, duplicates, a single element." |
| (Pasting 200 lines and accepting them) | "Start with a minimal version of `parse()` that handles just the happy path, so I can review it. We'll add edge cases next." |

**Useful phrasing to keep:**
- *"Explain before you code."*
- *"Only change ___. Don't modify the tests."*
- *"Here's the expected input → output: ___."*
- *"What are 3 ways this could fail?"*
- *"Write tests for this first."*

## Things that fail candidates
- Pasting the whole problem and hoping
- Accepting code you can't explain line by line
- Going silent while chatting with the AI
- Not running tests until the end
- Letting the AI pick the algorithm or architecture

---

## Drills (every other Saturday)

1. **Read unfamiliar code fast.** Open a small open-source repo or an old project. Set a 10-min timer: what does it do, where's the entry point, what's the data model? Then check yourself against the AI's summary.
2. **Catch the AI's bug.** Ask an AI to solve an LC medium you already know. Review the output *before* running it, find at least one issue or edge case it missed, and write tests that prove it.
3. **Full mock (60 min).** Take an LC problem you know and wrap it in a small multi-file setup (or have AI generate a starter repo with a planted bug + a feature to add + a stress test). Do all 3 phases with an AI chat open, **narrating out loud**, ideally with a friend acting as interviewer.
4. **Prompt review.** After any AI session, reread your prompts. Which ones gave bad output? What context was missing? Rewrite one.
