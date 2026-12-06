---
layout: default
title: Leave check
parent: Page by page
nav_order: 37
permalink: /docs/app/leave-check/
---

# Leave check

**Who uses it:** admins and managers. Open **Leave check** in the menu. The number on the menu item is how many leaves are still waiting to be checked.

## What it does

It lists every leave in a date range, one block per person, and shows two amounts for each: what Timebreez **Calculated** and what was actually **Charged** to the balance. You read each one, then mark it as checked or as a problem. Each tick keeps who did it and when, so the owner can see what has been checked.

**Why it exists:** a balance is only as good as the bookings behind it. One leave charged twice, or approved but never taken off, makes a balance wrong for the rest of the year. This page puts the ones that look wrong at the top so they get fixed first.

## Reading the page

- **From** and **To** set the dates. It starts at 30 days back and 90 days ahead.
- **Only not yet checked** hides the leaves someone already ticked.
- The top right says how many are waiting to be checked, and how many of those are red.
- People with red leaves come first. Start at the top.

Each leave shows its type, its dates, its status, and "from Timetastic" if it came in with the import. Under the amounts, **Counted per day** lists the hours charged for each day, for example "Thu 03 Dec 8h, Fri 04 Dec 8h".

- **Can't calculate: no working pattern on that date** means the person has no working pattern for those days. Above their leaves, a link **Set Mary Murphy's working pattern** takes you to them. Fix that first, then check the leave.
- **Nothing to calculate** means the leave type doesn't come off a balance.

## What the flags mean

Red and amber leaves carry one or more flags:

| Flag | What to look at |
|---|---|
| Approved but nothing taken off the balance | The leave is approved, but the balance didn't move. |
| Amount taken off differs from the calculation | Charged and Calculated don't match. |
| Taken off the balance while still pending | It came off before anyone approved it. |
| Cancelled or declined, but not given back | The time wasn't returned to the balance. |
| A public holiday was charged | A public holiday inside the leave was counted. |
| A day charged more than the hours scheduled | One day cost more than the person was rostered for. |
| No recorded calculation | There is no working for this amount. |
| Leave year below zero | The balance for that leave year has gone negative. |
| Overlaps another leave | The same person has two leaves on the same day. |
| Hours typed by a manager: check against the rota | A manager typed the hours in by hand. |
| Charged to two leave years | The leave crosses the start of a new leave year. |
| Pending for more than 3 days | Nobody has decided on it yet. |

## Ticking

- **Mark as checked** when the leave is right.
- **Problem…** opens a box. Say what's wrong (at least 3 characters), then **Save problem**.
- **Mark the 4 with nothing flagged as checked** ticks every leave for that person that has no flags, in one press.

A tick can't be undone from this page. Once ticked, the leave shows "✓ Checked" or "⚠ Problem" with who did it, when, and the note.

## Daily reminder (admins)

At the bottom, **Daily reminder** picks a **Reviewer**, an **Escalation contact**, a **Reminder time** and a **Time zone**, and switches **Send reminders** on. Each day the reviewer gets a Telegram message with how many leaves are waiting. Red leaves left unchecked for more than a day, or two days with nothing ticked, go to the escalation contact. The messages give counts only, never names. Both people need Telegram linked.

## Daily who's-off message (admins)

**Daily who's-off message** sets the morning message every admin and manager gets by email, and on Telegram if linked. It covers who is off today, each room's adults against its ratio, who could cover, and the requests waiting. Set **Send at**, **Time zone**, **Weekdays only** and **Send the daily message**, then **Save**. See [My Settings]({{ site.baseurl }}/docs/app/my-settings/) for what each person receives.
