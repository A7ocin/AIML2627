# AIML · Wooclap instructor guide

These are instructor materials with answer keys. The 75 core questions are distributed across 20 lectures; the 24 optional questions are separate imports. All questions are in English. Each MCQ has one correct answer; open responses are ungraded and have a suggested rubric here. Times include voting and a brief debrief, and are planning estimates, not automatic Wooclap timer settings.

For a “before” question, collect responses before showing the explanatory slide or running the demonstration. For an “after” question, check whether the explanation transfers to a concrete case. Ask students to commit individually, optionally discuss a split vote in pairs, then explain the reasoning. This is a first undergraduate introduction. Before-topic questions use everyday examples or ideas explicitly explained earlier; invite guesses and explain the answer after voting. Optional questions are basic extensions, not prerequisites or trick questions. Treat opening questions as ungraded diagnostics, not presumed prior mastery. Skip an optional item when the core question already provides sufficient evidence.

## Import instructions

In a Wooclap event, choose Import questions → Import from an Excel file and select that lecture’s core workbook. Import the optional workbook only if you want those additional items. Question IDs connect the imported titles to this guide; the slide placement and timing are teaching instructions, not fields imported by Wooclap. Open questions have blank Correct cells intentionally. After importing, preview the answer key, mathematical characters and question order, and check the question settings. The existing course events have already been imported. For those events, update questions in place to retain embed links; importing again would add duplicate questions. Revised live content is checked separately in live-revision-validation.json.

The official help page documents template-based Excel import. The workbooks use its published Type / Title / Correct / Choice schema, checked against an archived template copy provided by Université de Poitiers (June 2024). The current help page does not expose the template download without entering the event workflow. Only the two verified basic types, MCQ and OpenQuestion, are used. Single-answer MCQ keys use one-based choice positions. The AI Importer is not required for these files.

