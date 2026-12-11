---
layout: default
title: Staff cost
parent: Page by page
nav_order: 41
permalink: /docs/app/staff-cost/
---

# Staff cost

**Who uses it:** admins. Open **Staff cost** in the menu.

## What it does

For one week of the rota, it shows how much rostered time may cost money you don't need to spend, in euro. Every figure has its working beside it. If something can't be worked out because a number is missing, the page says what is missing. It never shows zero instead.

**Why it exists:** wages are the biggest cost in a crèche or a café. Most extra cost hides in three places: more cover than the breaks need, more adults in a room than the ratio needs, and people paid past their contract. This page puts a figure on each one, so you can decide whether to change the rota.

A night shift that ends the next morning, such as 20:00 to 08:00, counts as 12 hours on the day it starts.

It is advice only. Nothing here changes the rota or pay.

## Reading the page

Use the arrows next to **Week of 7 Dec 2026** to move between weeks.

The big number is **Rostered this week that the numbers say you may not need**. Under it are its three parts:

| Part | What it counts | When it says "Not worked out" |
|---|---|---|
| **Cover above break need** | Cover staff rostered beyond the breaks they cover. | "needs a break rule": no break rule is set. |
| **Rooms above ratio** | Staff hours in a room beyond what its child numbers need. | "3 rooms have no child count": those rooms have no children recorded. |
| **Paid over contract** | Paid hours beyond each person's contract. | "includes unset breaks": no break rule is set. |

If no break rule is set, a yellow box says so. Payroll then pays every rostered minute, so a 9-hour shift is paid 9 hours, and break cover can't be checked. Set the break rule in [Settings]({{ site.baseurl }}/docs/app/settings/), **Payroll**.

**What to do** lists suggested changes, when there are any.

## The tables

Each table has a **How** column that shows the sum behind the figure.

- **Cover staff against breaks:** per day, the breaks to cover, the cover rostered (and who), and the hours and euro above what the breaks need.
- **Rooms against ratio:** per room and day, the staff hours, the most adults on at once, and the hours and euro above ratio.
- **Paid hours against contract:** per person, paid hours, contract hours, the gap, and the euro.
- **Time with no room:** rostered time not in any room, by role, with who it was.

A table with nothing in it is hidden.

**Missing data** lists each gap, for example "Mary Murphy: no hourly rate" or "Mary Murphy: no contracted hours". Fix those in [Employees]({{ site.baseurl }}/docs/app/employees/) or [Rooms]({{ site.baseurl }}/docs/app/rooms/) and the figures fill in.

"No shifts are rostered this week, so there is nothing to cost" means the week's rota is empty.
