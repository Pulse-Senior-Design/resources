# Pulse planning sources

This folder contains the Assignment 8 plan sources.
The plan covers the remaining fall work and the spring implementation semester.

## Files

- [plan.json](plan.json) stores the tasks, owners, dates, estimates, milestones, and risks.
- [Assignment_8_Plan.md](Assignment_8_Plan.md) contains the six required parts in order.
- [build_plan.py](build_plan.py) checks the data and builds the Markdown files and PDF.
- [Review_and_Sources.md](Review_and_Sources.md) records the review findings and task completion checks.
- [Tasklist.md](../Tasklist.md) contains the same task statements at the repository root.
- [Assignment 8 PDF](../documents/sd1/assignments/assignment-8/Assignment_8_Plan.pdf) contains the submission package.

## Rebuild

Use Python 3 with `reportlab` and `pypdf`.
Run this command from any folder:

```sh
python3 /path/to/resources/Planning/build_plan.py
```

Edit `plan.json` before the build.
Do not edit the generated Markdown files separately.
Check the PDF after each build.

The build checks these conditions:

- The task count stays between 10 and 25.
- Each task names a D0-D2 module and has one primary owner.
- Each primary owner has the largest effort share.
- The expected hours use `(O + 4M + P) / 6`.
- Each task includes a 20% effort reserve.
- Task dependencies finish before their dependent task starts.
- Each task appears once in the work breakdown structure.
- Protected blocks do not overlap feature tasks.
- The member totals and team total agree.

## Planning status

The dates, estimates, and risks form a proposed plan.
The team checks these values before it adopts the plan.
The sources contain no course calendar, syllabus, or member availability record.
The plan marks provisional course dates and requires these checks at M1.

The Assignment 8 text requires a PDF and committed sources.
Each member submits the complete PDF separately.
The team checks the course policy on AI use before submission.

## Calendar source

The [UC calendar](https://www.uc.edu/about/registrar/calendars/academic-year-calendars/2026-2027.html) supplies the term and break dates.
It does not supply the Senior Design assignment dates.