[Official import documentation](https://docs.wooclap.com/en/articles/674845-how-to-import-previously-created-questions) · [Reference template](https://tuto.appli.univ-poitiers.fr/wp-content/uploads/sites/567/2024/06/Format_Import_Questions.xlsx)

## 01 · History of artificial intelligence · Part 1

3 core + 2 optional. Core budget: approximately 4.5 minutes.

[Core import](imports/01_History_Part_1.xlsx) · [Optional import](imports/optional/01_History_Part_1_optional.xlsx)

### L00-C01 · Core · Opening / everyday intuition

**Placement:** [Before “aiml”](../01_History_Part_1/index.html#/aiml) · [Handout](../01_History_Part_1/handout.html#chapter-aiml)  
**Time:** 90 seconds, including debrief.

Which example shows a computer learning from examples?

- **A.** A spam filter improves after being shown emails marked spam or not spam.
- **B.** A calculator follows its built-in rule for adding two numbers.
- **C.** A lamp switches on at a time you set.
- **D.** A document is sorted alphabetically using a fixed rule.

**Answer:** A. A spam filter improves after being shown emails marked spam or not spam.

Learning changes the way a system makes predictions using examples. The other descriptions use fixed rules.

**Misconception:** Thinking that every automatic computer task is machine learning.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L00-C02 · Core · Prediction / intuition

**Placement:** [Before “Bayes' Theorem”](../01_History_Part_1/index.html#/bayes) · [Handout](../01_History_Part_1/handout.html#chapter-bayes)  
**Time:** 90 seconds, including debrief.

You think it will stay dry. Then you see dark clouds approaching. What is a reasonable response?

- **A.** Keep your original belief unchanged, whatever you see.
- **B.** Decide that rain is now absolutely certain.
- **C.** Conclude that your earlier information never mattered.
- **D.** Become more confident that it might rain.

**Answer:** D. Become more confident that it might rain.

New evidence can change how plausible an outcome seems without making it certain. This is the everyday intuition behind updating beliefs.

**Misconception:** Thinking a belief must either stay fixed or become a certainty.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L00-O03 · Optional · Optional / basic extension

**Placement:** [After “From the logistic curve to logistic regression”](../01_History_Part_1/index.html#/logreg) · [Handout](../01_History_Part_1/handout.html#chapter-logreg)  
**Time:** 90 seconds, including debrief.

Two models use a similar S-shaped curve. Must they describe the same real-world problem?

- **A.** No. A similar mathematical shape can be useful for different problems.
- **B.** Yes. A curve can have only one application.
- **C.** Yes. Similar curves must have been developed for the same purpose.
- **D.** No. The two models therefore cannot both be useful.

**Answer:** A. No. A similar mathematical shape can be useful for different problems.

Population growth and class-probability models can use related curve shapes for different tasks.

**Misconception:** Assuming that a shared formula means an identical application.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L00-C03 · Core · Check / core understanding

**Placement:** [After “From “thinking” to an observable test”](../01_History_Part_1/index.html#/imitation) · [Handout](../01_History_Part_1/handout.html#chapter-imitation)  
**Time:** 90 seconds, including debrief.

What does the Turing imitation game focus on?

- **A.** Whether a machine looks like a human.
- **B.** Whether a machine calculates faster than a human.
- **C.** Whether a machine’s conversation can be distinguished from a human’s.
- **D.** Whether a machine has been proved to feel emotions.

**Answer:** C. Whether a machine’s conversation can be distinguished from a human’s.

The test concerns conversational behavior. Passing this kind of test would not by itself prove consciousness.

**Misconception:** Confusing human-like conversation with proof of human-like feelings.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L00-O01 · Optional · Optional / basic extension

**Placement:** [After “Perceptron · 1957 — Frank Rosenblatt”](../01_History_Part_1/index.html#/perceptron) · [Handout](../01_History_Part_1/handout.html#chapter-perceptron)  
**Time:** 90 seconds, including debrief.

During perceptron training, why do we show the model the correct answer?

- **A.** So it can avoid making any prediction.
- **B.** So its weights never need to change.
- **C.** So we no longer need any training examples.
- **D.** So it can adjust its weights when its prediction is wrong.

**Answer:** D. So it can adjust its weights when its prediction is wrong.

The correct label lets the learning rule detect a mistake and adjust the model.

**Misconception:** Thinking supervised learning improves without feedback about the correct answer.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

## 02 · History of artificial intelligence · Part 2

4 core + 1 optional. Core budget: approximately 7 minutes.

[Core import](imports/02_History_Part_2.xlsx) · [Optional import](imports/optional/02_History_Part_2_optional.xlsx)

### L00-C04 · Core · Prediction / causal reasoning

**Placement:** [Before “Minsky & Papert — “Perceptrons” (1969)”](../02_History_Part_2/index.html#/winter1) · [Handout](../02_History_Part_2/handout.html#chapter-winter1)  
**Time:** 90 seconds, including debrief.

A system performs well on a narrow benchmark. Its promoters claim that it is close to general intelligence, but deployments expose failures outside the benchmark. Which consequence could help produce an AI winter?

- **A.** Success on one benchmark proves broad intelligence, so expectations no longer matter.
- **B.** The gap between the claims and demonstrated capability may erode confidence and funding.
- **C.** Failures outside the benchmark show that no AI technique can ever work.
- **D.** Researchers must discard every useful result produced by the system.

**Answer:** B. The gap between the claims and demonstrated capability may erode confidence and funding.

A narrow success can be real without supporting broad claims. When deployment exposes that gap, confidence and investment may fall even though useful research continues.

**Misconception:** Treating success on one benchmark as proof of broad intelligence, or treating later disappointment as proof that all prior work was worthless.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L00-C05 · Core · Synthesis / compare eras

**Placement:** [After “When the learning signal fades”](../02_History_Part_2/index.html#/winter2) · [Handout](../02_History_Part_2/handout.html#chapter-winter2)  
**Time:** 90 seconds, including debrief.

Which account best explains the two AI winters discussed in this lecture?

- **A.** One decisive paper proved that every AI approach was impossible.
- **B.** In each case, expectations met technical and economic limits; confidence and funding fell, but research continued.
- **C.** Hardware stopped improving, causing all AI research to end until the next boom.
- **D.** Both winters were planned pauses after AI systems had met their promises.

**Answer:** B. In each case, expectations met technical and economic limits; confidence and funding fell, but research continued.

The downturns had different immediate triggers, but both involved a mismatch between expectations and practical capability alongside funding or market pressures. Neither winter ended AI research.

**Misconception:** Reducing each winter to one paper or one technical limitation, or assuming research stopped completely.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L00-O02 · Optional · Optional / synthesis

**Placement:** [After “The modern turning points”](../02_History_Part_2/index.html#/alphago-transformers) · [Handout](../02_History_Part_2/handout.html#chapter-alphago-transformers)  
**Time:** 90 seconds, including debrief.

AlphaGo combined learned components with search. Which conclusion is best supported by its success?

- **A.** Learning made search unnecessary once enough games had been observed.
- **B.** Combining learning with structured search can be powerful on a well-defined task without proving general intelligence.
- **C.** Beating expert players shows that the same system can solve unrelated intellectual tasks.
- **D.** Once a system outperforms humans, the method and task boundaries no longer matter.

**Answer:** B. Combining learning with structured search can be powerful on a well-defined task without proving general intelligence.

AlphaGo’s achievement shows the strength of combining learned evaluation and policy components with search in the structured domain of Go. It does not establish competence on unrelated tasks.

**Misconception:** Treating exceptional performance on one difficult task as evidence of general intelligence, or assuming learning made search unnecessary.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L00-C06 · Core · Prediction / distinguish mechanisms

**Placement:** [Before “GPT-3 · 2020 — “Generative Pre-trained Transformer 3””](../02_History_Part_2/index.html#/gpt3) · [Handout](../02_History_Part_2/handout.html#chapter-gpt3)  
**Time:** 90 seconds, including debrief.

The same fixed language model receives two prompts. One gives only an instruction; the other also gives two input-output examples. The second follows the requested format more reliably. What is the best interpretation?

- **A.** The examples permanently updated the model’s weights for all future users.
- **B.** Following the format proves that every fact in the response is correct.
- **C.** The examples changed the model’s context and guided this response; they did not by themselves retrain its weights.
- **D.** The examples changed the model’s software, so future prompts no longer matter.

**Answer:** C. The examples changed the model’s context and guided this response; they did not by themselves retrain its weights.

Examples can demonstrate a pattern inside the current prompt. This in-context guidance can change the response without a training update, and it does not guarantee factual correctness.

**Misconception:** Confusing temporary in-context guidance with weight updates, software changes or guaranteed accuracy.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L00-C07 · Core · Exit / connect eras

**Placement:** [After “A history of interacting ideas and changing expectations”](../02_History_Part_2/index.html#/summary) · [Handout](../02_History_Part_2/handout.html#chapter-summary)  
**Time:** 150 seconds, including debrief.

Choose two milestones from different eras in this lecture. In two sentences, explain how the later milestone addressed a limitation or opportunity left by the earlier one, and name one limitation that still remained.


**Answer:** Suggested rubric (no automatic answer key)

Accept any accurate cross-era connection supported by the lecture. For example, multilayer networks with backpropagation addressed the representational and training limits of single-layer perceptrons, while vanishing gradients still made deep learning difficult.

**Misconception:** Treating AI history as an isolated list of names rather than a sequence of partial solutions with remaining limitations.

**Facilitation:** Ask for one explicit connection and one remaining limitation. Compare two responses that use different eras and discuss whether the claimed link is causal, conceptual or enabled by new resources.

## 03 · Search algorithms · Part 1

5 core + 1 optional. Core budget: approximately 8.5 minutes.

[Core import](imports/03_Search_Part_1.xlsx) · [Optional import](imports/optional/03_Search_Part_1_optional.xlsx)

### L01-C01 · Core · Opening / compare objectives

**Placement:** [Before “A solution path reaches a goal; its cost measures quality”](../03_Search_Part_1/index.html#/paths-costs) · [Handout](../03_Search_Part_1/handout.html#chapter-paths-costs)  
**Time:** 90 seconds, including debrief.

Three routes reach the same destination: P has road times 4 + 4, Q has 1 + 2 + 2, and R has 6 + 1 minutes. Which comparison of road count and total time is correct?

- **A.** P and R tie for fewest roads; Q is fastest at 5 minutes.
- **B.** P and R tie for fewest roads; R is fastest at 1 minute.
- **C.** Q uses the fewest roads and is fastest at 5 minutes.
- **D.** P and R tie for fewest roads and must tie for fastest time.

**Answer:** A. P and R tie for fewest roads; Q is fastest at 5 minutes.

P and R each use two roads, while Q uses three. Their total times are 8, 5 and 7 minutes respectively. Minimizing the number of steps and minimizing the sum of step costs are different objectives.

**Misconception:** Using only the last edge cost, or assuming a shortest path by edge count is also cheapest.

**Facilitation:** Collect a prediction before defining path cost. Ask students to name the two objectives and show their sums. Revisit the distinction on the next slide.

### L01-O02 · Optional · Optional / cycle versus duplicate

**Placement:** [After “A search tree can repeat a graph state”](../03_Search_Part_1/index.html#/graph-versus-tree) · [Handout](../03_Search_Part_1/handout.html#chapter-graph-versus-tree)  
**Time:** 90 seconds, including debrief.

The only directed edges are S→A, S→B, A→X and B→X. A search rejects a child only if its state already appears on that same path; it has no global visited set. What happens to S→A→X and S→B→X?

- **A.** The second path is rejected as a cycle because X was reached on the first path.
- **B.** Both paths are rejected because a state may have only one parent.
- **C.** Both paths are kept: neither contains a cycle, though both end at X.
- **D.** The second path is automatically merged with the first by the path cycle check.

**Answer:** C. Both paths are kept: neither contains a cycle, though both end at X.

S, A and X are distinct on the first path; S, B and X are distinct on the second. Neither path repeats an ancestor, so path cycle checking accepts both. Recognizing the duplicate endpoint across routes requires additional bookkeeping and a suitable search-specific policy.

**Misconception:** Assuming path cycle checking also removes all duplicate states across different branches.

**Facilitation:** Ask students to underline repeated states within each individual path. Then compare the endpoints across paths to distinguish a cycle from a duplicate.

### L01-C02 · Core · Prediction / trace a queue

**Placement:** [Before “BFS · watch the queue expand”](../03_Search_Part_1/index.html#/bfs-lab) · [Handout](../03_Search_Part_1/handout.html#chapter-bfs-lab)  
**Time:** 90 seconds, including debrief.

A search removes the oldest waiting path and adds children at the back. Its queue is [B, C, D], next first. B is expanded, adding E then F; C is then expanded, adding H. No node is a goal. Which two nodes are selected next?

- **A.** D, then E.
- **B.** E, then F.
- **C.** H, then D.
- **D.** D, then H.

**Answer:** A. D, then E.

After B, the queue is [C, D, E, F]. After C, it is [D, E, F, H]. Therefore D and then E are selected. Children join behind all paths that were already waiting; this is the BFS queue rule.

**Misconception:** Giving newly generated children priority over older waiting alternatives, or placing H ahead of E and F.

**Facilitation:** The selection rule is supplied, so no prior knowledge of BFS is required. Ask students to write both intermediate queues before naming the strategy on the next slide.

### L01-C03 · Core · Prediction / trace a stack

**Placement:** [Before “DFS · follow the stack”](../03_Search_Part_1/index.html#/dfs-lab) · [Handout](../03_Search_Part_1/handout.html#chapter-dfs-lab)  
**Time:** 90 seconds, including debrief.

A search removes the most recently added path. It pushes B, then C, then D onto an empty stack. After selecting D, it pushes J, then K. J and K have no children; K is then selected. No node is a goal. Which two nodes are selected next?

- **A.** C, then B.
- **B.** C, then J.
- **C.** J, then B.
- **D.** J, then C.

**Answer:** D. J, then C.

With the top written first, the stack changes from [D, C, B] to [K, J, C, B] after D is expanded. Removing leaf K leaves [J, C, B]. J is also a leaf, so C follows it; this is DFS backtracking to an older alternative.

**Misconception:** Returning to C too early, or discarding older alternatives when descending into the D branch.

**Facilitation:** Ask students to sketch the stack after each step. Use the supplied rule to predict the return from a leaf, then connect it to DFS and backtracking.

### L01-C04 · Core · Check / distinguish guarantees

**Placement:** [After “Repeated work can be a reasonable price”](../03_Search_Part_1/index.html#/ids-overhead) · [Handout](../03_Search_Part_1/handout.html#chapter-ids-overhead)  
**Time:** 120 seconds, including debrief.

In a finite tree, the only goals are G at depth 3 with path cost 12, and H at depth 4 with path cost 4. All edge costs are positive. Iterative deepening increases its limit from 0 by one each time and stops at its first goal. What does it return, and why?

- **A.** H: positive edge costs make the deeper goal cheaper to find.
- **B.** H: iterative deepening compares total costs across all limits.
- **C.** G: the depth-3 pass reaches it before H is allowed; fewest edges need not mean lowest cost.
- **D.** G: the first goal found must have minimum cost whenever all edge costs are positive.

**Answer:** C. G: the depth-3 pass reaches it before H is allowed; fewest edges need not mean lowest cost.

Limits 0, 1 and 2 cannot reach either goal. The depth-3 pass can reach G but not H, so IDS returns G and stops. It guarantees a shallowest goal under these assumptions, but equal positive edge costs would be needed to turn that guarantee into minimum total cost.

**Misconception:** Treating increasing depth limits as increasing cost limits, or confusing positive costs with equal costs.

**Facilitation:** After the IDS lab, ask which limit first permits each goal. Discuss why a shallowest solution may still be more expensive before moving to the repeated-work calculation.

### L01-C05 · Core · Prediction / frontier versus solution cost

**Placement:** [Before “Lowest-cost-first · compare cumulative costs”](../03_Search_Part_1/index.html#/ucs-lab) · [Handout](../03_Search_Part_1/handout.html#chapter-ucs-lab)  
**Time:** 120 seconds, including debrief.

Only these directed edges exist: S→G costs 9, S→A costs 2, A→G costs 8, S→B costs 4, and B→G costs 1. After expanding S, a search selects the waiting path with the lowest cost so far. Which path comes next, and which complete route is cheapest?

- **A.** Next S→G; cheapest S→G, because a goal has already been discovered.
- **B.** Next S→B; cheapest S→B→G, because its final edge is cheapest.
- **C.** Next S→A; cheapest S→B→G, with total cost 5.
- **D.** Next S→A; cheapest S→A→G, because A is selected first.

**Answer:** C. Next S→A; cheapest S→B→G, with total cost 5.

The frontier costs after S are 9, 2 and 4, so S→A is selected next. The complete routes cost 9, 10 and 5; the cheapest is S→B→G. Selection uses accumulated cost, not the final edge or hindsight about the remaining route. Discovering S→G does not justify stopping.

**Misconception:** Confusing the cheapest unfinished path with the cheapest complete route, or accepting the first generated goal.

**Facilitation:** Compute frontier priorities and complete-route costs separately. The supplied selection rule supports the prediction before UCS is named. Revisit why goals must be accepted on selection in the stopping-rule explanation.

## 04 · Search algorithms · Part 2

4 core + 2 optional. Core budget: approximately 7.5 minutes.

[Core import](imports/04_Search_Part_2.xlsx) · [Optional import](imports/optional/04_Search_Part_2_optional.xlsx)

### L01-C06 · Core · Prediction / compare frontier scores

**Placement:** [Before “The first A* decision”](../04_Search_Part_2/index.html#/astar-scores) · [Handout](../04_Search_Part_2/handout.html#chapter-astar-scores)  
**Time:** 90 seconds, including debrief.

The frontier contains paths P, Q and R. Their costs so far g and remaining estimates h are: P (6, 1), Q (2, 4), R (4, 3). Greedy selects minimum h; A* selects minimum g + h. Which paths do they select next?

- **A.** Both select P, because its remaining estimate is smallest.
- **B.** Both select Q, because its cost so far is smallest.
- **C.** Greedy selects P; A* selects Q, whose total estimate is 6.
- **D.** Greedy selects P; A* ties P and R at a total estimate of 7.

**Answer:** C. Greedy selects P; A* selects Q, whose total estimate is 6.

Greedy compares h values 1, 4 and 3, so it selects P. A* compares f = g + h values 7, 6 and 7, so it selects Q. A tie between P and R does not matter because Q has a lower score than both.

**Misconception:** Assuming minimum remaining estimate or minimum cost so far alone determines the A* choice, or overlooking a lower-scoring candidate when two others tie.

**Facilitation:** Ask students to write all three f scores before voting, then explain why the two global selection rules can disagree. Follow with the course-tree score table.

### L01-O01 · Optional · Optional / justify a relaxed bound

**Placement:** [After “Admissible means “never overestimate””](../04_Search_Part_2/index.html#/admissibility) · [Handout](../04_Search_Part_2/handout.html#chapter-admissibility)  
**Time:** 90 seconds, including debrief.

A robot moves horizontally or vertically on a grid, one unit per move, and must avoid obstacles. Which proposed heuristic is guaranteed admissible for every reachable state?

- **A.** The length of any legal route already found from that state to the goal.
- **B.** Manhattan distance plus 1, to compensate for possible obstacles.
- **C.** Twice Manhattan distance when the map contains many obstacles.
- **D.** Manhattan distance to the goal with the obstacles ignored.

**Answer:** D. Manhattan distance to the goal with the obstacles ignored.

Ignoring obstacles removes constraints while preserving the unit move costs, so the relaxed shortest path cannot cost more than the real shortest path. Its cost is Manhattan distance. A legal route supplies an upper bound, not necessarily a lower bound; adding 1 or multiplying by 2 can overestimate, including simple unobstructed cases.

**Misconception:** Confusing the cost of a feasible solution with an admissible lower bound, or assuming an obstacle correction is safe without proof.

**Facilitation:** Ask for the guarantee argument, not just the name Manhattan distance. Students can refute the other proposals with an unobstructed path or the goal itself.

### L01-O03 · Optional · Optional / test an edge condition

**Placement:** [After “Consistency: check how the estimate changes in one move”](../04_Search_Part_2/index.html#/consistency) · [Handout](../04_Search_Part_2/handout.html#chapter-consistency)  
**Time:** 90 seconds, including debrief.

An edge u→v costs 2. The heuristic values are h(u) = 5 and h(v) = 2; the current path to u has cost g = 3. After extending that path to v, how does its A* score f = g + h change, and is this edge consistent?

- **A.** f rises from 8 to 9; the edge is consistent because the step costs 2.
- **B.** f falls from 8 to 7; the edge is consistent because its cost is positive.
- **C.** f stays at 8; the increase in g always exactly cancels the change in h.
- **D.** f falls from 8 to 7; the edge is inconsistent because 5 > 2 + 2.

**Answer:** D. f falls from 8 to 7; the edge is inconsistent because 5 > 2 + 2.

Before the edge, f = 3 + 5 = 8. After paying the edge cost, g = 5 and f = 5 + 2 = 7. Consistency would require h(u) ≤ cost(u,v) + h(v), but 5 > 4. The falling score exposes the inconsistency; positive edge costs alone do not establish the condition.

**Misconception:** Assuming f always increases because g increases, or confusing positive edge costs with consistency of the heuristic.

**Facilitation:** Compute the new g before adding the new h. Then check the edge inequality separately and connect the two results to the monotonicity explanation.

### L01-C07 · Core · Check / reopen and propagate

**Placement:** [After “Same state, cheaper route: update the record”](../04_Search_Part_2/index.html#/graph-cautions) · [Handout](../04_Search_Part_2/handout.html#chapter-graph-cautions)  
**Time:** 120 seconds, including debrief.

Graph A* has expanded X at cost g = 6 and found X→G with cost 3. Later it finds a route to X at g = 4. Its heuristic is admissible but inconsistent; G is the goal. Which action preserves the cheaper route through X?

- **A.** Keep X closed: an admissible heuristic makes its first expansion final.
- **B.** Update X to g = 4, but do not revisit its outgoing edge; keep G at cost 9.
- **C.** Reopen X at g = 4, but keep G at cost 9 because a goal was already discovered.
- **D.** Update X’s cost and parent, reopen it, and propagate the improvement to G at cost 7.

**Answer:** D. Update X’s cost and parent, reopen it, and propagate the improvement to G at cost 7.

The earlier route via X costs 6 + 3 = 9. The improvement gives 4 + 3 = 7. With an inconsistent admissible heuristic, an expanded state may later receive a better g. Updating only its record without reprocessing outgoing edges can leave descendant costs stale. Update the parent and cost, reopen X, and propagate the improvement.

**Misconception:** Treating admissibility as permission to close states permanently, or recording a cheaper arrival without propagating it.

**Facilitation:** Ask students to distinguish recording an improvement from propagating it. Relate their answer to the preceding reopening trace, keeping the toy numbers separate from that trace.

### L01-C08 · Core · Prediction / lower bounds and equality

**Placement:** [Before “Branch-and-bound · watch the incumbent improve”](../04_Search_Part_2/index.html#/branch-bound-lab) · [Handout](../04_Search_Part_2/handout.html#chapter-branch-bound-lab)  
**Time:** 120 seconds, including debrief.

Branch-and-bound already holds a complete route costing 6. Waiting path P has g = 4, h = 3; Q has g = 2, h = 4. The estimates are admissible and costs nonnegative. If the aim is to return one cheapest route, which paths may be pruned?

- **A.** Only P: a lower bound equal to 6 must always be explored.
- **B.** Only Q: its remaining estimate is larger than P’s.
- **C.** Both P and Q: neither lower bound is below 6, and the saved route is retained.
- **D.** Neither: their costs so far are below 6, so both must be completed.

**Answer:** C. Both P and Q: neither lower bound is below 6, and the saved route is retained.

The lower bounds are f(P) = 7 and f(Q) = 6. Neither can improve the saved cost-6 solution, so both may be pruned when only one optimum is needed. Equality can exclude an alternative equal-cost route; this is safe because the incumbent route is already saved. A threshold of 6 without a saved route would be a different situation.

**Misconception:** Pruning on g or h alone, or assuming an equal lower bound must be explored even when one incumbent solution suffices.

**Facilitation:** Have students compute both lower bounds and identify the saved route as the evidence supporting equality pruning. Revisit the distinction between a strict cutoff and a saved incumbent after the lab.

### L01-C09 · Core · Exit / explain a guarantee

**Placement:** [After “Search is controlled exploration”](../04_Search_Part_2/index.html#/summary) · [Handout](../04_Search_Part_2/handout.html#chapter-summary)  
**Time:** 120 seconds, including debrief.

A graph A* search uses an admissible but inconsistent heuristic and never reopens expanded states. Can its first selected goal be suboptimal? Explain using the reopening example, where cost 6 improves to 5, and state the repair.


**Answer:** Suggested rubric (no automatic answer key)

Suggested rubric: yes. An admissible heuristic keeps path estimates optimistic, but an inconsistent heuristic can let a cheaper route to an expanded state arrive later. If that route is discarded, the frontier loses the prefix needed for the optimality argument. In the demo, reopening X at g = 2 improves the goal cost from 6 to 5. Keep best costs and parents, reopen improved states, and propagate improvements; test goals on selection under the stated cost/termination conditions.

**Misconception:** Believing admissibility alone guarantees optimality for every graph-search implementation, regardless of duplicate handling.

**Facilitation:** Accept two or three sentences that connect the frontier argument to the concrete reopening trace. Keep the response ungraded; use it to diagnose whether students distinguish heuristic properties from implementation rules.

## 05 · Constraint satisfaction · Part 1

4 core + 2 optional. Core budget: approximately 7 minutes.

[Core import](imports/05_Constraints_Part_1.xlsx) · [Optional import](imports/optional/05_Constraints_Part_1_optional.xlsx)

### L02-C01 · Core · Check / partial assignment and scope

**Placement:** [Before “The running CSP has exactly two solutions”](../05_Constraints_Part_1/index.html#/definition) · [Handout](../05_Constraints_Part_1/handout.html#chapter-definition)  
**Time:** 90 seconds, including debrief.

A, B and C each have domain {1,2,3}. The rules are A < B and B ≠ C. Only A = 2 is assigned. Which statement about this partial assignment is correct?

- **A.** It already violates A < B, because B has no assigned value.
- **B.** It is a solution, because no rule has been violated yet.
- **C.** Neither rule is evaluable yet; one possible completion is B = 3, C = 1.
- **D.** Both rules are satisfied, because each has at least one possible supporting pair.

**Answer:** C. Neither rule is evaluable yet; one possible completion is B = 3, C = 1.

Neither rule has its whole scope assigned: A < B still needs B, and B ≠ C needs B and C. Pending is different from false or true. The total assignment (A,B,C) = (2,3,1) satisfies both rules, so this partial assignment can be extended to a solution.

**Misconception:** Confusing a rule that is not yet evaluable with a failed or satisfied rule, and confusing a partial context with a solution.

**Facilitation:** Ask students to name the missing variables in each scope before voting. Then ask for a second valid completion.

### L02-C02 · Core · Prediction / trace a pruned branch

**Placement:** [Before “Follow one branch, then watch DFS undo it”](../05_Constraints_Part_1/index.html#/dfs-lab) · [Handout](../05_Constraints_Part_1/handout.html#chapter-dfs-lab)  
**Time:** 90 seconds, including debrief.

X₁, X₂ and X₃ each have domain {0,1,2}. The rules are X₁ < 2, X₂ > 0 and X₃ < X₁. DFS assigns X₁ first and tries X₁ = 2. What can it prune immediately, without propagation?

- **A.** All 9 completions of this branch: X₁ < 2 is already false.
- **B.** Only the 3 completions with X₂ = 0: X₃ is still unassigned.
- **C.** All 27 assignments: a false unary rule makes the whole CSP impossible.
- **D.** Nothing yet: every rule must wait until all three variables are assigned.

**Answer:** A. All 9 completions of this branch: X₁ < 2 is already false.

X₁ < 2 has scope {X₁}, so it is evaluable and false as soon as X₁ = 2. The 3 × 3 = 9 choices for X₂ and X₃ cannot repair that fixed value. Reject this branch, not the entire CSP: other values of X₁ remain to try.

**Misconception:** Waiting for a total assignment before checking a unary rule, or confusing one rejected branch with global unsatisfiability.

**Facilitation:** Have students identify the failed scope and count the skipped leaves. Compare the branch with X₁ = 0, where plain DFS needs a later X₃ choice to expose the conflict.

### L02-O01 · Optional · Optional / justify value ordering

**Placement:** [After “Choose the next decision to reduce wasted work”](../05_Constraints_Part_1/index.html#/ordering) · [Handout](../05_Constraints_Part_1/handout.html#chapter-ordering)  
**Time:** 90 seconds, including debrief.

We have already selected variable A. The only rule is A ≠ B, with dom(A) = {1,2} and dom(B) = {1,3}. Which value should least-constraining-value ordering try first, and why?

- **A.** A = 1: it uses the smaller value and therefore removes fewer choices.
- **B.** A = 2: both values of B remain available, whereas A = 1 removes B = 1.
- **C.** A = 1: leaving B only one value is the aim of least-constraining-value ordering.
- **D.** Either value: A has two choices, so both must affect B equally.

**Answer:** B. A = 2: both values of B remain available, whereas A = 1 removes B = 1.

Choosing A = 2 conflicts with neither 1 nor 3, leaving two choices for B. Choosing A = 1 leaves only B = 3. LCV orders values to preserve options for other variables. MRV is a separate decision about which variable to select; A was already selected here.

**Misconception:** Confusing variable ordering with value ordering, choosing the smallest numeral, or reversing the least-constraining rule.

**Facilitation:** Ask students to write the remaining domain of B under each tentative choice. Explain why an exhaustive solver still tries the other value later if needed.

### L02-C03 · Core · Prediction / propagation to a fixed point

**Placement:** [Before “Watch domains shrink and checks return”](../05_Constraints_Part_1/index.html#/gac-lab) · [Handout](../05_Constraints_Part_1/handout.html#chapter-gac-lab)  
**Time:** 120 seconds, including debrief.

A, B and C each start with domain {1,2,3,4}; the rules are A < B and B < C. Repeatedly remove values with no support in a rule, until no domain changes. What remains?

- **A.** A = {1,2,3}, B = {2,3}, C = {2,3,4}.
- **B.** A = {1,2}, B = {2,3}, C = {3,4}.
- **C.** A = {1}, B = {2}, C = {3}: propagation chooses the smallest solution.
- **D.** A = {1,2,3}, B = {1,2,3,4}, C = {2,3,4}.

**Answer:** B. A = {1,2}, B = {2,3}, C = {3,4}.

A < B removes A = 4 and B = 1. B < C removes B = 4 and forces C ≥ 3 once B ≥ 2. Rechecking A < B then removes A = 3, which has lost B = 4 as its only support. The fixed point is A {1,2}, B {2,3}, C {3,4}; propagation retains supported alternatives rather than choosing one solution.

**Misconception:** Stopping after one pass, forgetting that a lost support can trigger another deletion, or treating filtering as value selection.

**Facilitation:** Collect predictions, then run the GAC lab and pause when B loses 4. Ask which earlier value has just lost its last support.

### L02-O02 · Optional · Optional / trace a lost support

**Placement:** [After “Deleting a partner can break an earlier check”](../05_Constraints_Part_1/index.html#/requeue) · [Handout](../05_Constraints_Part_1/handout.html#chapter-requeue)  
**Time:** 90 seconds, including debrief.

The rules are A < B and B < C. Currently A = {1,2,3}, B = {2,3,4}, C = {3,4}. Checking B < C removes B = 4. When A < B is rechecked, which value of A loses its last support?

- **A.** A = 1, because B = 1 is unavailable.
- **B.** A = 2, because B must use the same value as A.
- **C.** A = 3, because its only larger partner was B = 4.
- **D.** No value: A’s domain has not changed yet.

**Answer:** C. A = 3, because its only larger partner was B = 4.

A = 3 needs a B value strictly greater than 3. Its only support was B = 4, which has disappeared. A = 1 still has B = 2 or 3, and A = 2 still has B = 3. This is why a reduction in B requires checking related constraints again.

**Misconception:** Ignoring a support lost in another constraint, or replacing the strict inequality with equality.

**Facilitation:** Ask students to identify the exact supporting value before naming the affected arc. This makes the requeue rule concrete.

### L02-C04 · Core · Prediction / local support versus solution

**Placement:** [Before “A partner for each rule is not one shared solution”](../05_Constraints_Part_1/index.html#/consistent-unsat) · [Handout](../05_Constraints_Part_1/handout.html#chapter-consistent-unsat)  
**Time:** 120 seconds, including debrief.

A, B and C each have domain {1,2}. The three separate binary rules are A = B, B = C and A ≠ C. What happens if we enforce arc consistency on each rule?

- **A.** All domains become empty: arc consistency combines the two equalities into A = C.
- **B.** A = 1 is removed, but A = 2 remains as a solution.
- **C.** All values remain supported in each rule, although no total assignment satisfies all three.
- **D.** All values remain, which proves that a solution exists.

**Answer:** C. All values remain supported in each rule, although no total assignment satisfies all three.

In either equality, a value is supported by the same value at the other variable. In A ≠ C, it is supported by the other value. No individual rule removes anything. Globally the equalities imply A = C, contradicting A ≠ C. Separate local supports need not fit into one common solution.

**Misconception:** Assuming local supports can always be combined into a global solution, or attributing arbitrary logical inference to ordinary arc consistency.

**Facilitation:** Ask students to give A = 1 a support in each adjacent rule, then explain why the supporting choices cannot satisfy the whole network together.

## 06 · Constraint satisfaction · Part 2

4 core + 1 optional. Core budget: approximately 6.5 minutes.

[Core import](imports/06_Constraints_Part_2.xlsx) · [Optional import](imports/optional/06_Constraints_Part_2_optional.xlsx)

### L02-C05 · Core · Prediction / independent split branches

**Placement:** [Before “Turn the remaining choices into a search tree”](../06_Constraints_Part_2/index.html#/split-lab) · [Handout](../06_Constraints_Part_2/handout.html#chapter-split-lab)  
**Time:** 90 seconds, including debrief.

At a propagation fixed point, dom(X) = {1,2,3,4}. We split into X ∈ {1,2} and X ∈ {3,4}. Propagation makes Y’s domain empty in the first branch. To find every solution, what should happen next?

- **A.** Reject the first branch; propagate the second using its own copy of the parent domains.
- **B.** Reject the whole CSP: an empty domain in either branch proves both impossible.
- **C.** Explore the second branch, carrying over Y’s empty domain from the first.
- **D.** Restore X to {1,2,3,4} in the second branch so that no value is missed.

**Answer:** A. Reject the first branch; propagate the second using its own copy of the parent domains.

An empty domain proves only that the current branch has no solution. The disjoint branches cover the parent domain, so the second must still be searched. Each starts with its own copy of the parent domains; reductions caused by X ∈ {1,2} must not leak into the X ∈ {3,4} branch.

**Misconception:** Treating a failed branch as a global proof, sharing mutable domain reductions between siblings, or undoing the partition.

**Facilitation:** Draw the parent and two branches. Cross out only the first and ask students which domains the second should inherit.

### L02-C06 · Core · Check / score the whole candidate

**Placement:** [After “Local search starts complete and repairs errors”](../06_Constraints_Part_2/index.html#/local-intro) · [Handout](../06_Constraints_Part_2/handout.html#chapter-local-intro)  
**Time:** 90 seconds, including debrief.

Three exams A, B and C use slots {1,2}. The only clash rules are A ≠ B and B ≠ C. Local search starts at (A,B,C) = (1,1,2) and changes only B to 2. How does the number of violated rules change?

- **A.** It falls from 1 to 0: the clash between A and B disappears.
- **B.** It stays at 1: the clash moves from A–B to B–C.
- **C.** It rises from 1 to 2: both rules are now violated.
- **D.** The move is forbidden: local search cannot visit an assignment with a clash.

**Answer:** B. It stays at 1: the clash moves from A–B to B–C.

Initially A = B violates the first rule, while B ≠ C satisfies the second. After B changes to 2, A ≠ B holds but B = C violates the second. Both candidates are total and domain-valid, with one violated rule each. Repairing one constraint does not necessarily improve the overall score.

**Misconception:** Counting only the repaired constraint instead of all affected constraints, or applying conflict-free partial-search rules to local search.

**Facilitation:** Ask students to check both rules before and after the move. Use the unchanged count to introduce the plateau idea later in the lecture.

### L02-C07 · Core · Prediction / apply annealing acceptance

**Placement:** [Before “Keep the move fixed and change its temperature”](../06_Constraints_Part_2/index.html#/anneal-lab) · [Handout](../06_Constraints_Part_2/handout.html#chapter-anneal-lab)  
**Time:** 90 seconds, including debrief.

An annealing move raises the conflict count from 1 to 3. For this move, acceptance probability is 0.61 at T = 4 and 0.02 at T = 0.5. Accept when a random draw u is below that probability. Using u = 0.40, what happens?

- **A.** Accept at both temperatures, because every proposed move is allowed.
- **B.** Reject at both temperatures, because the conflict count increases.
- **C.** Accept only at T = 0.5: cooling makes uphill moves easier.
- **D.** Accept at T = 4; reject at T = 0.5. Cooling makes this uphill move less likely.

**Answer:** D. Accept at T = 4; reject at T = 0.5. Cooling makes this uphill move less likely.

The increase is Δh = 3 − 1 = 2. The rule p = exp(−Δh/T) gives approximately 0.61 and 0.02. Since 0.40 < 0.61 but 0.40 is not below 0.02, the hot run accepts and the cold run rejects. Higher temperature makes temporary deterioration easier to accept; acceptance does not guarantee eventual success.

**Misconception:** Treating a worse move as automatically accepted or rejected, reversing the effect of temperature, or comparing the random draw in the wrong direction.

**Facilitation:** Have students compare u with each probability before opening the lab. Use the same proposed move and draw in both runs to isolate the effect of temperature.

### L02-O03 · Optional · Optional / escape a plateau

**Placement:** [After “Cooling: explore first, then become more selective”](../06_Constraints_Part_2/index.html#/cooling) · [Handout](../06_Constraints_Part_2/handout.html#chapter-cooling)  
**Time:** 90 seconds, including debrief.

A local-search candidate has 1 conflict. Every one-variable neighbor has at least 1. One neighbor also has 1 conflict, and from it a move reaches 0. Which conclusion follows for strict improvement, which accepts only lower scores?

- **A.** Strict improvement takes the equal-score move, then reaches 0.
- **B.** Strict improvement stops here; allowing the equal-score move could reach a solution in two steps.
- **C.** The current candidate is globally optimal because no immediate move improves it.
- **D.** A restart is guaranteed to reach the zero-conflict candidate on its next move.

**Answer:** B. Strict improvement stops here; allowing the equal-score move could reach a solution in two steps.

No neighbor has a lower score, so strict improvement cannot move. The stated equal-score step crosses a plateau and exposes an improving move. A sideways policy could use that route; a restart supplies another attempt but does not guarantee it. A local stopping condition is not a global impossibility proof.

**Misconception:** Confusing strict improvement with sideways moves, or interpreting a locally stuck candidate as a global optimum or proof of unsatisfiability.

**Facilitation:** Sketch three candidates labelled 1 → 1 → 0. Ask which edge strict improvement refuses and what policy change would allow it.

### L02-C08 · Core · Exit / compare evidence from two solvers

**Placement:** [After “Build systematically—or repair a candidate”](../06_Constraints_Part_2/index.html#/summary) · [Handout](../06_Constraints_Part_2/handout.html#chapter-summary)  
**Time:** 120 seconds, including debrief.

Solver A exhaustively explores all branches of a finite CSP using sound pruning and finds no solution. Solver B makes 10,000 local-search moves, with restarts, and finds no solution. Which can conclude that the CSP is unsatisfiable, and why? Answer in two sentences.


**Answer:** Suggested rubric (no automatic answer key)

Suggested rubric: A can conclude unsatisfiability because exhaustive coverage with sound pruning rules out every possible solution. B cannot: a finite unsuccessful local search, even with restarts, may miss an existing solution. A single fully checked solution from either solver would instead prove satisfiability.

**Misconception:** Confusing a large search budget or repeated failure with exhaustive coverage and an impossibility proof.

**Facilitation:** Keep this response ungraded. Look for an explicit link between coverage and proof, rather than merely the names of the two methods.

## 07 · Introduction to machine learning · Part 1

4 core + 1 optional. Core budget: approximately 6.5 minutes.

[Core import](imports/07_Intro_ML_Part_1.xlsx) · [Optional import](imports/optional/07_Intro_ML_Part_1_optional.xlsx)

### L03-C01 · Core · Opening / distinguish stages

**Placement:** [Before “Learning a rule and using it are different steps”](../07_Intro_ML_Part_1/index.html#/training-inference) · [Handout](../07_Intro_ML_Part_1/handout.html#chapter-training-inference)  
**Time:** 90 seconds, including debrief.

A crop model predicts a new field’s yield without changing its parameters. Later, an optimizer updates those parameters using the measured yield. How should we describe these two stages?

- **A.** Both are inference because the model family stays unchanged.
- **B.** Both are training because both stages use data.
- **C.** The prediction is training; the later parameter update is inference.
- **D.** The fixed-model prediction is inference; the parameter update is training.

**Answer:** D. The fixed-model prediction is inference; the parameter update is training.

Inference applies the current fitted function. Training uses a learning signal to change its parameters. Keeping the model family fixed does not prevent its parameters from being learned.

**Misconception:** Confusing parameter updates with applying a model, or treating a fixed model family as a model that cannot learn.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-C02 · Core · Check / interpret the target

**Placement:** [After “The target’s meaning decides the task”](../07_Intro_ML_Part_1/index.html#/regression-classification) · [Handout](../07_Intro_ML_Part_1/handout.html#chapter-regression-classification)  
**Time:** 90 seconds, including debrief.

One dataset records plant species as codes {0,1,2}; another records crop yield in kg. Both targets are numbers. Which task choice follows from what those targets mean?

- **A.** Regression for both, because both targets are stored as numbers.
- **B.** Classification for species; regression for yield.
- **C.** Regression for species; classification for yield, because yield was measured.
- **D.** Classification for both, because each training example has a known target.

**Answer:** B. Classification for species; regression for yield.

Species codes name categories: their arithmetic differences do not measure how much species differ. Yield in kg is a quantitative magnitude. Target meaning, rather than its numerical storage format, distinguishes these tasks.

**Misconception:** Treating numerical category IDs as quantitative outcomes, or confusing known targets with classification.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-C03 · Core · Prediction / distinguish target from guess

**Placement:** [Before “Build a self-supervised training pair”](../07_Intro_ML_Part_1/index.html#/mask-lab) · [Handout](../07_Intro_ML_Part_1/handout.html#chapter-mask-lab)  
**Time:** 90 seconds, including debrief.

The recorded sentence is “The crop needs water”. We hide “water”; a model predicts the plausible word “sunlight”. Which statement about this self-supervised training pair is correct?

- **A.** “Water” is the target; a plausible alternative can still disagree with this recorded target.
- **B.** “Sunlight” becomes the target because the model predicted it.
- **C.** Any plausible word automatically counts as the recorded correct target.
- **D.** A person must annotate a new target because the original word was hidden.

**Answer:** A. “Water” is the target; a plausible alternative can still disagree with this recorded target.

Masking constructs the visible input, while the original recorded token supplies the target. Plausibility does not change which token occurred in that example. No extra manual task annotation is required.

**Misconception:** Equating a plausible generated continuation with the recorded training target, or assuming self-supervision has no targets.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-O01 · Optional · Optional / separate two learning issues

**Placement:** [After “The same task can arrive in different-looking data”](../07_Intro_ML_Part_1/index.html#/domain-shift) · [Handout](../07_Intro_ML_Part_1/handout.html#chapter-domain-shift)  
**Time:** 120 seconds, including debrief.

A system learns from labeled scans at hospital A and unlabeled scans at hospital B. B uses a different scanner. Which interpretation is justified?

- **A.** Using both pools can be semi-supervised learning, while the scanner difference introduces domain shift.
- **B.** Semi-supervised learning guarantees that both hospitals have the same input distribution.
- **C.** A scanner difference by itself proves the training labels are noisy.
- **D.** Adding unlabeled B scans automatically corrects every scanner-related performance difference.

**Answer:** A. Using both pools can be semi-supervised learning, while the scanner difference introduces domain shift.

Semi-supervision describes how labeled and unlabeled examples are used. Domain shift describes a difference between training/deployment distributions. They can coexist. A different scanner does not itself establish label errors, and adaptation still needs appropriate assumptions and evaluation.

**Misconception:** Conflating supervision quality with distribution change, or assuming extra unlabeled data automatically fixes it.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-C04 · Core · Prediction / reason about uncertainty

**Placement:** [Before “Explore or exploit? Try three uncertain actions”](../07_Intro_ML_Part_1/index.html#/bandit-lab) · [Handout](../07_Intro_ML_Part_1/handout.html#chapter-bandit-lab)  
**Time:** 120 seconds, including debrief.

A bandit arm A rewarded 6 of 10 pulls, B rewarded 1 of 2, and C rewarded 0 of 1. Rewards are noisy. A rule now always picks A and never samples the other arms. What can go wrong?

- **A.** The 6/10 rate establishes A’s true reward probability exactly, so no better arm can be missed.
- **B.** Early noisy results may hide a better arm; occasionally sampling other arms can reveal it.
- **C.** C’s one zero reward proves that it cannot be the best arm.
- **D.** Trying B instead guarantees a larger reward on the very next pull.

**Answer:** B. Early noisy results may hide a better arm; occasionally sampling other arms can reveal it.

A has the highest observed rate, but finite noisy samples do not establish the arms’ true probabilities. Exploiting A forever may leave a better option poorly measured. Exploration gathers information and can cost immediate reward; it does not guarantee a better next outcome.

**Misconception:** Treating small-sample estimates as known true rewards, or expecting exploration to guarantee immediate improvement.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

## 08 · Introduction to machine learning · Part 2

3 core + 2 optional. Core budget: approximately 6 minutes.

[Core import](imports/08_Intro_ML_Part_2.xlsx) · [Optional import](imports/optional/08_Intro_ML_Part_2_optional.xlsx)

### L03-C05 · Core · Check / construct a dataset

**Placement:** [After “A design matrix stores input rows; a vector stores targets”](../08_Intro_ML_Part_2/index.html#/matrix) · [Handout](../08_Intro_ML_Part_2/handout.html#chapter-matrix)  
**Time:** 90 seconds, including debrief.

60 field trials record fertilizer and soil moisture to predict yield. A trial ID is kept only for lookup. With one row per trial, which input/target representation is correct?

- **A.** X has shape 60×3 because the lookup ID must also be a predictor; Y has 60 entries.
- **B.** X has shape 60×2 for the two predictors; Y has the 60 measured yields.
- **C.** X has shape 2×60 and Y has two entries, one per predictor.
- **D.** X has shape 60×3 including measured yield; Y repeats that same yield column.

**Answer:** B. X has shape 60×2 for the two predictors; Y has the 60 measured yields.

n=60 is the number of observations and m=2 is the number of predictors. The design matrix X has n rows and m columns. Y contains one outcome per row. A lookup ID is not automatically a predictor, and the unknown yield must not be included as its own input.

**Misconception:** Counting targets or administrative IDs as predictors, or transposing observations and features.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-O02 · Optional · Optional / distinguish θ from Θ

**Placement:** [After “A hypothesis space contains the allowed choices”](../08_Intro_ML_Part_2/index.html#/hypothesis-space) · [Handout](../08_Intro_ML_Part_2/handout.html#chapter-hypothesis-space)  
**Time:** 90 seconds, including debrief.

We choose the family fθ(x)=ax²+bx+c, then fitting changes θ from (1,0,0) to (2,−1,0.5). What changed?

- **A.** The family changed from quadratic to cubic.
- **B.** The polynomial degree was learned, but the coefficients stayed fixed.
- **C.** A new parameter space was required because a coefficient became negative.
- **D.** The parameter setting changed within the same Θ=ℝ³; allowing a different degree would change the family.

**Answer:** D. The parameter setting changed within the same Θ=ℝ³; allowing a different degree would change the family.

The family fixes the functional form and Θ describes its permitted coefficient settings. Both triples lie in ℝ³ and select functions from the same family. Choosing a different maximum polynomial degree is a model-family or hyperparameter choice rather than this coefficient update.

**Misconception:** Confusing one fitted parameter setting with the entire hypothesis space or the chosen model family.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-C06 · Core · Prediction / detect evaluation leakage

**Placement:** [Before “Data leakage lets evaluation information enter preparation”](../08_Intro_ML_Part_2/index.html#/leakage) · [Handout](../08_Intro_ML_Part_2/handout.html#chapter-leakage)  
**Time:** 120 seconds, including debrief.

An engineer computes a feature mean from all 1,000 rows, uses it to scale the inputs, and only then splits into training and test sets. Test targets never enter fitting. Is the final test independent of model preparation?

- **A.** Yes: preprocessing cannot leak information unless it uses test targets.
- **B.** Yes: a random split makes every earlier preparation step independent.
- **C.** Yes, provided the best model is also selected using the test score.
- **D.** No: test inputs influenced learned preprocessing; fit that preprocessing on training data only.

**Answer:** D. No: test inputs influenced learned preprocessing; fit that preprocessing on training data only.

The preprocessing mean is learned from data. Computing it before splitting lets held-out inputs influence preparation, even without using their targets. Split first, fit preprocessing and model parameters on training data, use validation for choices, and reserve the final test for assessment.

**Misconception:** Believing leakage requires target labels, or that a later random split undoes earlier information sharing.

**Facilitation:** Ask students to commit to a choice, explain the relevant evidence, and compare a plausible distractor before revealing the answer.

### L03-O03 · Optional · Optional / design a realistic evaluation

**Placement:** [After “Data leakage lets evaluation information enter preparation”](../08_Intro_ML_Part_2/index.html#/leakage) · [Handout](../08_Intro_ML_Part_2/handout.html#chapter-leakage)  
**Time:** 120 seconds, including debrief.

A yield model is trained on fields A–D using data from 2021–2023. We want to predict yields in 2024 for new fields. Which test set best checks this?

- **A.** 2024 records from fields A–D.
- **B.** 2024 records from different fields, E–H.
- **C.** 2021–2023 records from different fields, E–H.
- **D.** Unused 2021–2023 records from fields A–D, selected at random.

**Answer:** B. 2024 records from different fields, E–H.

B checks both intended changes: 2024 is later than the training years, and fields E–H do not occur in training. A checks a later year on familiar fields. C checks new fields in the same years. D checks unused records from familiar fields and years. None of A, C or D checks both requirements.

**Misconception:** Testing only a new time period or only new field identities, rather than matching both aspects of the intended use.

**Facilitation:** Ask what each option tests: later time, unseen fields, both, or neither. Then connect the test split to the intended prediction task.

### L03-C07 · Core · Exit / justify model selection and evaluation

**Placement:** [After “A complete prediction problem follows this chain”](../08_Intro_ML_Part_2/index.html#/summary) · [Handout](../08_Intro_ML_Part_2/handout.html#chapter-summary)  
**Time:** 150 seconds, including debrief.

Two polynomial models have training/validation errors: degree 2 = (0.08, 0.10), degree 9 = (0.01, 0.35). Choose a model for new fields, justify your choice, and say which data should provide the final performance estimate.


**Answer:** Suggested rubric (no automatic answer key)

Suggested rubric: prefer degree 2 because its validation error is lower despite a worse training fit. Degree 9’s low training error does not establish better generalization. Once all choices are fixed, use an untouched test set representative of the intended new fields to estimate final performance.

**Misconception:** Selecting only by training error, or reusing the validation results that guided model choice as an untouched final test.

**Facilitation:** Ask for a short justification that separates training fit, validation-based choice and final testing.

## 09 · Regression · Part 1

5 core + 1 optional. Core budget: approximately 10 minutes.

[Core import](imports/09_Regression_Part_1.xlsx) · [Optional import](imports/optional/09_Regression_Part_1_optional.xlsx)

### L04-O01 · Optional · Reasoning / rescale an input

**Placement:** [After “Make the approximation explicit: add a random error”](../09_Regression_Part_1/index.html#/line) · [Handout](../09_Regression_Part_1/handout.html#chapter-line)  
**Time:** 120 seconds, including debrief.

A toy model predicts yield = 2 + 3x, where x is fertilizer in kilograms. We express the same input as z = 1000x grams. Which model gives exactly the same predictions?

- **A.** Yield = 2000 + 3000z.
- **B.** Yield = 2 + 3000z.
- **C.** Yield = 0.002 + 3z.
- **D.** Yield = 2 + 0.003z.

**Answer:** D. Yield = 2 + 0.003z.

Substitute x = z/1000: 2 + 3(z/1000) = 2 + 0.003z. Rescaling an input changes the numerical slope and its units, while the response predictions and intercept stay the same.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C01 · Core · Reasoning / residual cancellation

**Placement:** [After “Least squares adds the squared vertical gaps”](../09_Regression_Part_1/index.html#/rss) · [Handout](../09_Regression_Part_1/handout.html#chapter-rss)  
**Time:** 120 seconds, including debrief.

Two observed responses are 2 and 4; a line predicts 3 for both. Residual = observed minus predicted. What does the zero sum of residuals tell us?

- **A.** The fit is exact because its positive and negative errors sum to zero.
- **B.** The residual sum is zero, so RSS must also be zero.
- **C.** The residuals cancel, but RSS = 2: neither prediction is exact.
- **D.** The model overpredicts both cases, with RSS = 4.

**Answer:** C. The residuals cancel, but RSS = 2: neither prediction is exact.

Residuals are −1 and +1. Their sum is zero, but their squared sum is 1 + 1 = 2. Signed cancellation is not an exact fit.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C02 · Core · Reasoning / compare squared losses

**Placement:** [Before “Compare a candidate line with the exact OLS fit”](../09_Regression_Part_1/index.html#/fit-lab) · [Handout](../09_Regression_Part_1/handout.html#chapter-fit-lab)  
**Time:** 120 seconds, including debrief.

On the same three training cases, line A has residuals (0, 0, 3), and line B has (2, 2, 0). Which line does ordinary least squares prefer?

- **A.** Line B: its RSS is 8, compared with 9 for line A.
- **B.** Line A: it predicts two of the three cases exactly.
- **C.** Line A: its signed residual sum is smaller.
- **D.** They tie because both have a residual equal to zero.

**Answer:** A. Line B: its RSS is 8, compared with 9 for line A.

OLS compares the total squared residuals: A gives 0 + 0 + 9 = 9; B gives 4 + 4 + 0 = 8. More exact individual predictions need not mean a smaller total loss.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C03 · Core · Reasoning / interpret a negative held-out score

**Placement:** [After “R²: compare the model with a mean-only baseline”](../09_Regression_Part_1/index.html#/r2) · [Handout](../09_Regression_Part_1/handout.html#chapter-r2)  
**Time:** 120 seconds, including debrief.

On held-out data, a model has RSS = 50 and the mean-response baseline has TSS = 40. Using R² = 1 − RSS/TSS, which interpretation is correct?

- **A.** R² = −0.25: the model is worse than that baseline on these data.
- **B.** R² = 0.25: the model explains one quarter of the variation.
- **C.** A negative value proves that the regression code is incorrect.
- **D.** R² is undefined whenever RSS is greater than TSS.

**Answer:** A. R² = −0.25: the model is worse than that baseline on these data.

1 − 50/40 = −0.25. Held-out predictions can have greater squared error than the held-out mean baseline. TSS is positive here, so the ratio is defined.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C04 · Core · Reasoning / linearity in coefficients

**Placement:** [After “Why a polynomial is still linear in its coefficients”](../09_Regression_Part_1/index.html#/polynomial) · [Handout](../09_Regression_Part_1/handout.html#chapter-polynomial)  
**Time:** 120 seconds, including debrief.

Consider ŷ = β₀ + β₁x + β₂x². The inputs are known and only the three β coefficients are fitted. Why can this use ordinary linear least squares?

- **A.** Because every quadratic curve is also a straight line in x.
- **B.** Because squaring x eliminates the need to estimate β₂.
- **C.** Because 1, x and x² are known features, each multiplied by one unknown coefficient.
- **D.** Because any function of x and β is linear once the data are recorded.

**Answer:** C. Because 1, x and x² are known features, each multiplied by one unknown coefficient.

Linearity concerns the unknown coefficients. The powers of x are known features, so the predictions can be written Xβ and fitted by linear least squares.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C05 · Core · Reasoning / model selection and evaluation

**Placement:** [Before “Overfitting: a flexible curve can follow training noise”](../09_Regression_Part_1/index.html#/overfit-lab) · [Handout](../09_Regression_Part_1/handout.html#chapter-overfit-lab)  
**Time:** 120 seconds, including debrief.

On the same split, degree 1 has training/validation RMSE (0.10, 0.12); degree 15 has (0.04, 0.30). What is the best next decision for prediction?

- **A.** Choose degree 15 because its training error is smaller.
- **B.** Choose degree 15 because more coefficients guarantee better generalization.
- **C.** Use the final test set repeatedly until one degree has the smallest score.
- **D.** Prefer degree 1 using validation evidence, then assess the fixed choice on an untouched test set.

**Answer:** D. Prefer degree 1 using validation evidence, then assess the fixed choice on an untouched test set.

The more flexible candidate improves training fit but worsens validation prediction. Validation supports degree 1 among these candidates; the final test set assesses the selected procedure.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

## 10 · Regression · Part 2

4 core + 2 optional. Core budget: approximately 8 minutes.

[Core import](imports/10_Regression_Part_2.xlsx) · [Optional import](imports/optional/10_Regression_Part_2_optional.xlsx)

### L04-C06 · Core · Reasoning / separate bias from variance

**Placement:** [After “See bias and variance at the same input”](../10_Regression_Part_2/index.html#/bias-lab) · [Handout](../10_Regression_Part_2/handout.html#chapter-bias-lab)  
**Time:** 120 seconds, including debrief.

At one fixed input, the true mean is 2. Across repeated training samples a method predicts 1 or 3 equally often. Which description is correct?

- **A.** Zero bias and zero variance: averaging to 2 makes every fit correct.
- **B.** Zero bias but nonzero variance: the mean prediction is right, while individual fits move.
- **C.** Nonzero bias but zero variance: each fitted prediction differs from 2.
- **D.** Both bias and variance are zero once fresh response noise is removed.

**Answer:** B. Zero bias but nonzero variance: the mean prediction is right, while individual fits move.

The average prediction is 2, so bias is zero. Predictions differ from their mean by ±1, giving variance 1. The method can be unbiased without each fitted prediction being exact.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C07 · Core · Reasoning / interpret a null probability

**Placement:** [After “Follow one complete test: fit, estimate uncertainty, compare”](../10_Regression_Part_2/index.html#/uncertainty-lab) · [Handout](../10_Regression_Part_2/handout.html#chapter-uncertainty-lab)  
**Time:** 120 seconds, including debrief.

An observational regression gives a two-sided slope p-value of 0.03. Which statement matches what that number means?

- **A.** There is a 3% probability that the true slope is zero.
- **B.** If the zero-slope null and assumptions held, statistics at least this extreme would occur with probability 3%.
- **C.** There is a 97% probability that changing the predictor causes a change in the response.
- **D.** The slope must be large enough to matter in practice because 0.03 is below 0.05.

**Answer:** B. If the zero-slope null and assumptions held, statistics at least this extreme would occur with probability 3%.

The p-value is a tail probability conditional on the null model and its assumptions. It is neither a posterior null probability nor a measure of effect size or causal evidence.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-O02 · Optional · Reasoning / compare interval evidence

**Placement:** [After “A confidence interval adds an uncertainty margin to the slope”](../10_Regression_Part_2/index.html#/interval) · [Handout](../10_Regression_Part_2/handout.html#chapter-interval)  
**Time:** 120 seconds, including debrief.

Two studies report 95% slope intervals A: [0.2, 0.6] and B: [−0.1, 0.9], both centered at 0.4. Under the classical model, which interpretation is justified?

- **A.** B estimates a larger slope because its upper limit is higher.
- **B.** A proves causation because its interval excludes zero.
- **C.** A is more precise and excludes zero; B is less precise and does not rule out a zero slope.
- **D.** The true slope has a 95% probability of being exactly 0.4 in each study.

**Answer:** C. A is more precise and excludes zero; B is less precise and does not rule out a zero slope.

Both point estimates are 0.4. A has a narrower interval and excludes zero, unlike B. A coefficient interval describes precision under assumptions and is not a causal claim or a posterior probability about a fixed parameter.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-O03 · Optional · Reasoning / recognize dependent features

**Placement:** [After “Several predictors, one response: fit their coefficients together”](../10_Regression_Part_2/index.html#/multiple) · [Handout](../10_Regression_Part_2/handout.html#chapter-multiple)  
**Time:** 120 seconds, including debrief.

A price model includes an intercept, area in m², and the same area in cm² (= 10,000 × area in m²). What happens to ordinary least-squares coefficients?

- **A.** They need not be unique because the area columns are dependent; a least-squares fit still exists.
- **B.** No least-squares solution can exist because XᵀX is singular.
- **C.** The added area column guarantees strictly smaller training RSS.
- **D.** Changing the area unit creates an independent new predictor.

**Answer:** A. They need not be unique because the area columns are dependent; a least-squares fit still exists.

One area column is an exact multiple of the other, so the design lacks full column rank. Coefficients are not uniquely identified, but least-squares solutions and unique fitted training values still exist.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C08 · Core · Reasoning / interpret adjustment

**Placement:** [After “Try the same data with and without temperature”](../10_Regression_Part_2/index.html#/adjustment-lab) · [Handout](../10_Regression_Part_2/handout.html#chapter-adjustment-lab)  
**Time:** 120 seconds, including debrief.

An ice-cream coefficient is positive with p = 0.001. After adding temperature, it is smaller with p = 0.40. What may we conclude?

- **A.** The conditional association is weaker; a shared-temperature explanation is plausible, but causality is not settled.
- **B.** The new p-value proves that ice cream has exactly zero causal effect.
- **C.** The original significant coefficient proves a direct causal effect despite the adjustment.
- **D.** The coefficient must stay unchanged when a correlated predictor is added.

**Answer:** A. The conditional association is weaker; a shared-temperature explanation is plausible, but causality is not settled.

The adjusted coefficient compares sales while holding temperature fixed, a different comparison. The change is compatible with confounding; lack of significance does not prove a zero effect or validate the causal mechanism.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Choose an answer, justify it using the stated numbers or definition, and explain why one plausible alternative fails.

### L04-C09 · Core · Reasoning / connect fit, evaluation and causality

**Placement:** [After “Fit carefully. Evaluate separately. Interpret precisely.”](../10_Regression_Part_2/index.html#/summary) · [Handout](../10_Regression_Part_2/handout.html#chapter-summary)  
**Time:** 120 seconds, including debrief.

Degree 1 has training/validation RMSE (0.20, 0.22); degree 9 has (0.02, 0.60). Recommend a degree, name the data for final assessment, and explain why a significant slope would not prove causation.


**Answer:** Suggested rubric (no automatic answer key)

Prefer degree 1 using validation evidence; assess the fixed procedure on a genuinely held-out test set. A slope test concerns association under assumptions, while causal claims require study design and control of common causes.

**Misconception:** Confusing distinct regression quantities or drawing a stronger conclusion than the evidence supports.

**Facilitation:** Ask for three short linked statements: choice, final assessment, and causal limitation. Accept sound reasoning rather than exact wording.

## 11 · Classification · Part 1

6 core + 2 optional. Core budget: approximately 12 minutes.

[Core import](imports/11_Classification_Part_1.xlsx) · [Optional import](imports/optional/11_Classification_Part_1_optional.xlsx)

### L05-C01 · Core · Apply the concept to a concrete case

**Placement:** [After “Read a dataset: rows are patients, columns are features”](../11_Classification_Part_1/index.html#/classification) · [Handout](../11_Classification_Part_1/handout.html#chapter-classification)  
**Time:** 120 seconds, including debrief.

Email classes are coded billing = 0, delivery = 1 and technical = 2. A regression predicts 1.4. Which interpretation is best?

- **A.** Round 1.4 to delivery because the codes define numerical distances.
- **B.** The codes are arbitrary labels. Estimate class probabilities rather than assuming meaningful distances between codes.
- **C.** Technical cases are twice as severe as delivery cases.
- **D.** Changing the codes would turn the task into regression.

**Answer:** B. The codes are arbitrary labels. Estimate class probabilities rather than assuming meaningful distances between codes.

Class codes name categories. A numeric distance between arbitrary codes has no intrinsic meaning, and recoding the same categories should not change the task.

**Misconception:** Confusing classification with regression.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-O01 · Optional · Apply the concept to a concrete case

**Placement:** [After “If we knew the true probabilities, which label should we choose?”](../11_Classification_Part_1/index.html#/bayes-rule) · [Handout](../11_Classification_Part_1/handout.html#chapter-bayes-rule)  
**Time:** 120 seconds, including debrief.

P(class 1 | x)=0.30. A false positive costs 1 and a false negative costs 4; correct decisions cost 0. Which decision minimizes expected loss?

- **A.** Predict 0 because 0.30 is below 0.50.
- **B.** Predict 0 because its expected loss is 0.30.
- **C.** Both decisions have the same expected loss.
- **D.** Predict 1: its expected loss is 0.70, versus 1.20 for predicting 0.

**Answer:** D. Predict 1: its expected loss is 0.70, versus 1.20 for predicting 0.

Predicting 1 is wrong with probability 0.70 and costs 1 then. Predicting 0 is wrong with probability 0.30 and costs 4 then. Compare 0.70×1 with 0.30×4.

**Misconception:** Assuming one threshold is best for every application.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C02 · Core · Apply the concept to a concrete case

**Placement:** [Before “Optimal does not mean error-free”](../11_Classification_Part_1/index.html#/bayes-error) · [Handout](../11_Classification_Part_1/handout.html#chapter-bayes-error)  
**Time:** 120 seconds, including debrief.

For 100 comparable cases, the true class-1 probability is 0.7. With equal error costs, what does the optimal Bayes classifier achieve on average?

- **A.** No errors, because the true probabilities are known.
- **B.** About 70 errors, because class 1 occurs most often.
- **C.** About 30 errors; no rule using the same information has lower expected 0–1 error.
- **D.** Fewer errors by always choosing the less frequent class.

**Answer:** C. About 30 errors; no rule using the same information has lower expected 0–1 error.

Predicting class 1 has conditional error 1−0.7=0.3. Over 100 comparable cases this gives 30 expected errors, not necessarily exactly 30 in each sample.

**Misconception:** Treating a high probability as a guarantee.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C03 · Core · Apply the concept to a concrete case

**Placement:** [After “A common clue is not the same as a likely class”](../11_Classification_Part_1/index.html#/bayes-example) · [Handout](../11_Classification_Part_1/handout.html#chapter-bayes-example)  
**Time:** 120 seconds, including debrief.

Among 1,000 emails, 100 are spam. The word “offer” appears in 60 spam emails and 90 ordinary emails. What is P(spam | “offer”)?

- **A.** 60/(60 + 90) = 40%.
- **B.** 60/100 = 60%.
- **C.** 100/1,000 = 10%.
- **D.** 90/(60 + 90) = 60%.

**Answer:** A. 60/(60 + 90) = 40%.

Conditioning on the word restricts attention to the 150 emails containing it. Of those, 60 are spam. The prior and the reverse conditional are different quantities.

**Misconception:** Treating one useful clue as conclusive evidence.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C04 · Core · Apply the concept to a concrete case

**Placement:** [After “The “naive” assumption makes the likelihood simpler”](../11_Classification_Part_1/index.html#/independence) · [Handout](../11_Classification_Part_1/handout.html#chapter-independence)  
**Time:** 120 seconds, including debrief.

Within class 1, P(A)=0.8 and P(B)=0.5, but P(A and B)=0.5. Naive Bayes would use 0.8 × 0.5 = 0.4. What does this mismatch show?

- **A.** The features must be independent when all classes are pooled.
- **B.** The class priors must be equal.
- **C.** Conditional independence fails within this class, so multiplying the feature likelihoods misstates their joint evidence.
- **D.** Every label predicted by Naive Bayes must be wrong.

**Answer:** C. Conditional independence fails within this class, so multiplying the feature likelihoods misstates their joint evidence.

Naive Bayes assumes feature independence given a class. Under independence the joint probability is the product, but here 0.5 differs from 0.4. This does not imply every classification decision fails.

**Misconception:** Confusing conditional independence with identical features or no useful information.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-O02 · Optional · Apply the concept to a concrete case

**Placement:** [After “How do we estimate each feature distribution?”](../11_Classification_Part_1/index.html#/feature-distributions) · [Handout](../11_Classification_Part_1/handout.html#chapter-feature-distributions)  
**Time:** 120 seconds, including debrief.

A categorical feature has 3 possible values. In a class with 5 training cases, one value is never observed. With additive smoothing α=1, what probability is assigned to that value?

- **A.** (0 + 1)/(5 + 3) = 1/8.
- **B.** (0 + 1)/(5 + 1) = 1/6.
- **C.** 0/5 = 0.
- **D.** 1/3, regardless of the other observed counts.

**Answer:** A. (0 + 1)/(5 + 3) = 1/8.

Add one pseudo-count to each of the three categories, so the numerator becomes 1 and the denominator becomes 5+3=8.

**Misconception:** Equating “not seen in this sample” with “impossible”.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C05 · Core · Apply the concept to a concrete case

**Placement:** [Before “Try the sigmoid: change the score, then read the label”](../11_Classification_Part_1/index.html#/logistic-lab) · [Handout](../11_Classification_Part_1/handout.html#chapter-logistic-lab)  
**Time:** 120 seconds, including debrief.

A fixed model gives probabilities (0.15, 0.35, 0.60, 0.90) for true labels (0, 1, 0, 1). Lower the positive threshold from 0.50 to 0.30. What changes?

- **A.** The probabilities increase for every observation.
- **B.** True positives stay at 1 and false positives fall to 0.
- **C.** The model must be retrained before making new decisions.
- **D.** True positives rise from 1 to 2, false positives stay at 1, and the probabilities remain unchanged.

**Answer:** D. True positives rise from 1 to 2, false positives stay at 1, and the probabilities remain unchanged.

Only the 0.35 case crosses the new threshold. It is a true positive. The 0.60 case remains a false positive. Thresholding changes labels, not the fixed probability estimates.

**Misconception:** Confusing a decision cutoff with model training.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C06 · Core · Apply the concept to a concrete case

**Placement:** [Before “A good probability model makes the observed labels plausible”](../11_Classification_Part_1/index.html#/likelihood-intuition) · [Handout](../11_Classification_Part_1/handout.html#chapter-likelihood-intuition)  
**Time:** 120 seconds, including debrief.

Two labels are (1, 0). Model A predicts class-1 probabilities (0.9, 0.9); model B predicts (0.6, 0.4). Assuming independent outcomes, which has greater likelihood for the observed labels?

- **A.** A, because its two probabilities are larger.
- **B.** B: its likelihood is 0.36, four times A’s likelihood of 0.09.
- **C.** They tie because each predicts one positive probability above 0.5.
- **D.** A: its likelihood is 0.81, versus 0.24 for B.

**Answer:** B. B: its likelihood is 0.36, four times A’s likelihood of 0.09.

For y=1 use p, and for y=0 use 1−p. Thus A gives 0.9×0.1=0.09 and B gives 0.6×0.6=0.36. A high class-1 probability is unfavorable for an observed zero.

**Misconception:** Thinking any confident prediction is good, even when it favors the wrong class.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

## 12 · Classification · Part 2

3 core + 1 optional. Core budget: approximately 7 minutes.

[Core import](imports/12_Classification_Part_2.xlsx) · [Optional import](imports/optional/12_Classification_Part_2_optional.xlsx)

### L05-C07 · Core · Apply the concept to a concrete case

**Placement:** [Before “KNN: inspect the neighbors, then count their votes”](../12_Classification_Part_2/index.html#/neighbors-lab) · [Handout](../12_Classification_Part_2/handout.html#chapter-neighbors-lab)  
**Time:** 120 seconds, including debrief.

The 3 nearest neighbors have (class, distance): (0, 0.1), (1, 0.5), (1, 0.6). What do uniform and inverse-distance voting predict?

- **A.** Both predict 1 because two of the three labels are 1.
- **B.** Both predict 0 because the closest point has label 0.
- **C.** Uniform predicts 0, while inverse-distance predicts 1.
- **D.** Uniform predicts 1, while inverse-distance predicts 0 because weight 10 exceeds 2 + 1/0.6.

**Answer:** D. Uniform predicts 1, while inverse-distance predicts 0 because weight 10 exceeds 2 + 1/0.6.

Uniform voting counts two class-1 neighbors against one class-0 neighbor. Inverse-distance totals are 10 for class 0 and about 3.67 for class 1.

**Misconception:** Ignoring the majority of the selected neighbors.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-O03 · Optional · Apply the concept to a concrete case

**Placement:** [After “KNN regression: see every target in the average”](../12_Classification_Part_2/index.html#/regression-lab) · [Handout](../12_Classification_Part_2/handout.html#chapter-regression-lab)  
**Time:** 120 seconds, including debrief.

A KNN regressor selects targets 2, 6 and 10 with weights 2, 1 and 1. What prediction does the weighted-neighbor mean return?

- **A.** 6, because KNN always takes the ordinary mean.
- **B.** 20, because weights multiply the targets.
- **C.** 4, because only the largest weight matters.
- **D.** (2×2 + 1×6 + 1×10)/(2 + 1 + 1) = 5.

**Answer:** D. (2×2 + 1×6 + 1×10)/(2 + 1 + 1) = 5.

A weighted mean divides the weighted sum of targets by the sum of weights. Here the numerator is 20 and the denominator is 4.

**Misconception:** Summing neighbors’ values without dividing by their number.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C08 · Core · Apply the concept to a concrete case

**Placement:** [Before “Choose K using validation, then reveal the test”](../12_Classification_Part_2/index.html#/validation-lab) · [Handout](../12_Classification_Part_2/handout.html#chapter-validation-lab)  
**Time:** 120 seconds, including debrief.

K=1 gives 100% training and 60% validation accuracy. K=9 gives 85% training and 80% validation accuracy. Which next step best estimates generalization after selecting K?

- **A.** Choose K=1 because training accuracy is perfect.
- **B.** Try many K values on the test set and report the best test result.
- **C.** Choose K=9 using validation, fix the procedure, then assess it on the untouched test set.
- **D.** Average training and validation accuracy and skip the test set.

**Answer:** C. Choose K=9 using validation, fix the procedure, then assess it on the untouched test set.

Training performance can be optimistic, especially when a point is its own nearest neighbor. Select K using validation evidence and reserve the final test observations for the fixed procedure.

**Misconception:** Repeatedly tuning on the final test while still calling it an independent test.

**Facilitation:** Ask students to compute or reason individually, compare with a neighbor, then explain why the tempting alternative fails.

### L05-C09 · Core · Connect class imbalance, decisions and validation

**Placement:** [After “What nearest neighbors can tell us”](../12_Classification_Part_2/index.html#/summary) · [Handout](../12_Classification_Part_2/handout.html#chapter-summary)  
**Time:** 180 seconds, including debrief.

A message classifier predicts “ordinary” for all 100 messages: 98 ordinary and 2 urgent. It reports 98% accuracy. Explain what this hides, how you would choose K or a decision threshold, and which observations should provide the final assessment.


**Answer:** Suggested rubric (no automatic answer key)

Urgent recall is zero. Choose K, thresholds and preprocessing using training/validation data and task costs. Assess the fixed procedure on an untouched test set. High accuracy can hide complete failure on a rare class.

**Misconception:** Thinking accuracy alone describes every consequence of a classifier.

**Facilitation:** Discuss in pairs. Ask for one metric, one development decision and one final-assessment rule.

## 13 · Classification · Part 3

4 core + 0 optional. Core budget: approximately 7 minutes.

[Core import](imports/13_Classification_Part_3.xlsx) · [Optional import](imports/optional/13_Classification_Part_3_optional.xlsx)

### L06-C01 · Core · Prediction / threshold transfer

**Placement:** [Before “How does moving the boundary change AND?”](../13_Classification_Part_3/index.html#/threshold-lab) · [Handout](../13_Classification_Part_3/handout.html#chapter-threshold-lab)  
**Time:** 90 seconds, including debrief.

A neuron adds two binary inputs and predicts 1 when their sum is at least b. It starts with b = 1.9 and then switches to b = 1. Which predictions change?

- **A.** Only (1, 1) changes from 1 to 0.
- **B.** Only (0, 0) changes from 0 to 1.
- **C.** Both (0, 1) and (1, 0) change from 0 to 1.
- **D.** (0, 1), (1, 0), and (1, 1) all change from 0 to 1.

**Answer:** C. Both (0, 1) and (1, 0) change from 0 to 1.

The sums are 0, 1, 1, and 2. Lowering b to 1 makes both inputs with sum 1 reach the threshold. The other two predictions stay the same, so the unit switches from AND to OR.

**Misconception:** Forgetting that equality reaches the threshold, or counting a point that already fired as a change.

**Facilitation:** Have students predict the change, then move the slider from 1.9 to 1 and check the four rows.

### L06-C02 · Core · Check / trace a perceptron update

**Placement:** [After “Which formulas do we use for one update?”](../13_Classification_Part_3/index.html#/perceptron-question-formulas) · [Handout](../13_Classification_Part_3/handout.html#chapter-perceptron-question-formulas)  
**Time:** 120 seconds, including debrief.

A perceptron sees an example with features (2, −1) and true label 1. Its score is −7, so it predicts 0. The bias uses a constant input of 1. After one standard update with learning rate 1, what are the new score and prediction for that same example?

- **A.** Score −2, prediction 0.
- **B.** Score +1, prediction 1.
- **C.** Score −13, prediction 0.
- **D.** Score −1, prediction 0.

**Answer:** D. Score −1, prediction 0.

The error is +1. The score increases by 1² + 2² + (−1)² = 6, because the score uses the input components again after the update. The new score is −7 + 6 = −1, so the prediction is still 0.

**Misconception:** Leaving out the bias term, reversing the direction of the update, or assuming one update must fix the prediction.

**Facilitation:** Ask where each of the three squared terms comes from and why the negative feature still increases the score.

### L06-C03 · Core · Prediction / interpret two training passes

**Placement:** [Before “Step through perceptron learning”](../13_Classification_Part_3/index.html#/training-lab) · [Handout](../13_Classification_Part_3/handout.html#chapter-training-lab)  
**Time:** 90 seconds, including debrief.

Two perceptron runs each make one full pass through the same four examples. Run A gets the first three right, then makes an update on the last. Run B gets all four right and makes no updates. What can you conclude about the final weights?

- **A.** Run B's final weights classify all four correctly. Run A's final weights need a fresh check.
- **B.** Run B's final weights classify all four correctly. Run A's final weights must still misclassify the last point.
- **C.** Run A's final weights classify the first three correctly. Run B's final weights classify all four correctly.
- **D.** Run A's final weights classify all four correctly. Run B needs another pass to establish that.

**Answer:** A. Run B's final weights classify all four correctly. Run A's final weights need a fresh check.

Run B used one fixed set of weights for all four predictions. Run A changed its weights after the earlier checks, so even a previously correct prediction could change. The last update might also leave the last point wrong.

**Misconception:** Treating predictions made with earlier weights as evidence about the final weights.

**Facilitation:** Ask which set of weights produced each recorded prediction, then use the lab to look for a pass with zero updates.

### L06-C04 · Core · Prediction / reason about linear separability

**Placement:** [Before “Try to separate the four XOR points”](../13_Classification_Part_3/index.html#/xor-lab) · [Handout](../13_Classification_Part_3/handout.html#chapter-xor-lab)  
**Time:** 120 seconds, including debrief.

For XOR, only (1, 0) and (0, 1) should have label 1. A perceptron uses score s = w₀ + w₁x₁ + w₂x₂ and predicts 1 when s ≥ 0. Assume it predicts the labels of (0, 0), (1, 0), and (0, 1) correctly. What must happen at (1, 1)?

- **A.** Its score must be negative because the score at (0, 0) is negative.
- **B.** Its score must be positive because w₁ ≥ −w₀, w₂ ≥ −w₀, and w₀ < 0.
- **C.** Its score must be zero because each of the single-switch cases reaches exactly zero.
- **D.** Its score can be negative or positive depending on how long the perceptron trains.

**Answer:** B. Its score must be positive because w₁ ≥ −w₀, w₂ ≥ −w₀, and w₀ < 0.

At (0, 0), the score gives w₀ < 0. The two single-switch cases require w₁ ≥ −w₀ and w₂ ≥ −w₀. Adding the weights and bias gives a score of at least −w₀ > 0 at (1, 1), so the perceptron predicts 1 there and misses the XOR label.

**Misconception:** Assuming the fourth score is independent of the first three, or treating the class-1 threshold as an equality.

**Facilitation:** Have students write the three inequalities and combine them. Then use the plot to see the same contradiction as a geometric constraint.

## 14 · Classification · Part 4

2 core + 1 optional. Core budget: approximately 3 minutes.

[Core import](imports/14_Classification_Part_4.xlsx) · [Optional import](imports/optional/14_Classification_Part_4_optional.xlsx)

### L06-C05 · Core · Prediction / intuition

**Placement:** [Before “Convert a raw score into a geometric distance”](../14_Classification_Part_4/index.html#/distance) · [Handout](../14_Classification_Part_4/handout.html#chapter-distance)  
**Time:** 90 seconds, including debrief.

A point lies very close to a classifier’s dividing line. What could a small change to that point’s measured features do?

- **A.** Guarantee that its class prediction stays the same.
- **B.** Remove the need for a dividing line.
- **C.** Move it across the line and change its predicted class.
- **D.** Force every other point to change class too.

**Answer:** C. Move it across the line and change its predicted class.

A nearby point can cross the boundary after a small change. Distance to the boundary helps describe this geometric sensitivity.

**Misconception:** Assuming all predictions are equally stable to small input changes.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L06-C06 · Core · Check / core understanding

**Placement:** [After “Soft-margin SVM allows margin violations”](../14_Classification_Part_4/index.html#/soft-margin) · [Handout](../14_Classification_Part_4/handout.html#chapter-soft-margin)  
**Time:** 90 seconds, including debrief.

Why does a soft-margin SVM allow some training points to violate the margin?

- **A.** Its goal is to misclassify every point.
- **B.** Real data may overlap or contain noise, so a perfect separation can be too rigid.
- **C.** It ignores all training labels.
- **D.** Allowing a violation guarantees perfect predictions on future data.

**Answer:** B. Real data may overlap or contain noise, so a perfect separation can be too rigid.

Soft margins balance a wide separation with penalties for violations, making the model usable when perfect separation is unsuitable.

**Misconception:** Thinking a useful classifier must enforce perfect separation at any cost.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L06-O01 · Optional · Optional / basic extension

**Placement:** [After “Soft-margin SVM allows margin violations”](../14_Classification_Part_4/index.html#/soft-margin) · [Handout](../14_Classification_Part_4/handout.html#chapter-soft-margin)  
**Time:** 90 seconds, including debrief.

For an SVM, can a correctly classified point still lie too close to the boundary to satisfy the desired margin?

- **A.** Yes. A point can be on the correct side but still inside the margin.
- **B.** No. Every correct prediction must be far from the boundary.
- **C.** No. Only misclassified points have a distance to the boundary.
- **D.** Yes, but only when the model has no features.

**Answer:** A. Yes. A point can be on the correct side but still inside the margin.

Correct classification and satisfying the margin are different conditions. Hinge loss can penalize a correct point inside the margin.

**Misconception:** Confusing a correct label with a sufficiently large margin.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

## 15 · Classification · Part 5

3 core + 2 optional. Core budget: approximately 5 minutes.

[Core import](imports/15_Classification_Part_5.xlsx) · [Optional import](imports/optional/15_Classification_Part_5_optional.xlsx)

### L06-C07 · Core · Prediction / intuition

**Placement:** [Before “Rotate the lifted points and inspect the separating plane”](../15_Classification_Part_5/index.html#/lift-lab) · [Handout](../15_Classification_Part_5/handout.html#chapter-lift-lab)  
**Time:** 90 seconds, including debrief.

Use height z = x₁² + x₂². Class −1 has points (1, 1) and (−1, 0). Class +1 has (0, 2) and (−2, 1). Assign class +1 above the plane z = t. Which threshold separates all four points?

- **A.** t = 1.5
- **B.** t = 3
- **C.** t = 4.5
- **D.** t = 5.5

**Answer:** B. t = 3

The class −1 heights are 2 and 1. The class +1 heights are 4 and 5. The threshold must be above 2 and below 4 to leave a gap to both classes. Only t = 3 works.

**Misconception:** Checking only one point per class or forgetting that squaring a negative coordinate gives a positive term.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L06-O02 · Optional · Optional / basic extension

**Placement:** [After “The dual chooses one multiplier per training point”](../15_Classification_Part_5/index.html#/dual) · [Handout](../15_Classification_Part_5/handout.html#chapter-dual)  
**Time:** 90 seconds, including debrief.

Four training points have labels (+1, +1, −1, −1). The hard-margin dual requires every aᵢ ≥ 0 and Σᵢ aᵢyᵢ = 0. Which multiplier vector satisfies both constraints?

- **A.** (0.50, 0.25, 0.50, 0)
- **B.** (0.50, 0.25, 1.00, −0.25)
- **C.** (0.50, 0.25, 0.75, 0)
- **D.** (0.50, 0, 0.25, 0)

**Answer:** C. (0.50, 0.25, 0.75, 0)

For the third vector, the positive-class multipliers add to 0.75 and the negative-class multipliers also add to 0.75. The second vector balances the signed sum but contains a negative multiplier.

**Misconception:** Checking label balance without checking that every multiplier is nonnegative.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

### L06-C08 · Core · Prediction / intuition

**Placement:** [After “The Kernel Trick replaces the mapped inner product”](../15_Classification_Part_5/index.html#/kernel-replacement) · [Handout](../15_Classification_Part_5/handout.html#chapter-kernel-replacement)  
**Time:** 90 seconds, including debrief.

A kernel SVM uses s(x) = Σᵢ aᵢyᵢκ(xᵢ, x) + w₀. Its two support vectors have (aᵢ, yᵢ) = (0.5, +1) and (0.5, −1). Their kernel values with x are 3 and 4, respectively. The bias is 0.25. What are the score and predicted class?

- **A.** −0.50, class −1
- **B.** 3.75, class +1
- **C.** −0.25, class −1
- **D.** 0.25, class +1

**Answer:** C. −0.25, class −1

The contributions are +1.5 and −2. Adding the bias gives 1.5 − 2 + 0.25 = −0.25, so the prediction is class −1.

**Misconception:** Treating kernel values as votes, dropping the signed label, or omitting the bias.

**Facilitation:** Invite a guess before teaching the idea. Ask one student for their reasoning, then use the next explanation or demonstration to revisit the answer. Do not grade prior knowledge.

### L06-C09 · Core · Exit / one takeaway

**Placement:** [After “From a feature map to the kernel trick”](../15_Classification_Part_5/index.html#/summary) · [Handout](../15_Classification_Part_5/handout.html#chapter-summary)  
**Time:** 120 seconds, including debrief.

A classifier uses only height z = x₁² + x₂². Two points, (1, 1) and (−1, −1), have opposite labels. Explain why no threshold on z can separate them. Name one feature you could add that distinguishes these two points.


**Answer:** Suggested rubric (no automatic answer key)

Both points have height 2, so any threshold assigns them the same prediction. Either original coordinate, or another feature that differs between the points, restores information lost by the height-only representation.

**Misconception:** Assuming a nonlinear feature automatically distinguishes all points with different labels.

**Facilitation:** Accept a short answer in the student’s own words. Use a few responses to identify what needs revisiting; do not grade terminology.

### L06-O03 · Optional · Optional / basic extension

**Placement:** [After “From a feature map to the kernel trick”](../15_Classification_Part_5/index.html#/summary) · [Handout](../15_Classification_Part_5/handout.html#chapter-summary)  
**Time:** 90 seconds, including debrief.

On the same data split, a linear SVM scores 94% on training and 91% on validation. An RBF SVM scores 100% on training and 84% on validation. If validation accuracy is your selection criterion, what should you do next?

- **A.** Select the linear SVM and evaluate it on the untouched test set.
- **B.** Select the RBF SVM because it fits the training data better.
- **C.** Evaluate both on the test set and choose whichever scores higher there.
- **D.** Choose the RBF SVM and tune it against the final test set.

**Answer:** A. Select the linear SVM and evaluate it on the untouched test set.

The linear SVM has the higher validation accuracy. Make the model choice using validation, then use the untouched test set for the final evaluation.

**Misconception:** Using training accuracy or the final test set to select a model.

**Facilitation:** Give students a moment to answer, then explain the correct choice in everyday language and address the misconception.

## 16 · Clustering · Part 1

4 core + 1 optional. Core budget: approximately 6.58333 minutes.

[Core import](imports/15_Clustering_Part_1.xlsx) · [Optional import](imports/optional/15_Clustering_Part_1_optional.xlsx)

### L07-C01 · Core · Choose features for a clustering goal

**Placement:** [Before “Could we group apples and pears without labels?”](../15_Clustering_Part_1/index.html#/unlabeled) · [Handout](../15_Clustering_Part_1/handout.html#chapter-unlabeled)  
**Time:** 95 seconds, including debrief.

A repair shop wants to group unlabeled service calls so each group can share a troubleshooting guide. One grouping uses customer location and call time. Another uses error codes and reported symptoms. Which is the better starting point, and why?

- **A.** Use location and time: groups of similar calls should contain about the same number of records.
- **B.** Use whichever grouping has more groups: finer detail always makes better guides.
- **C.** Use errors and symptoms: calls with similar technical problems are more likely to need the same checks.
- **D.** Use all four equally: adding features always makes clusters more useful.

**Answer:** C. Use errors and symptoms: calls with similar technical problems are more likely to need the same checks.

The useful features depend on the goal. Error codes and symptoms are more directly related to troubleshooting. Location and time could instead be useful for planning staff shifts.

**Misconception:** There is one natural grouping, or adding features always improves clustering.

**Facilitation:** Ask which features students would choose if the goal changed to scheduling technicians.

### L07-O01 · Optional · Connect a centroid update to the objective

**Placement:** [After “Step 2 fixes the assignments”](../15_Clustering_Part_1/index.html#/update) · [Handout](../15_Clustering_Part_1/handout.html#chapter-update)  
**Time:** 105 seconds, including debrief.

A K-means cluster currently contains points 1, 2 and 6 on a line. Its old center is 2. Hold the assignments fixed and update the center. What is the new center, and how does this cluster's sum of squared distances change?

- **A.** Center 2. The sum stays at 17.
- **B.** Center 3. The sum rises from 14 to 17.
- **C.** Center 3. The sum falls from 5 to 4.
- **D.** Center 3. The sum falls from 17 to 14.

**Answer:** D. Center 3. The sum falls from 17 to 14.

The updated center is the mean, (1 + 2 + 6)/3 = 3. The old squared distances sum to 1 + 0 + 16 = 17. The new ones sum to 4 + 1 + 9 = 14.

**Misconception:** Using the median or ordinary distances when the K-means objective uses squared distances.

**Facilitation:** Ask which answer would apply if the objective were the sum of absolute distances instead.

### L07-C02 · Core · Trace one K-means iteration

**Placement:** [Before “Inspect assignment and movement separately”](../15_Clustering_Part_1/index.html#/kmeans-lab) · [Handout](../15_Clustering_Part_1/handout.html#chapter-kmeans-lab)  
**Time:** 100 seconds, including debrief.

Four observations on a line have values 0, 2, 4 and 9. K-means starts with centers at 0 and 6. Assign each observation to its nearest center, then update both centers. What are the two new centers, from left to right?

- **A.** 1 and 6.5
- **B.** 0 and 6
- **C.** 2 and 6.5
- **D.** 2.5 and 9

**Answer:** A. 1 and 6.5

The midpoint of the starting centers is 3. Assign 0 and 2 to the left, and 4 and 9 to the right. Their means are (0 + 2)/2 = 1 and (4 + 9)/2 = 6.5.

**Misconception:** Skipping the center update, choosing an observed point as the center, or assigning a point to the wrong side.

**Facilitation:** Have students list both groups before they compute their means. Ask why 6.5 is valid even though it is not an observed value.

### L07-C03 · Core · Choose K from diminishing returns

**Placement:** [Before “Why does distortion keep falling with K ?”](../15_Clustering_Part_1/index.html#/choose-k) · [Handout](../15_Clustering_Part_1/handout.html#chapter-choose-k)  
**Time:** 95 seconds, including debrief.

For K = 2, 3, 4 and 5, the best squared-distance totals you found are 120, 61, 54 and 50. You want a compact summary and plan to stop adding clusters once the improvements become small. Which choice best follows that rule?

- **A.** K = 2, because a compact summary always uses the smallest K tried.
- **B.** K = 3, because the drop is 59 up to K = 3, then only 7 and 4.
- **C.** K = 4, because the next improvement of 4 is the smallest observed drop.
- **D.** K = 5, because it has the smallest squared-distance total.

**Answer:** B. K = 3, because the drop is 59 up to K = 3, then only 7 and 4.

The large gain is from 2 to 3 clusters. The next two gains are much smaller, so K = 3 is a reasonable choice for this goal. The squared-distance total by itself tends to favor larger K.

**Misconception:** Selecting the lowest distortion automatically, or confusing the elbow with the location of the smallest drop.

**Facilitation:** Ask students to compute the three drops and name one reason an application might still choose a different K.

### L07-C04 · Core · Compute and interpret a silhouette

**Placement:** [Before “Inspect one observation at a time”](../15_Clustering_Part_1/index.html#/silhouette-lab) · [Handout](../15_Clustering_Part_1/handout.html#chapter-silhouette-lab)  
**Time:** 105 seconds, including debrief.

For a point, the average distance to the rest of its own cluster is 6. Its average distance to the nearest alternative cluster is 4. What is its silhouette score, and what does the sign tell you?

- **A.** +1/3. Its own cluster is closer on average.
- **B.** −1/2. The alternative cluster is closer on average.
- **C.** −1/3. Its own cluster is closer on average.
- **D.** −1/3. The alternative cluster is closer on average.

**Answer:** D. −1/3. The alternative cluster is closer on average.

The score is (4 − 6)/max(6, 4) = −1/3. The negative numerator means the point is closer on average to the alternative cluster.

**Misconception:** Reversing the subtraction, dividing by the smaller distance, or misreading the negative sign.

**Facilitation:** Ask students to say which distance belongs in the denominator and what a score of zero would mean.

## 17 · Clustering · Part 2

2 core + 0 optional. Core budget: approximately 3.5 minutes.

[Core import](imports/16_Clustering_Part_2.xlsx) · [Optional import](imports/optional/16_Clustering_Part_2_optional.xlsx)

### L07-C05 · Core · Compare mixture responsibilities

**Placement:** [Before “Watch a Gaussian mixture fit the same cloud”](../16_Clustering_Part_2/index.html#/gmm-lab) · [Handout](../16_Clustering_Part_2/handout.html#chapter-gmm-lab)  
**Time:** 110 seconds, including debrief.

A Gaussian mixture has two components, A and B. Their mixture weights are 0.75 and 0.25. At the observed point, their densities are 0.20 and 0.40, respectively. What are the probabilities that the point belongs to A and B, given its location?

- **A.** A: 0.60, B: 0.40
- **B.** A: 0.33, B: 0.67
- **C.** A: 0.75, B: 0.25
- **D.** A: 0.15, B: 0.10

**Answer:** A. A: 0.60, B: 0.40

The weighted densities are 0.75 × 0.20 = 0.15 and 0.25 × 0.40 = 0.10. Divide each by 0.25, their sum. A has higher posterior probability even though B has higher density at the point.

**Misconception:** Choosing by density alone, using mixture weights alone, or forgetting to normalize the weighted densities.

**Facilitation:** Ask which component wins on density alone and why the answer changes once the mixture weights are used.

### L07-C06 · Core · Compare two EM runs

**Placement:** [Before “Convergence depends on the starting mixture”](../16_Clustering_Part_2/index.html#/em-limits) · [Handout](../16_Clustering_Part_2/handout.html#chapter-em-limits)  
**Time:** 100 seconds, including debrief.

Two EM runs fit the same Gaussian mixture model to the same data. They start from different parameters and both stop after the log-likelihood stabilizes. Run A ends at −128 and Run B at −105. If your criterion is training log-likelihood, what can you conclude?

- **A.** Prefer Run A: −128 has the larger absolute value.
- **B.** Prefer Run B among these runs. Other starting values could still give a higher log-likelihood.
- **C.** The runs are tied because both reached the stopping criterion.
- **D.** Prefer Run B. Agreement with the stopping criterion proves it reached the global maximum.

**Answer:** B. Prefer Run B among these runs. Other starting values could still give a higher log-likelihood.

−105 is higher than −128, so Run B fits the training data better by this criterion. The stopping rule detects little improvement from that start. It does not compare the result against every other possible fit.

**Misconception:** Treating convergence as a global guarantee or ranking negative log-likelihoods by their absolute values.

**Facilitation:** Ask how additional initializations would help and what they would still leave uncertain.

## 18 · Clustering · Part 3

1 core + 1 optional. Core budget: approximately 1.91667 minutes.

[Core import](imports/17_Clustering_Part_3.xlsx) · [Optional import](imports/optional/17_Clustering_Part_3_optional.xlsx)

### L07-C07 · Core · Compare the next merge under three linkage rules

**Placement:** [Before “Build different trees from the same observations”](../17_Clustering_Part_3/index.html#/hierarchy-lab) · [Handout](../17_Clustering_Part_3/handout.html#chapter-hierarchy-lab)  
**Time:** 115 seconds, including debrief.

In hierarchical clustering, A and B have merged. The remaining clusters are {C} and {D}. The Euclidean distances are AC = 4.24, BC = 3.16, AD = 7.62, BD = 7.07 and CD = 4.00. Which clusters merge next under single, complete and average linkage?

- **A.** All three merge {A, B} with {C}.
- **B.** Single and average merge {A, B} with {C}. Complete merges {C} with {D}.
- **C.** Single merges {A, B} with {C}. Complete and average merge {C} with {D}.
- **D.** All three merge {C} with {D}.

**Answer:** B. Single and average merge {A, B} with {C}. Complete merges {C} with {D}.

The distance from {A, B} to {C} is 3.16 under single linkage, 4.24 under complete linkage, and (4.24 + 3.16) / 2 = 3.70 under average linkage. In all three cases the distance from {C} to {D} is 4.00, and {A, B} is farther from {D}.

**Misconception:** Using the same point-to-point distance for a two-point cluster under every linkage rule.

**Facilitation:** Have students list the three candidate cluster pairs and compute the distance to {C} under each rule.

### L07-O03 · Optional · Compare fixed-height cuts with a fixed cluster count

**Placement:** [After “What can the hierarchy tell us about our data?”](../17_Clustering_Part_3/index.html#/hierarchy-limits) · [Handout](../17_Clustering_Part_3/handout.html#chapter-hierarchy-limits)  
**Time:** 105 seconds, including debrief.

Two dendrograms for the same four points have merge heights (1, 2, 6) and (1, 4, 6). A cut includes all merges at or below its height. How many clusters does each tree give at height 3, and which cut gives two clusters in both?

- **A.** At 3, both trees give two clusters. A cut at 2.5 gives two in both.
- **B.** At 3, the first gives three and the second gives two. A cut at 4.5 gives two in both.
- **C.** At 3, the first gives two and the second gives three. A cut at 2.5 gives two in both.
- **D.** At 3, the first gives two and the second gives three. A cut at 4.5 gives two in both.

**Answer:** D. At 3, the first gives two and the second gives three. A cut at 4.5 gives two in both.

Start with four singleton clusters. At height 3 the first tree has completed two merges and the second has completed one, so they have two and three clusters respectively. At height 4.5 both have completed their first two merges. Equal cluster counts alone do not tell us whether the memberships match.

**Misconception:** Assuming that the same cut height produces the same number of clusters in two dendrograms.

**Facilitation:** Ask students to count the completed merges in each tree and subtract from four.

## 19 · Feature analysis · Part 1

6 core + 0 optional. Core budget: approximately 8.41667 minutes.

[Core import](imports/18_Feature_Analysis_Part_1.xlsx) · [Optional import](imports/optional/18_Feature_Analysis_Part_1_optional.xlsx)

### L07-C12 · Core · Which features keep the information?

**Placement:** [After “Feature space in six dimensions”](../18_Feature_Analysis_Part_1/index.html#/feature-space-6d) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-feature-space-6d)  
**Time:** 105 seconds, including debrief.

Each machine run is stored as four features: peak temperature, idle temperature, the difference (peak minus idle), and the average of peak and idle. Run A has a peak of 80 and an idle temperature of 50. Run B has a peak of 76 and an idle temperature of 46. Which statement is correct?

- **A.** Only the peak and idle temperatures count as entries in the original vector. Both runs have the same difference.
- **B.** Each original vector has four entries. The two runs have different differences between peak and idle.
- **C.** Each original vector has four entries. Both runs have the same difference. With the difference and average together, you can recover the peak and idle temperatures.
- **D.** Each original vector has four entries. The difference and average tell the runs apart. To recover both temperatures, you still need one of the original readings.

**Answer:** C. Each original vector has four entries. Both runs have the same difference. With the difference and average together, you can recover the peak and idle temperatures.

Each original vector has four entries, even though two are derived. Both runs have difference 30, so keeping just that value makes them identical. Their averages are 65 and 61. Given the difference and average, add half the difference to the average to recover the peak. Subtract half the difference to recover the idle temperature.

**Misconception:** Assuming derived coordinates do not count as vector entries, or assuming a new representation always loses information.

**Facilitation:** Have students calculate the difference and average for each run, then reconstruct both temperatures from these two values.

### L07-C17 · Core · Recognize bases of the 2D plane

**Placement:** [After “Basis and orthogonality”](../18_Feature_Analysis_Part_1/index.html#/space-basis) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-space-basis)  
**Time:** 75 seconds, including debrief.

Which drawings show a basis for the 2D plane? Choose one combination.

- **A.** Drawing C only.
- **B.** Drawings A and C.
- **C.** Drawings A, C and D.
- **D.** Drawings A, C and E.

**Answer:** B. Drawings A and C.

A and C each show two non-collinear vectors, so their two independent directions span the plane. B has one vector. D has two opposite, collinear vectors and spans a line. E spans the plane, but three vectors in two dimensions are linearly dependent.

**Misconception:** Assuming a basis must be orthogonal, or assuming that any spanning set is a basis.

**Facilitation:** Ask why the non-perpendicular arrows in A work and why the spanning set in E fails.

### L07-C13 · Core · Recognize an eigenvector by its direction

**Placement:** [After “Eigenvectors and eigenvalues”](../18_Feature_Analysis_Part_1/index.html#/eigen-recap) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-eigen-recap)  
**Time:** 60 seconds, including debrief.

A matrix A sends the arrow (1, 0) to (2, 1). Is (1, 0) an eigenvector of A?

- **A.** Yes. Its first coordinate doubled, so the eigenvalue is 2.
- **B.** Yes. Its output is nonzero.
- **C.** No. The output is not parallel to the input arrow.
- **D.** No. An eigenvector would have to remain exactly (1, 0).

**Answer:** C. No. The output is not parallel to the input arrow.

Every multiple of (1, 0) has second coordinate 0. The output (2, 1) has second coordinate 1, so the arrow turned. An eigenvector can change length or reverse without leaving its line.

**Misconception:** Checking only one coordinate, or expecting an eigenvector to stay unchanged.

**Facilitation:** Sketch the two arrows with their tails at the origin.

### L07-C11 · Core · Find the main direction of a diagonal cloud

**Placement:** [After “A cloud that follows a diagonal”](../18_Feature_Analysis_Part_1/index.html#/rotated-lab) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-rotated-lab)  
**Time:** 75 seconds, including debrief.

The parcel measurements form a diagonal cloud. How could we find the single direction that best captures its spread?

- **A.** Compute the variance of each original feature and use whichever feature axis has the larger variance.
- **B.** Project onto different unit directions and choose the one with the largest variance of the projected values.
- **C.** Divide each feature by its mean and use the direction from the origin to the new mean.
- **D.** Use Bayes’ rule to assign points to clusters and follow the most probable cluster.

**Answer:** B. Project onto different unit directions and choose the one with the largest variance of the projected values.

A direction along the cloud keeps more differences between the points. Project onto candidate unit directions and compare the variance of their scores on the same scale.

**Misconception:** Assuming the direction of greatest spread must be one of the original axes.

**Facilitation:** Have students choose a rule, then compare the two distributions of projected scores on the next slide.

### L07-C14 · Core · Explain the unit-length constraint in PCA

**Placement:** [After “Find the unit direction with the largest projected variance”](../18_Feature_Analysis_Part_1/index.html#/unit-length) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-unit-length)  
**Time:** 75 seconds, including debrief.

Projecting onto a unit vector gives a variance of 2. You replace the vector with one twice as long, pointing in exactly the same direction. What changes?

- **A.** The variance stays at 2 because the direction stays fixed.
- **B.** The variance rises to 4 because every score doubles.
- **C.** The variance rises to 8, so the direction captures a different trend.
- **D.** The variance rises to 8 because distances from the score mean double and their squares quadruple.

**Answer:** D. The variance rises to 8 because distances from the score mean double and their squares quadruple.

Doubling the vector doubles every score and the score mean. The squared deviations become four times as large, so variance rises to 8 while the direction stays the same.

**Misconception:** Treating an increase in variance from rescaling the vector as evidence that the projection direction is better.

**Facilitation:** Ask students to track what doubling the arrow length does to each score and to the squared deviations from their mean.

### L07-C08 · Core · Compare the variance retained by PCA directions

**Placement:** [After “Order the principal components by variance”](../18_Feature_Analysis_Part_1/index.html#/pca-component-order) · [Handout](../18_Feature_Analysis_Part_1/handout.html#chapter-pca-component-order)  
**Time:** 115 seconds, including debrief.

A centered dataset has variance 9 along feature 1, variance 1 along feature 2, and zero covariance. Project onto a unit direction. Which choice is the first principal component, and how much variance does it retain compared with the 45° direction?

- **A.** Feature 1: it retains 9, compared with 5 along the diagonal.
- **B.** The 45° direction: it retains 10 because it combines both feature variances.
- **C.** Feature 2: it retains 1, which is best because less variation remains.
- **D.** Feature 1: it retains 9, but the diagonal also retains 9 because covariance is zero.

**Answer:** A. Feature 1: it retains 9, compared with 5 along the diagonal.

With zero covariance, the variance along a unit direction is 9 times its squared first coordinate plus 1 times its squared second coordinate. At 45°, both squares are 1/2, giving 5. The maximum of 9 is attained along feature 1.

**Misconception:** Adding the variances without accounting for projection weights or trying to minimize the variance retained.

**Facilitation:** Ask students to identify the first principal direction and compare its variance with the variance along a 45° direction.

## 20 · Feature analysis · Part 2

4 core + 1 optional. Core budget: approximately 6.75 minutes.

[Core import](imports/19_Feature_Analysis_Part_2.xlsx) · [Optional import](imports/optional/19_Feature_Analysis_Part_2_optional.xlsx)

### L07-O02 · Optional · Separate overall explained variance from individual error

**Placement:** [After “How many components does a handwritten digit need?”](../19_Feature_Analysis_Part_2/index.html#/compression-example) · [Handout](../19_Feature_Analysis_Part_2/handout.html#chapter-compression-example)  
**Time:** 105 seconds, including debrief.

The PCA eigenvalues are 6, 3 and 1. You keep the first two components. A particular observation has a large score along the discarded third component. What can you say about variance retained overall and reconstruction for that observation?

- **A.** You retain 2/3 of the variance, so its reconstruction must lose 1/3 of its squared length.
- **B.** You retain 90% of the variance, so its reconstruction must be accurate.
- **C.** You retain 90% of the variance, and its large third score is preserved in reconstruction.
- **D.** You retain 90% of the variance overall, but the observation can still have a large reconstruction error.

**Answer:** D. You retain 90% of the variance overall, but the observation can still have a large reconstruction error.

The retained variance fraction is (6 + 3)/(6 + 3 + 1) = 90%. Reconstruction drops that observation's third score. A small eigenvalue describes low variance across observations, while an individual observation can still have a large score.

**Misconception:** Treating overall explained variance as a reconstruction guarantee for each observation.

**Facilitation:** Ask students which coordinate in the principal-component system is missing from the reconstructed observation.

### L07-C15 · Core · Interpret two t-SNE layouts

**Placement:** [After “What can we read from each map?”](../19_Feature_Analysis_Part_2/index.html#/tsne-reading) · [Handout](../19_Feature_Analysis_Part_2/handout.html#chapter-tsne-reading)  
**Time:** 90 seconds, including debrief.

Two t-SNE maps use the same observations. Several images stay near the highlighted digit in both maps, but the gap between two islands doubles. What is the strongest conclusion?

- **A.** The two islands are twice as far apart in the original pixel space.
- **B.** The repeated neighbors are worth checking in pixel space. The larger gap alone does not establish a larger original distance.
- **C.** The second map explains twice as much variance as the first.
- **D.** The area of each island measures how much the original images vary.

**Answer:** B. The repeated neighbors are worth checking in pixel space. The larger gap alone does not establish a larger original distance.

t-SNE emphasizes local similarities. Between-island spacing can change when settings change, so check actual neighbors or distances in the original representation.

**Misconception:** Treating distances and sizes on a t-SNE layout as direct measurements in the original space.

**Facilitation:** Ask students to justify their choice with one piece of evidence from the preceding example.

### L07-C09 · Core · Predict a nearest-neighbor change after rescaling

**Placement:** [After “Three ways to change the feature space”](../19_Feature_Analysis_Part_2/index.html#/scaling) · [Handout](../19_Feature_Analysis_Part_2/handout.html#chapter-scaling)  
**Time:** 105 seconds, including debrief.

From the query point (0, 0), compare A = (9, 1) and B = (2, 4) using Euclidean distance. Now divide feature 1 by 10 for every point and leave feature 2 unchanged. Which point is nearer before and after the change?

- **A.** A before, B after.
- **B.** B before, A after.
- **C.** A both times.
- **D.** B both times.

**Answer:** B. B before, A after.

Before scaling, the squared distances to A and B are 82 and 20. After scaling, they are 1.81 and 16.04. Shrinking the first feature changes its contribution to distance and reverses the ranking.

**Misconception:** Assuming that changing a feature's scale preserves the ordering of distances.

**Facilitation:** Use squared distances to rank the points. Ask which feature now accounts for most of B's distance.

### L07-C16 · Core · Separate rotation from scaling

**Placement:** [After “Watch whitening change the same cloud”](../19_Feature_Analysis_Part_2/index.html#/whitening-walkthrough) · [Handout](../19_Feature_Analysis_Part_2/handout.html#chapter-whitening-walkthrough)  
**Time:** 90 seconds, including debrief.

Two standardized features still have positive covariance. Their PCA eigenvalues are 1.8 and 0.2. After centering and rotating to the two principal axes, what does the final whitening step still change?

- **A.** Nothing. Rotation has already made both component variances equal to 1.
- **B.** It makes the two components covary again while equalizing their mean.
- **C.** It divides each score by its component standard deviation, so both variances become 1 and zero covariance is preserved.
- **D.** It subtracts a positive covariance from each observation; the component variances stay 1.8 and 0.2.

**Answer:** C. It divides each score by its component standard deviation, so both variances become 1 and zero covariance is preserved.

Rotation gives zero covariance and leaves the component variances at their eigenvalues. Dividing by each component standard deviation turns each variance into one.

**Misconception:** Confusing rotation to uncorrelated principal scores with scaling them to unit variance.

**Facilitation:** Ask students to justify their choice with one piece of evidence from the preceding example.

### L07-C10 · Core · Design a check for an unsupervised result

**Placement:** [After “Different transformations answer different questions”](../19_Feature_Analysis_Part_2/index.html#/summary) · [Handout](../19_Feature_Analysis_Part_2/handout.html#chapter-summary)  
**Time:** 120 seconds, including debrief.

A factory clusters machine readings to help technicians choose inspection routines. With raw features, the groups mostly differ in temperature. After standardization, they mostly differ in vibration. Propose one check that could help decide which grouping is more useful, and state what result would favor one grouping over the other.


**Answer:** Suggested rubric (no automatic answer key)

An example is to use inspection outcomes from a separate period and compare whether machines in the same group tend to need the same inspection or maintenance action. If this agreement is stronger for the standardized groups, favor those groups for this task. Allow other checks with a concrete result tied to the inspection goal.

**Misconception:** Assuming a grouping is useful because its clusters look compact or because standardization is a common default.

**Facilitation:** Allow a brief peer discussion. Ask students to identify what they would measure and what outcome would change their choice.
