# LC Mastery

The goal is to stop *recognizing* LeetCode answers and start *producing* them on problems you've never seen. Second goal: get good at the AI-assisted interview.

## The problem this folder fixes

> "I recognize the question and know the pattern, but I don't understand the solution or know what to do in an interview."

That's **recognition memory** ("this looks familiar"). Interviews need **recall**: building the idea from a blank page, out loud, under a timer. Seeing more solutions trains recognition. Generating them yourself trains recall. Everything here is set up to make you generate.

Google deliberately asks problems candidates haven't seen ("old ideas, new twists"), according to Mike Mroczka, ex-Google and co-author of *Beyond Cracking the Coding Interview*. Memorized answers don't survive that. A process does.

## Files (read in order)

| File | What it's for |
|---|---|
| [01_Solve_Any_Problem.md](01_Solve_Any_Problem.md) | The step-by-step process for an unseen problem (MIKE framework + interview flow) |
| [02_Practice_System.md](02_Practice_System.md) | How to practice so it turns into real skill: the daily loop, spaced re-solves, what to track |
| [03_Pattern_Notebook.md](03_Pattern_Notebook.md) | **You** fill this in: trigger, invariant, and template for each pattern, in your own words |
| [04_AI_Assisted_Interviews.md](04_AI_Assisted_Interviews.md) | How AI-enabled interviews work (Meta and others), what's graded, how to prompt, drills |
| [05_When_No_Pattern_Clicks.md](05_When_No_Pattern_Clicks.md) | What to do when you don't recognize the pattern, plus drills that make recognition improve |
| [practice_problems/](practice_problems/README.md) | 13 original medium/hard problems (health, product backend, cooking) with tests and hidden solutions |
| [problem_log.md](problem_log.md) | One row per attempt: solved cold? clue you missed? re-solve date |
| [problem_template.py](problem_template.py) | Copy this to start every problem. It makes you diagnose before you code |

## The weekly rhythm (short version)

- **Mon–Thu:** one pattern block, 2 problems/day, using the 01 process. Log every attempt.
- **Tue + Thu:** add 15 min of the "diagnose only" drill (05, Drill A) on mixed, unseen problems.
- **Fri:** re-solve last week's failures **cold**, with no notes.
- **Sat:** one timed mock, 35 min, out loud, plain editor. Every other week, make it an AI-assisted mock (see 04).
- **Sun:** update the Pattern Notebook in your own words. Rest.

## Sources (why these and not random posts)

- Gayle Laakmann McDowell (ex-Google), Mike Mroczka (ex-Google), Aline Lerner (interviewing.io), Nil Mamano (ex-Google): *Beyond Cracking the Coding Interview*; [MIKE framework write-up in The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-to-get-unstuck-during-coding-interviews)
- interviewing.io data on 100k+ interviews: [Do LeetCode stats predict performance?](https://interviewing.io/blog/how-well-do-leetcode-ratings-predict-interview-performance)
- Yangshun Tay (ex-Meta Staff Engineer, creator of Blind 75): [Tech Interview Handbook cheatsheet](https://www.techinterviewhandbook.org/coding-interview-cheatsheet/)
- NeetCode (ex-Google): [How to use NeetCode effectively](https://neetcode.io/courses/lessons/how-to-use-neetcode-effectively)
- Meta: [official LinkedIn announcement](https://www.linkedin.com/posts/meta_metacareers-interviewing-softwareengineering-activity-7386046074240737280-wnwA) and [Meta eng manager on the Brave podcast](https://brave.com/podcast/e138/)
- Hello Interview (founded by ex-Meta engineers): [Meta AI-enabled coding guide](https://www.hellointerview.com/blog/meta-ai-enabled-coding)
- Addy Osmani (Google): [My LLM coding workflow](https://addyosmani.com/blog/ai-coding-workflow/)
- Simon Willison (co-creator of Django): [How I use LLMs to write code](https://simonwillison.net/2025/Mar/11/using-llms-for-code/), [Vibe engineering](https://simonwillison.net/2025/Oct/7/vibe-engineering/)
- Anthropic: [Claude Code best practices](https://www.anthropic.com/research/claude-code-best-practices)
