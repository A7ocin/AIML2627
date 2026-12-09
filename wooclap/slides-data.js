// Introductory undergraduate question prompts; no answer keys.
window.AIML_WOOCLAP = {
  "lectures": [
    {
      "pack": "01_History_Part_1",
      "eventCode": "GMSPICB",
      "questions": [
        {
          "id": "L00-C01",
          "core": true,
          "type": "MCQ",
          "slide": "aiml",
          "when": "before",
          "purpose": "Opening / everyday intuition",
          "stem": "Which example shows a computer learning from examples?",
          "seconds": 90,
          "choices": [
            "A spam filter improves after being shown emails marked spam or not spam.",
            "A calculator follows its built-in rule for adding two numbers.",
            "A lamp switches on at a time you set.",
            "A document is sorted alphabetically using a fixed rule."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b11605"
        },
        {
          "id": "L00-C02",
          "core": true,
          "type": "MCQ",
          "slide": "bayes",
          "when": "before",
          "purpose": "Prediction / intuition",
          "stem": "You think it will stay dry. Then you see dark clouds approaching. What is a reasonable response?",
          "seconds": 90,
          "choices": [
            "Keep your original belief unchanged, whatever you see.",
            "Decide that rain is now absolutely certain.",
            "Conclude that your earlier information never mattered.",
            "Become more confident that it might rain."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b1160a"
        },
        {
          "id": "L00-C03",
          "core": true,
          "type": "MCQ",
          "slide": "imitation",
          "when": "after",
          "purpose": "Check / core understanding",
          "stem": "What does the Turing imitation game focus on?",
          "seconds": 90,
          "choices": [
            "Whether a machine looks like a human.",
            "Whether a machine calculates faster than a human.",
            "Whether a machine’s conversation can be distinguished from a human’s.",
            "Whether a machine has been proved to feel emotions."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b1160f"
        },
        {
          "id": "L00-O01",
          "core": false,
          "type": "MCQ",
          "slide": "perceptron",
          "when": "after",
          "purpose": "Optional / basic extension",
          "stem": "During perceptron training, why do we show the model the correct answer?",
          "seconds": 90,
          "choices": [
            "So it can avoid making any prediction.",
            "So its weights never need to change.",
            "So we no longer need any training examples.",
            "So it can adjust its weights when its prediction is wrong."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa90139d2f1e8b522d94334"
        },
        {
          "id": "L00-O03",
          "core": false,
          "type": "MCQ",
          "slide": "logreg",
          "when": "after",
          "purpose": "Optional / basic extension",
          "stem": "Two models use a similar S-shaped curve. Must they describe the same real-world problem?",
          "seconds": 90,
          "choices": [
            "No. A similar mathematical shape can be useful for different problems.",
            "Yes. A curve can have only one application.",
            "Yes. Similar curves must have been developed for the same purpose.",
            "No. The two models therefore cannot both be useful."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa90139d2f1e8b522d9433e"
        }
      ]
    },
    {
      "pack": "02_History_Part_2",
      "eventCode": "GMSPICB",
      "questions": [
        {
          "id": "L00-C04",
          "core": true,
          "type": "MCQ",
          "slide": "winter1",
          "when": "before",
          "purpose": "Prediction / causal reasoning",
          "stem": "A system performs well on a narrow benchmark. Its promoters claim that it is close to general intelligence, but deployments expose failures outside the benchmark. Which consequence could help produce an AI winter?",
          "seconds": 90,
          "choices": [
            "Success on one benchmark proves broad intelligence, so expectations no longer matter.",
            "The gap between the claims and demonstrated capability may erode confidence and funding.",
            "Failures outside the benchmark show that no AI technique can ever work.",
            "Researchers must discard every useful result produced by the system."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b11614"
        },
        {
          "id": "L00-C05",
          "core": true,
          "type": "MCQ",
          "slide": "winter2",
          "when": "after",
          "purpose": "Synthesis / compare eras",
          "stem": "Which account best explains the two AI winters discussed in this lecture?",
          "seconds": 90,
          "choices": [
            "One decisive paper proved that every AI approach was impossible.",
            "In each case, expectations met technical and economic limits; confidence and funding fell, but research continued.",
            "Hardware stopped improving, causing all AI research to end until the next boom.",
            "Both winters were planned pauses after AI systems had met their promises."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b11619"
        },
        {
          "id": "L00-C06",
          "core": true,
          "type": "MCQ",
          "slide": "gpt3",
          "when": "before",
          "purpose": "Prediction / distinguish mechanisms",
          "stem": "The same fixed language model receives two prompts. One gives only an instruction; the other also gives two input-output examples. The second follows the requested format more reliably. What is the best interpretation?",
          "seconds": 90,
          "choices": [
            "The examples permanently updated the model’s weights for all future users.",
            "Following the format proves that every fact in the response is correct.",
            "The examples changed the model’s context and guided this response; they did not by themselves retrain its weights.",
            "The examples changed the model’s software, so future prompts no longer matter."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b1161e"
        },
        {
          "id": "L00-C07",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Exit / connect eras",
          "stem": "Choose two milestones from different eras in this lecture. In two sentences, explain how the later milestone addressed a limitation or opportunity left by the earlier one, and name one limitation that still remained.",
          "seconds": 150,
          "choices": [],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa8fd64ee75ef7f05b11623"
        },
        {
          "id": "L00-O02",
          "core": false,
          "type": "MCQ",
          "slide": "alphago-transformers",
          "when": "after",
          "purpose": "Optional / synthesis",
          "stem": "AlphaGo combined learned components with search. Which conclusion is best supported by its success?",
          "seconds": 90,
          "choices": [
            "Learning made search unnecessary once enough games had been observed.",
            "Combining learning with structured search can be powerful on a well-defined task without proving general intelligence.",
            "Beating expert players shows that the same system can solve unrelated intellectual tasks.",
            "Once a system outperforms humans, the method and task boundaries no longer matter."
          ],
          "src": "https://app.wooclap.com/events/GMSPICB/questions/6aa90139d2f1e8b522d94339"
        }
      ]
    },
    {
      "pack": "03_Search_Part_1",
      "eventCode": "GLDXPMN",
      "questions": [
        {
          "id": "L01-C01",
          "core": true,
          "type": "MCQ",
          "slide": "paths-costs",
          "when": "before",
          "purpose": "Opening / compare objectives",
          "stem": "Three routes reach the same destination: P has road times 4 + 4, Q has 1 + 2 + 2, and R has 6 + 1 minutes. Which comparison of road count and total time is correct?",
          "seconds": 90,
          "choices": [
            "P and R tie for fewest roads; Q is fastest at 5 minutes.",
            "P and R tie for fewest roads; R is fastest at 1 minute.",
            "Q uses the fewest roads and is fastest at 5 minutes.",
            "P and R tie for fewest roads and must tie for fastest time."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3a94"
        },
        {
          "id": "L01-C02",
          "core": true,
          "type": "MCQ",
          "slide": "bfs-lab",
          "when": "before",
          "purpose": "Prediction / trace a queue",
          "stem": "A search removes the oldest waiting path and adds children at the back. Its queue is [B, C, D], next first. B is expanded, adding E then F; C is then expanded, adding H. No node is a goal. Which two nodes are selected next?",
          "seconds": 90,
          "choices": [
            "D, then E.",
            "E, then F.",
            "H, then D.",
            "D, then H."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3a99"
        },
        {
          "id": "L01-C03",
          "core": true,
          "type": "MCQ",
          "slide": "dfs-lab",
          "when": "before",
          "purpose": "Prediction / trace a stack",
          "stem": "A search removes the most recently added path. It pushes B, then C, then D onto an empty stack. After selecting D, it pushes J, then K. J and K have no children; K is then selected. No node is a goal. Which two nodes are selected next?",
          "seconds": 90,
          "choices": [
            "C, then B.",
            "C, then J.",
            "J, then B.",
            "J, then C."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3a9e"
        },
        {
          "id": "L01-C04",
          "core": true,
          "type": "MCQ",
          "slide": "ids-overhead",
          "when": "after",
          "purpose": "Check / distinguish guarantees",
          "stem": "In a finite tree, the only goals are G at depth 3 with path cost 12, and H at depth 4 with path cost 4. All edge costs are positive. Iterative deepening increases its limit from 0 by one each time and stops at its first goal. What does it return, and why?",
          "seconds": 120,
          "choices": [
            "H: positive edge costs make the deeper goal cheaper to find.",
            "H: iterative deepening compares total costs across all limits.",
            "G: the depth-3 pass reaches it before H is allowed; fewest edges need not mean lowest cost.",
            "G: the first goal found must have minimum cost whenever all edge costs are positive."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3aa3"
        },
        {
          "id": "L01-C05",
          "core": true,
          "type": "MCQ",
          "slide": "ucs-lab",
          "when": "before",
          "purpose": "Prediction / frontier versus solution cost",
          "stem": "Only these directed edges exist: S→G costs 9, S→A costs 2, A→G costs 8, S→B costs 4, and B→G costs 1. After expanding S, a search selects the waiting path with the lowest cost so far. Which path comes next, and which complete route is cheapest?",
          "seconds": 120,
          "choices": [
            "Next S→G; cheapest S→G, because a goal has already been discovered.",
            "Next S→B; cheapest S→B→G, because its final edge is cheapest.",
            "Next S→A; cheapest S→B→G, with total cost 5.",
            "Next S→A; cheapest S→A→G, because A is selected first."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3aa8"
        },
        {
          "id": "L01-O02",
          "core": false,
          "type": "MCQ",
          "slide": "graph-versus-tree",
          "when": "after",
          "purpose": "Optional / cycle versus duplicate",
          "stem": "The only directed edges are S→A, S→B, A→X and B→X. A search rejects a child only if its state already appears on that same path; it has no global visited set. What happens to S→A→X and S→B→X?",
          "seconds": 90,
          "choices": [
            "The second path is rejected as a cycle because X was reached on the first path.",
            "Both paths are rejected because a state may have only one parent.",
            "Both paths are kept: neither contains a cycle, though both end at X.",
            "The second path is automatically merged with the first by the path cycle check."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa9014ad2f1e8b522d96954"
        }
      ]
    },
    {
      "pack": "04_Search_Part_2",
      "eventCode": "GLDXPMN",
      "questions": [
        {
          "id": "L01-C06",
          "core": true,
          "type": "MCQ",
          "slide": "astar-scores",
          "when": "before",
          "purpose": "Prediction / compare frontier scores",
          "stem": "The frontier contains paths P, Q and R. Their costs so far g and remaining estimates h are: P (6, 1), Q (2, 4), R (4, 3). Greedy selects minimum h; A* selects minimum g + h. Which paths do they select next?",
          "seconds": 90,
          "choices": [
            "Both select P, because its remaining estimate is smallest.",
            "Both select Q, because its cost so far is smallest.",
            "Greedy selects P; A* selects Q, whose total estimate is 6.",
            "Greedy selects P; A* ties P and R at a total estimate of 7."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3aad"
        },
        {
          "id": "L01-C07",
          "core": true,
          "type": "MCQ",
          "slide": "graph-cautions",
          "when": "after",
          "purpose": "Check / reopen and propagate",
          "stem": "Graph A* has expanded X at cost g = 6 and found X→G with cost 3. Later it finds a route to X at g = 4. Its heuristic is admissible but inconsistent; G is the goal. Which action preserves the cheaper route through X?",
          "seconds": 120,
          "choices": [
            "Keep X closed: an admissible heuristic makes its first expansion final.",
            "Update X to g = 4, but do not revisit its outgoing edge; keep G at cost 9.",
            "Reopen X at g = 4, but keep G at cost 9 because a goal was already discovered.",
            "Update X’s cost and parent, reopen it, and propagate the improvement to G at cost 7."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3ab2"
        },
        {
          "id": "L01-C08",
          "core": true,
          "type": "MCQ",
          "slide": "branch-bound-lab",
          "when": "before",
          "purpose": "Prediction / lower bounds and equality",
          "stem": "Branch-and-bound already holds a complete route costing 6. Waiting path P has g = 4, h = 3; Q has g = 2, h = 4. The estimates are admissible and costs nonnegative. If the aim is to return one cheapest route, which paths may be pruned?",
          "seconds": 120,
          "choices": [
            "Only P: a lower bound equal to 6 must always be explored.",
            "Only Q: its remaining estimate is larger than P’s.",
            "Both P and Q: neither lower bound is below 6, and the saved route is retained.",
            "Neither: their costs so far are below 6, so both must be completed."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3ab7"
        },
        {
          "id": "L01-C09",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Exit / explain a guarantee",
          "stem": "A graph A* search uses an admissible but inconsistent heuristic and never reopens expanded states. Can its first selected goal be suboptimal? Explain using the reopening example, where cost 6 improves to 5, and state the repair.",
          "seconds": 120,
          "choices": [],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa8fdba099c5058e29a3abc"
        },
        {
          "id": "L01-O01",
          "core": false,
          "type": "MCQ",
          "slide": "admissibility",
          "when": "after",
          "purpose": "Optional / justify a relaxed bound",
          "stem": "A robot moves horizontally or vertically on a grid, one unit per move, and must avoid obstacles. Which proposed heuristic is guaranteed admissible for every reachable state?",
          "seconds": 90,
          "choices": [
            "The length of any legal route already found from that state to the goal.",
            "Manhattan distance plus 1, to compensate for possible obstacles.",
            "Twice Manhattan distance when the map contains many obstacles.",
            "Manhattan distance to the goal with the obstacles ignored."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa9014ad2f1e8b522d9694f"
        },
        {
          "id": "L01-O03",
          "core": false,
          "type": "MCQ",
          "slide": "consistency",
          "when": "after",
          "purpose": "Optional / test an edge condition",
          "stem": "An edge u→v costs 2. The heuristic values are h(u) = 5 and h(v) = 2; the current path to u has cost g = 3. After extending that path to v, how does its A* score f = g + h change, and is this edge consistent?",
          "seconds": 90,
          "choices": [
            "f rises from 8 to 9; the edge is consistent because the step costs 2.",
            "f falls from 8 to 7; the edge is consistent because its cost is positive.",
            "f stays at 8; the increase in g always exactly cancels the change in h.",
            "f falls from 8 to 7; the edge is inconsistent because 5 > 2 + 2."
          ],
          "src": "https://app.wooclap.com/events/GLDXPMN/questions/6aa9014ad2f1e8b522d96959"
        }
      ]
    },
    {
      "pack": "05_Constraints_Part_1",
      "eventCode": "JCKQKTX",
      "questions": [
        {
          "id": "L02-C01",
          "core": true,
          "type": "MCQ",
          "slide": "definition",
          "when": "before",
          "purpose": "Check / partial assignment and scope",
          "stem": "A, B and C each have domain {1,2,3}. The rules are A < B and B ≠ C. Only A = 2 is assigned. Which statement about this partial assignment is correct?",
          "seconds": 90,
          "choices": [
            "It already violates A < B, because B has no assigned value.",
            "It is a solution, because no rule has been violated yet.",
            "Neither rule is evaluable yet; one possible completion is B = 3, C = 1.",
            "Both rules are satisfied, because each has at least one possible supporting pair."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a758f"
        },
        {
          "id": "L02-C02",
          "core": true,
          "type": "MCQ",
          "slide": "dfs-lab",
          "when": "before",
          "purpose": "Prediction / trace a pruned branch",
          "stem": "X₁, X₂ and X₃ each have domain {0,1,2}. The rules are X₁ < 2, X₂ > 0 and X₃ < X₁. DFS assigns X₁ first and tries X₁ = 2. What can it prune immediately, without propagation?",
          "seconds": 90,
          "choices": [
            "All 9 completions of this branch: X₁ < 2 is already false.",
            "Only the 3 completions with X₂ = 0: X₃ is still unassigned.",
            "All 27 assignments: a false unary rule makes the whole CSP impossible.",
            "Nothing yet: every rule must wait until all three variables are assigned."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a7594"
        },
        {
          "id": "L02-C03",
          "core": true,
          "type": "MCQ",
          "slide": "gac-lab",
          "when": "before",
          "purpose": "Prediction / propagation to a fixed point",
          "stem": "A, B and C each start with domain {1,2,3,4}; the rules are A < B and B < C. Repeatedly remove values with no support in a rule, until no domain changes. What remains?",
          "seconds": 120,
          "choices": [
            "A = {1,2,3}, B = {2,3}, C = {2,3,4}.",
            "A = {1,2}, B = {2,3}, C = {3,4}.",
            "A = {1}, B = {2}, C = {3}: propagation chooses the smallest solution.",
            "A = {1,2,3}, B = {1,2,3,4}, C = {2,3,4}."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a7599"
        },
        {
          "id": "L02-C04",
          "core": true,
          "type": "MCQ",
          "slide": "consistent-unsat",
          "when": "before",
          "purpose": "Prediction / local support versus solution",
          "stem": "A, B and C each have domain {1,2}. The three separate binary rules are A = B, B = C and A ≠ C. What happens if we enforce arc consistency on each rule?",
          "seconds": 120,
          "choices": [
            "All domains become empty: arc consistency combines the two equalities into A = C.",
            "A = 1 is removed, but A = 2 remains as a solution.",
            "All values remain supported in each rule, although no total assignment satisfies all three.",
            "All values remain, which proves that a solution exists."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a759e"
        },
        {
          "id": "L02-O01",
          "core": false,
          "type": "MCQ",
          "slide": "ordering",
          "when": "after",
          "purpose": "Optional / justify value ordering",
          "stem": "We have already selected variable A. The only rule is A ≠ B, with dom(A) = {1,2} and dom(B) = {1,3}. Which value should least-constraining-value ordering try first, and why?",
          "seconds": 90,
          "choices": [
            "A = 1: it uses the smaller value and therefore removes fewer choices.",
            "A = 2: both values of B remain available, whereas A = 1 removes B = 1.",
            "A = 1: leaving B only one value is the aim of least-constraining-value ordering.",
            "Either value: A has two choices, so both must affect B equally."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa90155d2f1e8b522d97b6a"
        },
        {
          "id": "L02-O02",
          "core": false,
          "type": "MCQ",
          "slide": "requeue",
          "when": "after",
          "purpose": "Optional / trace a lost support",
          "stem": "The rules are A < B and B < C. Currently A = {1,2,3}, B = {2,3,4}, C = {3,4}. Checking B < C removes B = 4. When A < B is rechecked, which value of A loses its last support?",
          "seconds": 90,
          "choices": [
            "A = 1, because B = 1 is unavailable.",
            "A = 2, because B must use the same value as A.",
            "A = 3, because its only larger partner was B = 4.",
            "No value: A’s domain has not changed yet."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa90155d2f1e8b522d97b6f"
        }
      ]
    },
    {
      "pack": "06_Constraints_Part_2",
      "eventCode": "JCKQKTX",
      "questions": [
        {
          "id": "L02-C05",
          "core": true,
          "type": "MCQ",
          "slide": "split-lab",
          "when": "before",
          "purpose": "Prediction / independent split branches",
          "stem": "At a propagation fixed point, dom(X) = {1,2,3,4}. We split into X ∈ {1,2} and X ∈ {3,4}. Propagation makes Y’s domain empty in the first branch. To find every solution, what should happen next?",
          "seconds": 90,
          "choices": [
            "Reject the first branch; propagate the second using its own copy of the parent domains.",
            "Reject the whole CSP: an empty domain in either branch proves both impossible.",
            "Explore the second branch, carrying over Y’s empty domain from the first.",
            "Restore X to {1,2,3,4} in the second branch so that no value is missed."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a75a3"
        },
        {
          "id": "L02-C06",
          "core": true,
          "type": "MCQ",
          "slide": "local-intro",
          "when": "after",
          "purpose": "Check / score the whole candidate",
          "stem": "Three exams A, B and C use slots {1,2}. The only clash rules are A ≠ B and B ≠ C. Local search starts at (A,B,C) = (1,1,2) and changes only B to 2. How does the number of violated rules change?",
          "seconds": 90,
          "choices": [
            "It falls from 1 to 0: the clash between A and B disappears.",
            "It stays at 1: the clash moves from A–B to B–C.",
            "It rises from 1 to 2: both rules are now violated.",
            "The move is forbidden: local search cannot visit an assignment with a clash."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a75a8"
        },
        {
          "id": "L02-C07",
          "core": true,
          "type": "MCQ",
          "slide": "anneal-lab",
          "when": "before",
          "purpose": "Prediction / apply annealing acceptance",
          "stem": "An annealing move raises the conflict count from 1 to 3. For this move, acceptance probability is 0.61 at T = 4 and 0.02 at T = 0.5. Accept when a random draw u is below that probability. Using u = 0.40, what happens?",
          "seconds": 90,
          "choices": [
            "Accept at both temperatures, because every proposed move is allowed.",
            "Reject at both temperatures, because the conflict count increases.",
            "Accept only at T = 0.5: cooling makes uphill moves easier.",
            "Accept at T = 4; reject at T = 0.5. Cooling makes this uphill move less likely."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a75ad"
        },
        {
          "id": "L02-C08",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Exit / compare evidence from two solvers",
          "stem": "Solver A exhaustively explores all branches of a finite CSP using sound pruning and finds no solution. Solver B makes 10,000 local-search moves, with restarts, and finds no solution. Which can conclude that the CSP is unsatisfiable, and why? Answer in two sentences.",
          "seconds": 120,
          "choices": [],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa8fdea099c5058e29a75b2"
        },
        {
          "id": "L02-O03",
          "core": false,
          "type": "MCQ",
          "slide": "cooling",
          "when": "after",
          "purpose": "Optional / escape a plateau",
          "stem": "A local-search candidate has 1 conflict. Every one-variable neighbor has at least 1. One neighbor also has 1 conflict, and from it a move reaches 0. Which conclusion follows for strict improvement, which accepts only lower scores?",
          "seconds": 90,
          "choices": [
            "Strict improvement takes the equal-score move, then reaches 0.",
            "Strict improvement stops here; allowing the equal-score move could reach a solution in two steps.",
            "The current candidate is globally optimal because no immediate move improves it.",
            "A restart is guaranteed to reach the zero-conflict candidate on its next move."
          ],
          "src": "https://app.wooclap.com/events/JCKQKTX/questions/6aa90155d2f1e8b522d97b74"
        }
      ]
    },
    {
      "pack": "07_Intro_ML_Part_1",
      "eventCode": "JCBAAQM",
      "questions": [
        {
          "id": "L03-C01",
          "core": true,
          "type": "MCQ",
          "slide": "training-inference",
          "when": "before",
          "purpose": "Opening / distinguish stages",
          "stem": "A crop model predicts a new field’s yield without changing its parameters. Later, an optimizer updates those parameters using the measured yield. How should we describe these two stages?",
          "seconds": 90,
          "choices": [
            "Both are inference because the model family stays unchanged.",
            "Both are training because both stages use data.",
            "The prediction is training; the later parameter update is inference.",
            "The fixed-model prediction is inference; the parameter update is training."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d408"
        },
        {
          "id": "L03-C02",
          "core": true,
          "type": "MCQ",
          "slide": "regression-classification",
          "when": "after",
          "purpose": "Check / interpret the target",
          "stem": "One dataset records plant species as codes {0,1,2}; another records crop yield in kg. Both targets are numbers. Which task choice follows from what those targets mean?",
          "seconds": 90,
          "choices": [
            "Regression for both, because both targets are stored as numbers.",
            "Classification for species; regression for yield.",
            "Regression for species; classification for yield, because yield was measured.",
            "Classification for both, because each training example has a known target."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d40d"
        },
        {
          "id": "L03-C03",
          "core": true,
          "type": "MCQ",
          "slide": "mask-lab",
          "when": "before",
          "purpose": "Prediction / distinguish target from guess",
          "stem": "The recorded sentence is “The crop needs water”. We hide “water”; a model predicts the plausible word “sunlight”. Which statement about this self-supervised training pair is correct?",
          "seconds": 90,
          "choices": [
            "“Water” is the target; a plausible alternative can still disagree with this recorded target.",
            "“Sunlight” becomes the target because the model predicted it.",
            "Any plausible word automatically counts as the recorded correct target.",
            "A person must annotate a new target because the original word was hidden."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d412"
        },
        {
          "id": "L03-C04",
          "core": true,
          "type": "MCQ",
          "slide": "bandit-lab",
          "when": "before",
          "purpose": "Prediction / reason about uncertainty",
          "stem": "A bandit arm A rewarded 6 of 10 pulls, B rewarded 1 of 2, and C rewarded 0 of 1. Rewards are noisy. A rule now always picks A and never samples the other arms. What can go wrong?",
          "seconds": 120,
          "choices": [
            "The 6/10 rate establishes A’s true reward probability exactly, so no better arm can be missed.",
            "Early noisy results may hide a better arm; occasionally sampling other arms can reveal it.",
            "C’s one zero reward proves that it cannot be the best arm.",
            "Trying B instead guarantees a larger reward on the very next pull."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d417"
        },
        {
          "id": "L03-O01",
          "core": false,
          "type": "MCQ",
          "slide": "domain-shift",
          "when": "after",
          "purpose": "Optional / separate two learning issues",
          "stem": "A system learns from labeled scans at hospital A and unlabeled scans at hospital B. B uses a different scanner. Which interpretation is justified?",
          "seconds": 120,
          "choices": [
            "Using both pools can be semi-supervised learning, while the scanner difference introduces domain shift.",
            "Semi-supervised learning guarantees that both hospitals have the same input distribution.",
            "A scanner difference by itself proves the training labels are noisy.",
            "Adding unlabeled B scans automatically corrects every scanner-related performance difference."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa90164d2f1e8b522d99a9e"
        }
      ]
    },
    {
      "pack": "08_Intro_ML_Part_2",
      "eventCode": "JCBAAQM",
      "questions": [
        {
          "id": "L03-C05",
          "core": true,
          "type": "MCQ",
          "slide": "matrix",
          "when": "after",
          "purpose": "Check / construct a dataset",
          "stem": "60 field trials record fertilizer and soil moisture to predict yield. A trial ID is kept only for lookup. With one row per trial, which input/target representation is correct?",
          "seconds": 90,
          "choices": [
            "X has shape 60×3 because the lookup ID must also be a predictor; Y has 60 entries.",
            "X has shape 60×2 for the two predictors; Y has the 60 measured yields.",
            "X has shape 2×60 and Y has two entries, one per predictor.",
            "X has shape 60×3 including measured yield; Y repeats that same yield column."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d41c"
        },
        {
          "id": "L03-C06",
          "core": true,
          "type": "MCQ",
          "slide": "leakage",
          "when": "before",
          "purpose": "Prediction / detect evaluation leakage",
          "stem": "An engineer computes a feature mean from all 1,000 rows, uses it to scale the inputs, and only then splits into training and test sets. Test targets never enter fitting. Is the final test independent of model preparation?",
          "seconds": 120,
          "choices": [
            "Yes: preprocessing cannot leak information unless it uses test targets.",
            "Yes: a random split makes every earlier preparation step independent.",
            "Yes, provided the best model is also selected using the test score.",
            "No: test inputs influenced learned preprocessing; fit that preprocessing on training data only."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d421"
        },
        {
          "id": "L03-C07",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Exit / justify model selection and evaluation",
          "stem": "Two polynomial models have training/validation errors: degree 2 = (0.08, 0.10), degree 9 = (0.01, 0.35). Choose a model for new fields, justify your choice, and say which data should provide the final performance estimate.",
          "seconds": 150,
          "choices": [],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa8fe064c33f3f9df45d426"
        },
        {
          "id": "L03-O02",
          "core": false,
          "type": "MCQ",
          "slide": "hypothesis-space",
          "when": "after",
          "purpose": "Optional / distinguish θ from Θ",
          "stem": "We choose the family fθ(x)=ax²+bx+c, then fitting changes θ from (1,0,0) to (2,−1,0.5). What changed?",
          "seconds": 90,
          "choices": [
            "The family changed from quadratic to cubic.",
            "The polynomial degree was learned, but the coefficients stayed fixed.",
            "A new parameter space was required because a coefficient became negative.",
            "The parameter setting changed within the same Θ=ℝ³; allowing a different degree would change the family."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa90164d2f1e8b522d99aa3"
        },
        {
          "id": "L03-O03",
          "core": false,
          "type": "MCQ",
          "slide": "leakage",
          "when": "after",
          "purpose": "Optional / design a realistic evaluation",
          "stem": "A yield model is trained on fields A–D using data from 2021–2023. We want to predict yields in 2024 for new fields. Which test set best checks this?",
          "seconds": 120,
          "choices": [
            "2024 records from fields A–D.",
            "2024 records from different fields, E–H.",
            "2021–2023 records from different fields, E–H.",
            "Unused 2021–2023 records from fields A–D, selected at random."
          ],
          "src": "https://app.wooclap.com/events/JCBAAQM/questions/6aa90164d2f1e8b522d99aa8"
        }
      ]
    },
    {
      "pack": "09_Regression_Part_1",
      "eventCode": "RBCJRAP",
      "questions": [
        {
          "id": "L04-C01",
          "core": true,
          "type": "MCQ",
          "slide": "rss",
          "when": "after",
          "purpose": "Reasoning / residual cancellation",
          "stem": "Two observed responses are 2 and 4; a line predicts 3 for both. Residual = observed minus predicted. What does the zero sum of residuals tell us?",
          "seconds": 120,
          "choices": [
            "The fit is exact because its positive and negative errors sum to zero.",
            "The residual sum is zero, so RSS must also be zero.",
            "The residuals cancel, but RSS = 2: neither prediction is exact.",
            "The model overpredicts both cases, with RSS = 4."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d96b"
        },
        {
          "id": "L04-C02",
          "core": true,
          "type": "MCQ",
          "slide": "fit-lab",
          "when": "before",
          "purpose": "Reasoning / compare squared losses",
          "stem": "On the same three training cases, line A has residuals (0, 0, 3), and line B has (2, 2, 0). Which line does ordinary least squares prefer?",
          "seconds": 120,
          "choices": [
            "Line B: its RSS is 8, compared with 9 for line A.",
            "Line A: it predicts two of the three cases exactly.",
            "Line A: its signed residual sum is smaller.",
            "They tie because both have a residual equal to zero."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d970"
        },
        {
          "id": "L04-C03",
          "core": true,
          "type": "MCQ",
          "slide": "r2",
          "when": "after",
          "purpose": "Reasoning / interpret a negative held-out score",
          "stem": "On held-out data, a model has RSS = 50 and the mean-response baseline has TSS = 40. Using R² = 1 − RSS/TSS, which interpretation is correct?",
          "seconds": 120,
          "choices": [
            "R² = −0.25: the model is worse than that baseline on these data.",
            "R² = 0.25: the model explains one quarter of the variation.",
            "A negative value proves that the regression code is incorrect.",
            "R² is undefined whenever RSS is greater than TSS."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d975"
        },
        {
          "id": "L04-C04",
          "core": true,
          "type": "MCQ",
          "slide": "polynomial",
          "when": "after",
          "purpose": "Reasoning / linearity in coefficients",
          "stem": "Consider ŷ = β₀ + β₁x + β₂x². The inputs are known and only the three β coefficients are fitted. Why can this use ordinary linear least squares?",
          "seconds": 120,
          "choices": [
            "Because every quadratic curve is also a straight line in x.",
            "Because squaring x eliminates the need to estimate β₂.",
            "Because 1, x and x² are known features, each multiplied by one unknown coefficient.",
            "Because any function of x and β is linear once the data are recorded."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d97a"
        },
        {
          "id": "L04-C05",
          "core": true,
          "type": "MCQ",
          "slide": "overfit-lab",
          "when": "before",
          "purpose": "Reasoning / model selection and evaluation",
          "stem": "On the same split, degree 1 has training/validation RMSE (0.10, 0.12); degree 15 has (0.04, 0.30). What is the best next decision for prediction?",
          "seconds": 120,
          "choices": [
            "Choose degree 15 because its training error is smaller.",
            "Choose degree 15 because more coefficients guarantee better generalization.",
            "Use the final test set repeatedly until one degree has the smallest score.",
            "Prefer degree 1 using validation evidence, then assess the fixed choice on an untouched test set."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d97f"
        },
        {
          "id": "L04-O01",
          "core": false,
          "type": "MCQ",
          "slide": "line",
          "when": "after",
          "purpose": "Reasoning / rescale an input",
          "stem": "A toy model predicts yield = 2 + 3x, where x is fertilizer in kilograms. We express the same input as z = 1000x grams. Which model gives exactly the same predictions?",
          "seconds": 120,
          "choices": [
            "Yield = 2000 + 3000z.",
            "Yield = 2 + 3000z.",
            "Yield = 0.002 + 3z.",
            "Yield = 2 + 0.003z."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa90172f68598b6f2411259"
        }
      ]
    },
    {
      "pack": "10_Regression_Part_2",
      "eventCode": "RBCJRAP",
      "questions": [
        {
          "id": "L04-C06",
          "core": true,
          "type": "MCQ",
          "slide": "bias-lab",
          "when": "after",
          "purpose": "Reasoning / separate bias from variance",
          "stem": "At one fixed input, the true mean is 2. Across repeated training samples a method predicts 1 or 3 equally often. Which description is correct?",
          "seconds": 120,
          "choices": [
            "Zero bias and zero variance: averaging to 2 makes every fit correct.",
            "Zero bias but nonzero variance: the mean prediction is right, while individual fits move.",
            "Nonzero bias but zero variance: each fitted prediction differs from 2.",
            "Both bias and variance are zero once fresh response noise is removed."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d984"
        },
        {
          "id": "L04-C07",
          "core": true,
          "type": "MCQ",
          "slide": "uncertainty-lab",
          "when": "after",
          "purpose": "Reasoning / interpret a null probability",
          "stem": "An observational regression gives a two-sided slope p-value of 0.03. Which statement matches what that number means?",
          "seconds": 120,
          "choices": [
            "There is a 3% probability that the true slope is zero.",
            "If the zero-slope null and assumptions held, statistics at least this extreme would occur with probability 3%.",
            "There is a 97% probability that changing the predictor causes a change in the response.",
            "The slope must be large enough to matter in practice because 0.03 is below 0.05."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d989"
        },
        {
          "id": "L04-C08",
          "core": true,
          "type": "MCQ",
          "slide": "adjustment-lab",
          "when": "after",
          "purpose": "Reasoning / interpret adjustment",
          "stem": "An ice-cream coefficient is positive with p = 0.001. After adding temperature, it is smaller with p = 0.40. What may we conclude?",
          "seconds": 120,
          "choices": [
            "The conditional association is weaker; a shared-temperature explanation is plausible, but causality is not settled.",
            "The new p-value proves that ice cream has exactly zero causal effect.",
            "The original significant coefficient proves a direct causal effect despite the adjustment.",
            "The coefficient must stay unchanged when a correlated predictor is added."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d98e"
        },
        {
          "id": "L04-C09",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Reasoning / connect fit, evaluation and causality",
          "stem": "Degree 1 has training/validation RMSE (0.20, 0.22); degree 9 has (0.02, 0.60). Recommend a degree, name the data for final assessment, and explain why a significant slope would not prove causation.",
          "seconds": 120,
          "choices": [],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa8fe5d4c33f3f9df46d993"
        },
        {
          "id": "L04-O02",
          "core": false,
          "type": "MCQ",
          "slide": "interval",
          "when": "after",
          "purpose": "Reasoning / compare interval evidence",
          "stem": "Two studies report 95% slope intervals A: [0.2, 0.6] and B: [−0.1, 0.9], both centered at 0.4. Under the classical model, which interpretation is justified?",
          "seconds": 120,
          "choices": [
            "B estimates a larger slope because its upper limit is higher.",
            "A proves causation because its interval excludes zero.",
            "A is more precise and excludes zero; B is less precise and does not rule out a zero slope.",
            "The true slope has a 95% probability of being exactly 0.4 in each study."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa90172f68598b6f241125e"
        },
        {
          "id": "L04-O03",
          "core": false,
          "type": "MCQ",
          "slide": "multiple",
          "when": "after",
          "purpose": "Reasoning / recognize dependent features",
          "stem": "A price model includes an intercept, area in m², and the same area in cm² (= 10,000 × area in m²). What happens to ordinary least-squares coefficients?",
          "seconds": 120,
          "choices": [
            "They need not be unique because the area columns are dependent; a least-squares fit still exists.",
            "No least-squares solution can exist because XᵀX is singular.",
            "The added area column guarantees strictly smaller training RSS.",
            "Changing the area unit creates an independent new predictor."
          ],
          "src": "https://app.wooclap.com/events/RBCJRAP/questions/6aa90172f68598b6f2411263"
        }
      ]
    },
    {
      "pack": "11_Classification_Part_1",
      "eventCode": "LQMJZRC",
      "questions": [
        {
          "id": "L05-C01",
          "core": true,
          "type": "MCQ",
          "slide": "classification",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "Email classes are coded billing = 0, delivery = 1 and technical = 2. A regression predicts 1.4. Which interpretation is best?",
          "seconds": 120,
          "choices": [
            "Round 1.4 to delivery because the codes define numerical distances.",
            "The codes are arbitrary labels. Estimate class probabilities rather than assuming meaningful distances between codes.",
            "Technical cases are twice as severe as delivery cases.",
            "Changing the codes would turn the task into regression."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472d89"
        },
        {
          "id": "L05-C02",
          "core": true,
          "type": "MCQ",
          "slide": "bayes-error",
          "when": "before",
          "purpose": "Apply the concept to a concrete case",
          "stem": "For 100 comparable cases, the true class-1 probability is 0.7. With equal error costs, what does the optimal Bayes classifier achieve on average?",
          "seconds": 120,
          "choices": [
            "No errors, because the true probabilities are known.",
            "About 70 errors, because class 1 occurs most often.",
            "About 30 errors; no rule using the same information has lower expected 0–1 error.",
            "Fewer errors by always choosing the less frequent class."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472d8e"
        },
        {
          "id": "L05-C03",
          "core": true,
          "type": "MCQ",
          "slide": "bayes-example",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "Among 1,000 emails, 100 are spam. The word “offer” appears in 60 spam emails and 90 ordinary emails. What is P(spam | “offer”)?",
          "seconds": 120,
          "choices": [
            "60/(60 + 90) = 40%.",
            "60/100 = 60%.",
            "100/1,000 = 10%.",
            "90/(60 + 90) = 60%."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472d93"
        },
        {
          "id": "L05-C04",
          "core": true,
          "type": "MCQ",
          "slide": "independence",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "Within class 1, P(A)=0.8 and P(B)=0.5, but P(A and B)=0.5. Naive Bayes would use 0.8 × 0.5 = 0.4. What does this mismatch show?",
          "seconds": 120,
          "choices": [
            "The features must be independent when all classes are pooled.",
            "The class priors must be equal.",
            "Conditional independence fails within this class, so multiplying the feature likelihoods misstates their joint evidence.",
            "Every label predicted by Naive Bayes must be wrong."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472d98"
        },
        {
          "id": "L05-C05",
          "core": true,
          "type": "MCQ",
          "slide": "logistic-lab",
          "when": "before",
          "purpose": "Apply the concept to a concrete case",
          "stem": "A fixed model gives probabilities (0.15, 0.35, 0.60, 0.90) for true labels (0, 1, 0, 1). Lower the positive threshold from 0.50 to 0.30. What changes?",
          "seconds": 120,
          "choices": [
            "The probabilities increase for every observation.",
            "True positives stay at 1 and false positives fall to 0.",
            "The model must be retrained before making new decisions.",
            "True positives rise from 1 to 2, false positives stay at 1, and the probabilities remain unchanged."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472d9d"
        },
        {
          "id": "L05-C06",
          "core": true,
          "type": "MCQ",
          "slide": "likelihood-intuition",
          "when": "before",
          "purpose": "Apply the concept to a concrete case",
          "stem": "Two labels are (1, 0). Model A predicts class-1 probabilities (0.9, 0.9); model B predicts (0.6, 0.4). Assuming independent outcomes, which has greater likelihood for the observed labels?",
          "seconds": 120,
          "choices": [
            "A, because its two probabilities are larger.",
            "B: its likelihood is 0.36, four times A’s likelihood of 0.09.",
            "They tie because each predicts one positive probability above 0.5.",
            "A: its likelihood is 0.81, versus 0.24 for B."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472da2"
        },
        {
          "id": "L05-O01",
          "core": false,
          "type": "MCQ",
          "slide": "bayes-rule",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "P(class 1 | x)=0.30. A false positive costs 1 and a false negative costs 4; correct decisions cost 0. Which decision minimizes expected loss?",
          "seconds": 120,
          "choices": [
            "Predict 0 because 0.30 is below 0.50.",
            "Predict 0 because its expected loss is 0.30.",
            "Both decisions have the same expected loss.",
            "Predict 1: its expected loss is 0.70, versus 1.20 for predicting 0."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa9017cd2f1e8b522d9c1c6"
        },
        {
          "id": "L05-O02",
          "core": false,
          "type": "MCQ",
          "slide": "feature-distributions",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "A categorical feature has 3 possible values. In a class with 5 training cases, one value is never observed. With additive smoothing α=1, what probability is assigned to that value?",
          "seconds": 120,
          "choices": [
            "(0 + 1)/(5 + 3) = 1/8.",
            "(0 + 1)/(5 + 1) = 1/6.",
            "0/5 = 0.",
            "1/3, regardless of the other observed counts."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa9017cd2f1e8b522d9c1cb"
        }
      ]
    },
    {
      "pack": "12_Classification_Part_2",
      "eventCode": "LQMJZRC",
      "questions": [
        {
          "id": "L05-C07",
          "core": true,
          "type": "MCQ",
          "slide": "neighbors-lab",
          "when": "before",
          "purpose": "Apply the concept to a concrete case",
          "stem": "The 3 nearest neighbors have (class, distance): (0, 0.1), (1, 0.5), (1, 0.6). What do uniform and inverse-distance voting predict?",
          "seconds": 120,
          "choices": [
            "Both predict 1 because two of the three labels are 1.",
            "Both predict 0 because the closest point has label 0.",
            "Uniform predicts 0, while inverse-distance predicts 1.",
            "Uniform predicts 1, while inverse-distance predicts 0 because weight 10 exceeds 2 + 1/0.6."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472da7"
        },
        {
          "id": "L05-C08",
          "core": true,
          "type": "MCQ",
          "slide": "validation-lab",
          "when": "before",
          "purpose": "Apply the concept to a concrete case",
          "stem": "K=1 gives 100% training and 60% validation accuracy. K=9 gives 85% training and 80% validation accuracy. Which next step best estimates generalization after selecting K?",
          "seconds": 120,
          "choices": [
            "Choose K=1 because training accuracy is perfect.",
            "Try many K values on the test set and report the best test result.",
            "Choose K=9 using validation, fix the procedure, then assess it on the untouched test set.",
            "Average training and validation accuracy and skip the test set."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472dac"
        },
        {
          "id": "L05-C09",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Connect class imbalance, decisions and validation",
          "stem": "A message classifier predicts “ordinary” for all 100 messages: 98 ordinary and 2 urgent. It reports 98% accuracy. Explain what this hides, how you would choose K or a decision threshold, and which observations should provide the final assessment.",
          "seconds": 180,
          "choices": [],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa8fe9b4c33f3f9df472db1"
        },
        {
          "id": "L05-O03",
          "core": false,
          "type": "MCQ",
          "slide": "regression-lab",
          "when": "after",
          "purpose": "Apply the concept to a concrete case",
          "stem": "A KNN regressor selects targets 2, 6 and 10 with weights 2, 1 and 1. What prediction does the weighted-neighbor mean return?",
          "seconds": 120,
          "choices": [
            "6, because KNN always takes the ordinary mean.",
            "20, because weights multiply the targets.",
            "4, because only the largest weight matters.",
            "(2×2 + 1×6 + 1×10)/(2 + 1 + 1) = 5."
          ],
          "src": "https://app.wooclap.com/events/LQMJZRC/questions/6aa9017cd2f1e8b522d9c1d0"
        }
      ]
    },
    {
      "pack": "13_Classification_Part_3",
      "eventCode": "LQCRNNR",
      "questions": [
        {
          "id": "L06-C01",
          "core": true,
          "type": "MCQ",
          "slide": "threshold-lab",
          "when": "before",
          "purpose": "Prediction / threshold transfer",
          "stem": "A neuron adds two binary inputs and predicts 1 when their sum is at least b. It starts with b = 1.9 and then switches to b = 1. Which predictions change?",
          "seconds": 90,
          "choices": [
            "Only (1, 1) changes from 1 to 0.",
            "Only (0, 0) changes from 0 to 1.",
            "Both (0, 1) and (1, 0) change from 0 to 1.",
            "(0, 1), (1, 0), and (1, 1) all change from 0 to 1."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1f90"
        },
        {
          "id": "L06-C02",
          "core": true,
          "type": "MCQ",
          "slide": "perceptron-question-formulas",
          "when": "after",
          "purpose": "Check / trace a perceptron update",
          "stem": "A perceptron sees an example with features (2, −1) and true label 1. Its score is −7, so it predicts 0. The bias uses a constant input of 1. After one standard update with learning rate 1, what are the new score and prediction for that same example?",
          "seconds": 120,
          "choices": [
            "Score −2, prediction 0.",
            "Score +1, prediction 1.",
            "Score −13, prediction 0.",
            "Score −1, prediction 0."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1f95"
        },
        {
          "id": "L06-C03",
          "core": true,
          "type": "MCQ",
          "slide": "training-lab",
          "when": "before",
          "purpose": "Prediction / interpret two training passes",
          "stem": "Two perceptron runs each make one full pass through the same four examples. Run A gets the first three right, then makes an update on the last. Run B gets all four right and makes no updates. What can you conclude about the final weights?",
          "seconds": 90,
          "choices": [
            "Run B's final weights classify all four correctly. Run A's final weights need a fresh check.",
            "Run B's final weights classify all four correctly. Run A's final weights must still misclassify the last point.",
            "Run A's final weights classify the first three correctly. Run B's final weights classify all four correctly.",
            "Run A's final weights classify all four correctly. Run B needs another pass to establish that."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1f9a"
        },
        {
          "id": "L06-C04",
          "core": true,
          "type": "MCQ",
          "slide": "xor-lab",
          "when": "before",
          "purpose": "Prediction / reason about linear separability",
          "stem": "For XOR, only (1, 0) and (0, 1) should have label 1. A perceptron uses score s = w₀ + w₁x₁ + w₂x₂ and predicts 1 when s ≥ 0. Assume it predicts the labels of (0, 0), (1, 0), and (0, 1) correctly. What must happen at (1, 1)?",
          "seconds": 120,
          "choices": [
            "Its score must be negative because the score at (0, 0) is negative.",
            "Its score must be positive because w₁ ≥ −w₀, w₂ ≥ −w₀, and w₀ < 0.",
            "Its score must be zero because each of the single-switch cases reaches exactly zero.",
            "Its score can be negative or positive depending on how long the perceptron trains."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1f9f"
        }
      ]
    },
    {
      "pack": "14_Classification_Part_4",
      "eventCode": "LQCRNNR",
      "questions": [
        {
          "id": "L06-C05",
          "core": true,
          "type": "MCQ",
          "slide": "distance",
          "when": "before",
          "purpose": "Prediction / intuition",
          "stem": "A point lies very close to a classifier’s dividing line. What could a small change to that point’s measured features do?",
          "seconds": 90,
          "choices": [
            "Guarantee that its class prediction stays the same.",
            "Remove the need for a dividing line.",
            "Move it across the line and change its predicted class.",
            "Force every other point to change class too."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1fa4"
        },
        {
          "id": "L06-C06",
          "core": true,
          "type": "MCQ",
          "slide": "soft-margin",
          "when": "after",
          "purpose": "Check / core understanding",
          "stem": "Why does a soft-margin SVM allow some training points to violate the margin?",
          "seconds": 90,
          "choices": [
            "Its goal is to misclassify every point.",
            "Real data may overlap or contain noise, so a perfect separation can be too rigid.",
            "It ignores all training labels.",
            "Allowing a violation guarantees perfect predictions on future data."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1fa9"
        },
        {
          "id": "L06-O01",
          "core": false,
          "type": "MCQ",
          "slide": "soft-margin",
          "when": "after",
          "purpose": "Optional / basic extension",
          "stem": "For an SVM, can a correctly classified point still lie too close to the boundary to satisfy the desired margin?",
          "seconds": 90,
          "choices": [
            "Yes. A point can be on the correct side but still inside the margin.",
            "No. Every correct prediction must be far from the boundary.",
            "No. Only misclassified points have a distance to the boundary.",
            "Yes, but only when the model has no features."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa90189f68598b6f241330a"
        }
      ]
    },
    {
      "pack": "15_Classification_Part_5",
      "eventCode": "LQCRNNR",
      "questions": [
        {
          "id": "L06-C07",
          "core": true,
          "type": "MCQ",
          "slide": "lift-lab",
          "when": "before",
          "purpose": "Prediction / intuition",
          "stem": "Use height z = x₁² + x₂². Class −1 has points (1, 1) and (−1, 0). Class +1 has (0, 2) and (−2, 1). Assign class +1 above the plane z = t. Which threshold separates all four points?",
          "seconds": 90,
          "choices": [
            "t = 1.5",
            "t = 3",
            "t = 4.5",
            "t = 5.5"
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1fae"
        },
        {
          "id": "L06-C08",
          "core": true,
          "type": "MCQ",
          "slide": "kernel-replacement",
          "when": "after",
          "purpose": "Prediction / intuition",
          "stem": "A kernel SVM uses s(x) = Σᵢ aᵢyᵢκ(xᵢ, x) + w₀. Its two support vectors have (aᵢ, yᵢ) = (0.5, +1) and (0.5, −1). Their kernel values with x are 3 and 4, respectively. The bias is 0.25. What are the score and predicted class?",
          "seconds": 90,
          "choices": [
            "−0.50, class −1",
            "3.75, class +1",
            "−0.25, class −1",
            "0.25, class +1"
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1fb3"
        },
        {
          "id": "L06-C09",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Exit / one takeaway",
          "stem": "A classifier uses only height z = x₁² + x₂². Two points, (1, 1) and (−1, −1), have opposite labels. Explain why no threshold on z can separate them. Name one feature you could add that distinguishes these two points.",
          "seconds": 120,
          "choices": [],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa8fec9f68598b6f23c1fb8"
        },
        {
          "id": "L06-O02",
          "core": false,
          "type": "MCQ",
          "slide": "dual",
          "when": "after",
          "purpose": "Optional / basic extension",
          "stem": "Four training points have labels (+1, +1, −1, −1). The hard-margin dual requires every aᵢ ≥ 0 and Σᵢ aᵢyᵢ = 0. Which multiplier vector satisfies both constraints?",
          "seconds": 90,
          "choices": [
            "(0.50, 0.25, 0.50, 0)",
            "(0.50, 0.25, 1.00, −0.25)",
            "(0.50, 0.25, 0.75, 0)",
            "(0.50, 0, 0.25, 0)"
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa90189f68598b6f241330f"
        },
        {
          "id": "L06-O03",
          "core": false,
          "type": "MCQ",
          "slide": "summary",
          "when": "after",
          "purpose": "Optional / basic extension",
          "stem": "On the same data split, a linear SVM scores 94% on training and 91% on validation. An RBF SVM scores 100% on training and 84% on validation. If validation accuracy is your selection criterion, what should you do next?",
          "seconds": 90,
          "choices": [
            "Select the linear SVM and evaluate it on the untouched test set.",
            "Select the RBF SVM because it fits the training data better.",
            "Evaluate both on the test set and choose whichever scores higher there.",
            "Choose the RBF SVM and tune it against the final test set."
          ],
          "src": "https://app.wooclap.com/events/LQCRNNR/questions/6aa90189f68598b6f2413314"
        }
      ]
    },
    {
      "pack": "15_Clustering_Part_1",
      "eventCode": "IZOXLUG",
      "questions": [
        {
          "id": "L07-C01",
          "core": true,
          "type": "MCQ",
          "slide": "unlabeled",
          "when": "before",
          "purpose": "Choose features for a clustering goal",
          "stem": "A repair shop wants to group unlabeled service calls so each group can share a troubleshooting guide. One grouping uses customer location and call time. Another uses error codes and reported symptoms. Which is the better starting point, and why?",
          "seconds": 95,
          "choices": [
            "Use location and time: groups of similar calls should contain about the same number of records.",
            "Use whichever grouping has more groups: finer detail always makes better guides.",
            "Use errors and symptoms: calls with similar technical problems are more likely to need the same checks.",
            "Use all four equally: adding features always makes clusters more useful."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b5d"
        },
        {
          "id": "L07-C02",
          "core": true,
          "type": "MCQ",
          "slide": "kmeans-lab",
          "when": "before",
          "purpose": "Trace one K-means iteration",
          "stem": "Four observations on a line have values 0, 2, 4 and 9. K-means starts with centers at 0 and 6. Assign each observation to its nearest center, then update both centers. What are the two new centers, from left to right?",
          "seconds": 100,
          "choices": [
            "1 and 6.5",
            "0 and 6",
            "2 and 6.5",
            "2.5 and 9"
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b62"
        },
        {
          "id": "L07-C03",
          "core": true,
          "type": "MCQ",
          "slide": "choose-k",
          "when": "before",
          "purpose": "Choose K from diminishing returns",
          "stem": "For K = 2, 3, 4 and 5, the best squared-distance totals you found are 120, 61, 54 and 50. You want a compact summary and plan to stop adding clusters once the improvements become small. Which choice best follows that rule?",
          "seconds": 95,
          "choices": [
            "K = 2, because a compact summary always uses the smallest K tried.",
            "K = 3, because the drop is 59 up to K = 3, then only 7 and 4.",
            "K = 4, because the next improvement of 4 is the smallest observed drop.",
            "K = 5, because it has the smallest squared-distance total."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b67"
        },
        {
          "id": "L07-C04",
          "core": true,
          "type": "MCQ",
          "slide": "silhouette-lab",
          "when": "before",
          "purpose": "Compute and interpret a silhouette",
          "stem": "For a point, the average distance to the rest of its own cluster is 6. Its average distance to the nearest alternative cluster is 4. What is its silhouette score, and what does the sign tell you?",
          "seconds": 105,
          "choices": [
            "+1/3. Its own cluster is closer on average.",
            "−1/2. The alternative cluster is closer on average.",
            "−1/3. Its own cluster is closer on average.",
            "−1/3. The alternative cluster is closer on average."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b6c"
        },
        {
          "id": "L07-O01",
          "core": false,
          "type": "MCQ",
          "slide": "update",
          "when": "after",
          "purpose": "Connect a centroid update to the objective",
          "stem": "A K-means cluster currently contains points 1, 2 and 6 on a line. Its old center is 2. Hold the assignments fixed and update the center. What is the new center, and how does this cluster's sum of squared distances change?",
          "seconds": 105,
          "choices": [
            "Center 2. The sum stays at 17.",
            "Center 3. The sum rises from 14 to 17.",
            "Center 3. The sum falls from 5 to 4.",
            "Center 3. The sum falls from 17 to 14."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa90192a9ab4759acaaa117"
        }
      ]
    },
    {
      "pack": "16_Clustering_Part_2",
      "eventCode": "IZOXLUG",
      "questions": [
        {
          "id": "L07-C05",
          "core": true,
          "type": "MCQ",
          "slide": "gmm-lab",
          "when": "before",
          "purpose": "Compare mixture responsibilities",
          "stem": "A Gaussian mixture has two components, A and B. Their mixture weights are 0.75 and 0.25. At the observed point, their densities are 0.20 and 0.40, respectively. What are the probabilities that the point belongs to A and B, given its location?",
          "seconds": 110,
          "choices": [
            "A: 0.60, B: 0.40",
            "A: 0.33, B: 0.67",
            "A: 0.75, B: 0.25",
            "A: 0.15, B: 0.10"
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b71"
        },
        {
          "id": "L07-C06",
          "core": true,
          "type": "MCQ",
          "slide": "em-limits",
          "when": "before",
          "purpose": "Compare two EM runs",
          "stem": "Two EM runs fit the same Gaussian mixture model to the same data. They start from different parameters and both stop after the log-likelihood stabilizes. Run A ends at −128 and Run B at −105. If your criterion is training log-likelihood, what can you conclude?",
          "seconds": 100,
          "choices": [
            "Prefer Run A: −128 has the larger absolute value.",
            "Prefer Run B among these runs. Other starting values could still give a higher log-likelihood.",
            "The runs are tied because both reached the stopping criterion.",
            "Prefer Run B. Agreement with the stopping criterion proves it reached the global maximum."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b76"
        }
      ]
    },
    {
      "pack": "17_Clustering_Part_3",
      "eventCode": "IZOXLUG",
      "questions": [
        {
          "id": "L07-C07",
          "core": true,
          "type": "MCQ",
          "slide": "hierarchy-lab",
          "when": "before",
          "purpose": "Compare the next merge under three linkage rules",
          "stem": "In hierarchical clustering, A and B have merged. The remaining clusters are {C} and {D}. The Euclidean distances are AC = 4.24, BC = 3.16, AD = 7.62, BD = 7.07 and CD = 4.00. Which clusters merge next under single, complete and average linkage?",
          "seconds": 115,
          "choices": [
            "All three merge {A, B} with {C}.",
            "Single and average merge {A, B} with {C}. Complete merges {C} with {D}.",
            "Single merges {A, B} with {C}. Complete and average merge {C} with {D}.",
            "All three merge {C} with {D}."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b7b"
        },
        {
          "id": "L07-O03",
          "core": false,
          "type": "MCQ",
          "slide": "hierarchy-limits",
          "when": "after",
          "purpose": "Compare fixed-height cuts with a fixed cluster count",
          "stem": "Two dendrograms for the same four points have merge heights (1, 2, 6) and (1, 4, 6). A cut includes all merges at or below its height. How many clusters does each tree give at height 3, and which cut gives two clusters in both?",
          "seconds": 105,
          "choices": [
            "At 3, both trees give two clusters. A cut at 2.5 gives two in both.",
            "At 3, the first gives three and the second gives two. A cut at 4.5 gives two in both.",
            "At 3, the first gives two and the second gives three. A cut at 2.5 gives two in both.",
            "At 3, the first gives two and the second gives three. A cut at 4.5 gives two in both."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa90192a9ab4759acaaa121"
        }
      ]
    },
    {
      "pack": "18_Feature_Analysis_Part_1",
      "eventCode": "IZOXLUG",
      "questions": [
        {
          "id": "L07-C12",
          "core": true,
          "type": "MCQ",
          "slide": "feature-space-6d",
          "when": "after",
          "purpose": "Which features keep the information?",
          "stem": "Each machine run is stored as four features: peak temperature, idle temperature, the difference (peak minus idle), and the average of peak and idle. Run A has a peak of 80 and an idle temperature of 50. Run B has a peak of 76 and an idle temperature of 46. Which statement is correct?",
          "seconds": 105,
          "choices": [
            "Only the peak and idle temperatures count as entries in the original vector. Both runs have the same difference.",
            "Each original vector has four entries. The two runs have different differences between peak and idle.",
            "Each original vector has four entries. Both runs have the same difference. With the difference and average together, you can recover the peak and idle temperatures.",
            "Each original vector has four entries. The difference and average tell the runs apart. To recover both temperatures, you still need one of the original readings."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b167ba54a78d3e682bb5203"
        },
        {
          "id": "L07-C17",
          "core": true,
          "type": "MCQ",
          "slide": "space-basis",
          "when": "after",
          "purpose": "Recognize bases of the 2D plane",
          "stem": "Which drawings show a basis for the 2D plane? Choose one combination.",
          "seconds": 75,
          "choices": [
            "Drawing C only.",
            "Drawings A and C.",
            "Drawings A, C and D.",
            "Drawings A, C and E."
          ],
          "illustration": {
            "src": "../_shared/clustering/images/basis-quiz.png",
            "alt": "Five drawings. A has two upward-left arrows at distinct angles. B has one arrow. C has one upward and one rightward arrow. D has two opposite arrows on the same line. E has three arrows pointing in distinct directions."
          },
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b17c8474de45b78ce1b683c"
        },
        {
          "id": "L07-C13",
          "core": true,
          "type": "MCQ",
          "slide": "eigen-recap",
          "when": "after",
          "purpose": "Recognize an eigenvector by its direction",
          "stem": "A matrix A sends the arrow (1, 0) to (2, 1). Is (1, 0) an eigenvector of A?",
          "seconds": 60,
          "choices": [
            "Yes. Its first coordinate doubled, so the eigenvalue is 2.",
            "Yes. Its output is nonzero.",
            "No. The output is not parallel to the input arrow.",
            "No. An eigenvector would have to remain exactly (1, 0)."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b167ba7bff3e70f945d6620"
        },
        {
          "id": "L07-C11",
          "core": true,
          "type": "MCQ",
          "slide": "rotated-lab",
          "when": "after",
          "purpose": "Find the main direction of a diagonal cloud",
          "stem": "The parcel measurements form a diagonal cloud. How could we find the single direction that best captures its spread?",
          "seconds": 75,
          "choices": [
            "Compute the variance of each original feature and use whichever feature axis has the larger variance.",
            "Project onto different unit directions and choose the one with the largest variance of the projected values.",
            "Divide each feature by its mean and use the direction from the origin to the new mean.",
            "Use Bayes’ rule to assign points to clusters and follow the most probable cluster."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b16736fbff3e70f945516ac"
        },
        {
          "id": "L07-C14",
          "core": true,
          "type": "MCQ",
          "slide": "unit-length",
          "when": "after",
          "purpose": "Explain the unit-length constraint in PCA",
          "stem": "Projecting onto a unit vector gives a variance of 2. You replace the vector with one twice as long, pointing in exactly the same direction. What changes?",
          "seconds": 75,
          "choices": [
            "The variance stays at 2 because the direction stays fixed.",
            "The variance rises to 4 because every score doubles.",
            "The variance rises to 8, so the direction captures a different trend.",
            "The variance rises to 8 because distances from the score mean double and their squares quadruple."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b167ba82a59029604cad8b0"
        },
        {
          "id": "L07-C08",
          "core": true,
          "type": "MCQ",
          "slide": "pca-component-order",
          "when": "after",
          "purpose": "Compare the variance retained by PCA directions",
          "stem": "A centered dataset has variance 9 along feature 1, variance 1 along feature 2, and zero covariance. Project onto a unit direction. Which choice is the first principal component, and how much variance does it retain compared with the 45° direction?",
          "seconds": 115,
          "choices": [
            "Feature 1: it retains 9, compared with 5 along the diagonal.",
            "The 45° direction: it retains 10 because it combines both feature variances.",
            "Feature 2: it retains 1, which is best because less variation remains.",
            "Feature 1: it retains 9, but the diagonal also retains 9 because covariance is zero."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b80"
        }
      ]
    },
    {
      "pack": "19_Feature_Analysis_Part_2",
      "eventCode": "IZOXLUG",
      "questions": [
        {
          "id": "L07-C15",
          "core": true,
          "type": "MCQ",
          "slide": "tsne-reading",
          "when": "after",
          "purpose": "Interpret two t-SNE layouts",
          "stem": "Two t-SNE maps use the same observations. Several images stay near the highlighted digit in both maps, but the gap between two islands doubles. What is the strongest conclusion?",
          "seconds": 90,
          "choices": [
            "The two islands are twice as far apart in the original pixel space.",
            "The repeated neighbors are worth checking in pixel space. The larger gap alone does not establish a larger original distance.",
            "The second map explains twice as much variance as the first.",
            "The area of each island measures how much the original images vary."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b16e600fcee596e06abeb1f"
        },
        {
          "id": "L07-C09",
          "core": true,
          "type": "MCQ",
          "slide": "scaling",
          "when": "after",
          "purpose": "Predict a nearest-neighbor change after rescaling",
          "stem": "From the query point (0, 0), compare A = (9, 1) and B = (2, 4) using Euclidean distance. Now divide feature 1 by 10 for every point and leave feature 2 unchanged. Which point is nearer before and after the change?",
          "seconds": 105,
          "choices": [
            "A before, B after.",
            "B before, A after.",
            "A both times.",
            "B both times."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b85"
        },
        {
          "id": "L07-C16",
          "core": true,
          "type": "MCQ",
          "slide": "whitening-walkthrough",
          "when": "after",
          "purpose": "Separate rotation from scaling",
          "stem": "Two standardized features still have positive covariance. Their PCA eigenvalues are 1.8 and 0.2. After centering and rotating to the two principal axes, what does the final whitening step still change?",
          "seconds": 90,
          "choices": [
            "Nothing. Rotation has already made both component variances equal to 1.",
            "It makes the two components covary again while equalizing their mean.",
            "It divides each score by its component standard deviation, so both variances become 1 and zero covariance is preserved.",
            "It subtracts a positive covariance from each observation; the component variances stay 1.8 and 0.2."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6b16e6243a3770db03a714b2"
        },
        {
          "id": "L07-C10",
          "core": true,
          "type": "OpenQuestion",
          "slide": "summary",
          "when": "after",
          "purpose": "Design a check for an unsupervised result",
          "stem": "A factory clusters machine readings to help technicians choose inspection routines. With raw features, the groups mostly differ in temperature. After standardization, they mostly differ in vibration. Propose one check that could help decide which grouping is more useful, and state what result would favor one grouping over the other.",
          "seconds": 120,
          "choices": [],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa8feeaee75ef7f05b43b8a"
        },
        {
          "id": "L07-O02",
          "core": false,
          "type": "MCQ",
          "slide": "compression-example",
          "when": "after",
          "purpose": "Separate overall explained variance from individual error",
          "stem": "The PCA eigenvalues are 6, 3 and 1. You keep the first two components. A particular observation has a large score along the discarded third component. What can you say about variance retained overall and reconstruction for that observation?",
          "seconds": 105,
          "choices": [
            "You retain 2/3 of the variance, so its reconstruction must lose 1/3 of its squared length.",
            "You retain 90% of the variance, so its reconstruction must be accurate.",
            "You retain 90% of the variance, and its large third score is preserved in reconstruction.",
            "You retain 90% of the variance overall, but the observation can still have a large reconstruction error."
          ],
          "src": "https://app.wooclap.com/events/IZOXLUG/questions/6aa90192a9ab4759acaaa11c"
        }
      ]
    }
  ]
};
