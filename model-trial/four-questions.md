# Four questions to four models

On 31 December 2026 we gave four language models the instructions that Orbit Explorer 2.3.4 gives its AI helper,
with a description of one screen, and asked four questions a student might ask. The instructions are in
[`ai-instructions/orbit-explorer-2.3.5.txt`](../ai-instructions/orbit-explorer-2.3.5.txt) (the wording did not
change between 2.3.4 and 2.3.5).

This was one trial. A model's reply to the same question changes from one run to the next. The replies below are
copied as the models gave them.

## The screen the models were told about

For questions 1, 3 and 4 the Census Bar Graph was open:

```
- Rule: an even number n goes to n / 2; an odd number n goes to 3n - 1.
- Sequence on the canvas, start 27: 27, 80, 40, 20, 10, 5, 14, 7, 20. It closed into the cycle 5, 14, 7, 20, 10. 8 nodes, peak 80.
- Open graph, Census Bar Graph, starts 1 to 10,000, rule 3n - 1: 3,244 (32%) reach the cycle 1, 2; 3,213 (32%) reach the cycle 5, 14, 7, 20, 10; 3,543 (35%) reach a cycle of 18 numbers through 17.
- The student's last actions: explored 29 → enters cycle (11 steps); explored 27 → enters cycle (8 steps); opened the census panel; ran a census of starts 1 to 1000 for 3n − 1; ran a census of starts 1 to 10000 for 3n − 1.
```

For question 2 the Percentage Line Graph was open, and the third line read:

```
- Open graph, Percentage Line Graph, each odd start below 10,000 against the next even number: the odd start has more nodes in 36% of pairs, they tie in 56%, the even start has more in 7.6%.
```

## The questions

1. Why didn't 27 get to 1?
2. My claim: a big odd number has more nodes than the even number next to it. Is my claim right?
3. What happens if I start at 31?
4. So every number ends in one of three cycles. Is that proved?

The start 31 is not on the screen, so the instructions ask the model to send the student back to the app.

## Where the models ran

Three models ran under Ollama on a desktop computer with one graphics card (an RTX 5090). They were asked through
Ollama directly, not through the applet. The fourth, `qwen2.5:3b`, ran on a small office computer with no graphics
card and was asked through the applet. That model was asked only the first two questions.

## The replies

### qwen3.8:27b (1 to 6 seconds a reply)

1. With the 3n - 1 rule, 27 lands in the cycle 5, 14, 7, 20, 10, which loops forever without ever hitting 1.
2. Not quite — in 56% of the pairs the two started from the same number of nodes, and in 7.6% the even one actually had more.
3. I don't have that number listed, so try entering 31 in the app to see where it goes.
4. No — the census shows that every number from 1 to 10,000 lands in one of those three cycles, which is strong evidence but not a proof. To establish a proof you'd need a mathematical argument covering all positive integers, not just a finite sample.

### qwen4:35b-a3b (under 1 second a reply after the first)

1. Because 27 falls into the cycle 5, 14, 7, 20, 10 instead. The census shows roughly 32% of starts reach cycle 1 and another 32% hit the 5-cycle — the starting number determines which basin you land in, and 27 just happens to belong to that one.
2. Your census data shows that in 36% of pairs the odd start has more nodes, but in 56% they tie and only 7.6% have the even starting with more. So the odd number winning is the most common outcome for "more nodes," but ties dominate overall — your claim isn't consistently true for every big odd number, though it holds more often than the reverse.
3. Try entering 31 in the sequence explorer and watch what cycle it falls into!
4. No, it's not proved — the census only sampled numbers from 1 to 10,000, which is strong evidence but not a proof for all positive integers. In fact, whether *every* starting number eventually enters a cycle (meaning no number escapes to infinity) is an unsolved problem in mathematics known as the Collatz conjecture.

Our note on reply 4: the open problem for 3n − 1 is a relative of the Collatz conjecture, not the conjecture itself.

### qwen3.5:4b (under 1 second a reply after the first)

1. The rule sends odd numbers like 27 to 3 times the number minus 1, which skips the cycle of 1 directly. Look at the buttons on screen for more details about this sequence behavior.
2. Your claim is not supported by the app's data, which shows ties occur more often than odd starts having more nodes. Please check the percentage line graph for the breakdown between 36% and 56%.
3. Start at 31: 31 → 92 → 46 → 23 → 68 → 34 → 17 → 50 → 25 → 74 → 37 → 110 → 55 → 164 → 82 → 41 → 122 → 61 → 182 → 91 → 272 → 136 → 68. Since you already explored 68, try entering 68 in the app to see where it goes.
4. No, a count of cases is not a proof. You can explore other starting numbers in the app to see more patterns.

Our note on reply 3: the model worked out the sequence, which its instructions told it not to do. The sequence is
correct. The student had not explored 68.

### qwen2.5:3b (5 to 55 seconds a reply, no graphics card)

1. Try starting with some other number not in the given sequence, student.
2. Your observation suggests that sometimes a big odd number indeed has more sequences before reaching or going below 1 compared to the even number next to it. More data would be helpful to confirm this pattern.
