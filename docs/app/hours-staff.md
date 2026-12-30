---
layout: default
title: Hours staff
parent: Page by page
nav_order: 36
permalink: /docs/app/hours-staff/
---

# Hours staff

**Who uses it:** admins and managers. Open it from [Leave Admin]({{ site.baseurl }}/docs/app/leave-admin/), **Hours staff**. Managers record hours; only admins add people.

## What it does

Some staff earn leave as they work instead of having a fixed allowance, for example relief staff paid by the hour. This page lists them and records each week's hours once. Timebreez works out the leave each week earns and shows the working, so anyone can see where a balance came from.

**Why it exists:** an hourly person's leave is a share of the hours they actually worked. If a week is missed, their balance is short; if a week is recorded twice, it is too high. Recording each week in one place, with its source, is what keeps the balance right.

## The rule

The top of the page shows the rule in force, for example "8% of hours worked, capped at 4 working weeks of the person's hours; paid leave hours count as hours worked". Your organisation sets it in [Settings]({{ site.baseurl }}/docs/app/settings/), **Leave earned from hours worked**. Timebreez has no built-in rate: until the rule is set, nobody earns anything and recording hours is refused.

## Adding someone (admin)

Under **Add someone who earns leave from hours**, choose the **Person**, the **Leave type credited**, **From** (moves to its Monday), optionally **To**, the **Weekly hours for the cap**, and **Why**. Press **Start earning from hours**.

Without weekly hours, the cap in the rule is not checked for that person, and the working says so. To change someone, add them again with the new dates. Every change is kept with who made it and why.

### Someone new, with no leave year yet

A person you have just added has no leave year until they start here. When you choose them, the form says so, for example "Mary Murphy has no leave year yet. Saving this opens their first one, Fri 1 Jan 2027 to Fri 31 Dec 2027."

Type **Leave already earned this leave year (hours)**, or 0 if there is none. Check **Balance now** and **Balance after**, then press **Start earning from hours**. That opens the leave year and starts them in one step.

**Example.** Mary Murphy joins in December and is given the usual 160 hours when she is added. She takes one 8-hour day before Christmas, and starts here from Monday 4 January at 0 hours. The 160 hours come off. Her December day shows as **Kept in another leave year**, and her 2027 balance starts at 0.

**Leave already approved for the new year.** Each booking counts in the leave year its days fall in, not the year it was approved. A booking that runs across the year end is shared between the two years. **Balance after** already includes this, so check it before you save.

**Example.** Tom Byrne has no leave year yet. In December, his manager approves two 8-hour days for 4 and 5 February. An admin starts him here from Monday 4 January at 0 hours. **Balance after** says -16 hours, because those two days come out of 2027. The leave he earns from then on pays that back first. If the February days are cancelled later, the 16 hours go back to 2027.

### If only earned leave can be booked

An admin can tick **Only leave they have earned can be booked** in the hours rule in [Settings]({{ site.baseurl }}/docs/app/settings/#leave-calculation-rules). It is off until then. With it on, hourly staff start each leave year at 0 and build up leave as they work. A full year's allowance can't be given to them up front.

When you add someone, the form then asks for **Leave already earned this leave year (hours)**. Get the figure from payroll, and type 0 if there is none. It replaces the leave given up front. Before you save, the form shows **Given up front**, **Leave taken and other changes**, **Balance now** and **Balance after**.

**Example.** Tom Byrne was given 80 hours in January and has taken 30, so his balance is 50 hours. Payroll says he has earned 40. After you save, his balance is 10 hours.

If they have taken more than they earned, the balance goes below zero, and the leave they earn from then on pays that back first.

## Recording a week

Pick the **Payroll week**. Any date you pick moves to its Monday. Then use one of three sources, in this order:

1. **From the rota.** Press **Week and working** on a person. Their shifts for the week are listed, with paid leave marked and unpaid leave not counted. Press **Confirm these hours**.
2. **The payroll Hours Report.** For weeks not on the rota, upload the report from your payroll system (for example Collsoft's Hours Report) under **Upload the payroll Hours Report**. It needs a column for the person (Works No. or Name) and one for hours worked. Each row shows who it matched and how ("by works number" or "by name"). People who do not earn leave from hours are skipped. Nothing is recorded until you confirm.
3. **Typed for one person.** Only when the week is on neither. Under **Type one person's hours**, choose the person, enter **Hours worked** and **Paid leave hours**, and say **Where the figure comes from**, for example "the timesheet for week 45".

**Why Works No. matters here:** the report is matched on Works No. first, then on the exact name. A person with no Works No. only matches if their name is spelled exactly as in the report. See [Works No.]({{ site.baseurl }}/docs/app/employees/#works-no).

## Paid leave in advance

Normally an hourly person can only book leave they have already earned. A manager can let one person book some before it is earned. Open the person on this page and, under **Paid leave in advance**, tick **May book leave before it is earned**, enter **Maximum hours this person can earn back**, and press **Save advance setting**. It is off for everyone until set, and the card shows who set it and when.

When that person books more than they have earned, the booking says it needs separate approval. The manager who reviews it sees exactly how many hours are short before deciding, and gives a reason. Payroll shows which part of each paid day was taken in advance.

## The working

After each week, the page shows what was credited now and the total earned this leave year, for example "Recorded. +96 min now; 480 min earned this leave year". **Week and working** shows the full working for a person: the hours used, the rule, and whether the cap applied.

**Example.** The rule is 8% of hours worked. Tom Byrne works 20 hours in the week of 2 March. 8% of 20 hours is 1.6 hours, so 96 minutes are credited to his Annual Leave.

## Common questions

**The form says the person "has a leave year … that is not confirmed yet".**
Someone has drafted that year but not confirmed it, so this page won't write over it. Confirm it on [Open next leave year]({{ site.baseurl }}/docs/app/leave-years/), or in the [Timetastic import]({{ site.baseurl }}/docs/app/timetastic-import/) if it came from there.

**The form says the person "has no leave year open".**
They have had a leave year before, but not one for the date you chose. Open it on [Open next leave year]({{ site.baseurl }}/docs/app/leave-years/) first.

**Why was nothing credited?**
Either the rule is not set yet, or the cap was reached. The working says which.

**The report row says "Not earning leave from hours: skipped".**
That person is not on this page. An admin adds them first, then the report is uploaded again.
