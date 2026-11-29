# Practice Problems

13 original problems set in health, product backend, and cooking. **None of them names its pattern.** Figuring that out is half the exercise. Each one maps to a different technique, and they're shuffled.

| # | Problem | Theme | Difficulty |
|---|---|---|---|
| 01 | [Visit Streak](p01_visit_streak.py) | health | Medium |
| 02 | [Sugar Streak](p02_sugar_streak.py) | health | Medium |
| 03 | [Ward Outbreak](p03_ward_outbreak.py) | health | Medium |
| 04 | [Three-Dish Combo](p04_three_dish_combo.py) | cooking | Medium |
| 05 | [Oven Count](p05_oven_count.py) | cooking / backend | Medium |
| 06 | [Heart Rate Recovery](p06_heart_rate_recovery.py) | health | Medium |
| 07 | [Server Shards](p07_server_shards.py) | backend | Hard |
| 08 | [Calorie Balance](p08_calorie_balance.py) | health | Medium |
| 09 | [Prep Order](p09_prep_order.py) | cooking | Medium |
| 10 | [Kitchen Tickets](p10_kitchen_tickets.py) | product backend / cooking | Medium |
| 11 | [Patient Linking](p11_patient_linking.py) | health backend | Medium |
| 12 | [Protein Servings](p12_protein_servings.py) | health / cooking | Medium |
| 13 | [Topping Combos](p13_topping_combos.py) | cooking / product | Medium |

## How to use them

1. **Diagnose first.** Each file has a diagnosis block at the top of the code. Fill it in (brute force, bounds, triggers, pattern + why) **before** writing the function. Use [01_Solve_Any_Problem.md](../01_Solve_Any_Problem.md), and [05_When_No_Pattern_Clicks.md](../05_When_No_Pattern_Clicks.md) if nothing clicks.
2. **Code it, then run the tests:**
   ```bash
   python3 p02_sugar_streak.py
   ```
3. **Check your diagnosis** against [solutions/ANSWER_KEY.md](solutions/ANSWER_KEY.md). Each solution file also has the trigger, the invariant, and a "why not X?" note.
4. **Log it** in [problem_log.md](../problem_log.md), and especially the clue you missed.
5. **Check overall progress:**
   ```bash
   python3 run_all.py
   ```

**Quick diagnose drill:** read all 13 statements, give yourself 2 minutes each, write down a pattern for each, then check the answer key. Do this *before* solving any of them.

**Pairs worth comparing afterward:** #02 vs #08 (why one works with a window and the other doesn't), and #12 vs #13 (counting the best value vs listing every option).
