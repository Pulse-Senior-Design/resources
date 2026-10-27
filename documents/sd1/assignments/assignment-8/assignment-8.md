# Assignment 8 - Task List, Milestones, Timeline, and Effort Matrix

Start Assignment

-   Due Wednesday by 11:59pm
-   Points 100
-   Submitting a website url or a file upload

This is a group assignment. Each student must submit the entire assignment separately, and please include the names of all your team members in the submission. Submit a PDF, and commit the source files to your team repository.

Design D2 closed the design phase. This week you turn the finished design into a plan with owners and dates. This one submission covers two official assignments: Assignment #5 (Task Lists) and Assignment #6 (Milestones, Timeline, and Effort Matrix). The Task List is built from the modules and subsystems in your Design Diagrams, and the milestones, timeline, and effort matrix are built from the Task List, so the two go together in one package.

## **What to submit**

Your advisor and the instructor assess progress against this plan through CS 5002: Senior Design Project II, and the Week 14 report reproduces these tables. Submit one PDF with the four graded components in order, followed by the two supporting artifacts. Commit Tasklist.md to your repository root and the plan sources to a Planning folder.

1.  **Task List (Assignment #5).** Ten to 25 numbered tasks, one statement each, each beginning with a verb (specify, research, investigate, design, develop, obtain, document, test, validate, refine), naming the Design Diagram module it concerns, and ending with the one team member of primary responsibility. Aim for about five tasks per member, each sized to one or two weeks. Use the exact names from Project-Description.md and D0 to D2. Save the same list as Tasklist.md in the repository root.
2.  **Milestones List (Assignment #6).** Every planned major milestone and completed deliverable with a detailed explanation: what it demonstrates, its date, how it is verified, and by whom. Include the completed course deliverables marked complete, the remaining ones through Week 14, and internal milestones every one to three weeks through the implementation semester. A milestone is a checkable, dated outcome, not a task.
3.  **Table 1, Timeline (Assignment #6).** One row per Task List item with the task ID, statement, owner, start date, completion date, and dependencies, plus a row giving each milestone's planned completion date. Show your buffer explicitly: 15 to 20 percent per task plus a protected block before each major milestone. A Gantt figure is welcome in addition, but the table is the graded item.
4.  **Table 2, Effort Matrix (Assignment #6).** One row per task and one column per member, with effort in hours or percent that meaningfully represents the expected division of labor. Mark the one member of primary responsibility for each task and make sure that member carries the largest share. Add row and column totals. If the columns are uneven, say what you will do about it.
5.  **Work breakdown structure.** At least two levels deep, phases and then tasks, showing where each Task List item sits.
6.  **Risk register.** At least five risks across the technical, team, and external categories, each with a likelihood, an impact, a strategy (avoid, reduce, transfer, accept), a mitigation, an owner, and a trigger. High-impact schedule risks should be visible in Table 1.

\# Tasklist.md

T1. Develop and flash the ESP32 sensor firmware (PIR and Wi-Fi count, MQTT publish). Owner: Ethan.

T2. Deploy the Mosquitto broker and develop the ingest and debounce service. Owner: Maya.

...

## **Suggestions**

-   Start the milestones from the course deliverable calendar in the Week 1 materials. Every graded deliverable is already a dated, verifiable milestone, so copy those in first.
-   Estimate each task with three numbers from its owner: optimistic, most likely, and pessimistic hours. Then use (O + 4M + P) / 6.
-   Break any task longer than two weeks. "Build the backend" spanning six weeks hides where the effort and the risk sit.
-   Plan buffer deliberately. Teams underestimate duration by 30 to 50 percent when they do not.
-   Put co-op rotations, exam weeks, and the winter break into the timeline and the risk register.
-   Finish with a consistency pass. Every Task List item should appear in the work breakdown structure, Table 1, and Table 2 with the same ID, name, and owner.

## **Grading**

| 
**Criterion**

 | 

**What graders look for**

 | 

**Weight**

 |
| --- | --- | --- |
| 

Task List (#5)

 | 

Ten to 25 verb-first, project-specific tasks, one statement and one primary owner each, about five per member, sized to one to two weeks, names consistent with the design diagrams, Tasklist.md in the repository

 | 

20

 |
| 

Milestones List (#6)

 | 

Every planned milestone and completed deliverable with an explanation, date, and verifier; spaced every 1 to 3 weeks; completed items marked

 | 

20

 |
| 

Table 1: Timeline (#6)

 | 

Every Task List item with a start and completion date and milestone completion dates; dependencies, critical path, and buffer visible

 | 

25

 |
| 

Table 2: Effort Matrix (#6)

 | 

Effort per member per task, consistent with the one primary owner; row and column totals; imbalance identified with a rebalancing plan

 | 

25

 |
| 

Overall plan quality

 | 

Consistent across Task List, work breakdown structure, timeline, effort matrix, and risks; mitigations visible in the timeline

 | 

10

 |

This assignment maps to course learning objectives 2(c), 3, and 4 and supports ABET student outcome 5. The effort matrix and timeline are the evidence rated for the SO 5 indicators on team participation and team leadership, and the effort matrix is also the record the syllabus names for adjusting individual grades from the team grade. Course policies on late work and on the use of generative AI tools (see the syllabus) apply: AI tools may help you format the tables, but the estimates, the ownership decisions, and the risk analysis must be your team's own work.

1793246399 10/28/2026 11:59pm