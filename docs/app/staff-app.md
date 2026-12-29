---
layout: default
title: Staff App
parent: Page by page
nav_order: 10
permalink: /docs/app/staff-app/
---

# Staff App

**Who uses it:** staff, on their phone. Address: `/staff`. The bar at the bottom has **Home**, **Schedule**, **Leave**, **Team** and **Settings**.

Press the **?** at the top of the screen to open help for the page you are on.

## Home (Today)

Shows your shift today, or "No shift scheduled today", your leave balance, and quick actions: **View Schedule**, **Book time off** and **View Team**. **Book time off** (under your balance, or in the quick actions) opens the leave form straight away.

## My swipes

If your workplace has swipe readers, **Home** has a **My swipes** card. It already says your last one today, for example "Checked in at 07:58". Press it to see each day: when you came into the building, your check-in and your check-out.

- **In the building from 07:55** is the front door. It isn't your check-in. You still need to use the check-in reader.
- **Missing** means a check-in or check-out wasn't recorded. Tell an admin what time it was.
- If it says your card isn't linked to you yet, ask an admin to match it.

Only you and your admins can see your swipes. Your colleagues and managers who aren't admins can't.

## If you are opening, or hold another role

If your manager has chosen you for a role on a day, such as opening, **Home** tells you on the day you need to get ready, for example to take the keys home. On **Schedule**, press **What to do** under the shift to see the duties.

## Schedule

Your shifts for the week. Use the arrows to go to the previous or next week, or press **This Week**. **Add** on a shift downloads it as a calendar file you can open in your phone's calendar.

## Leave

Your leave balance, a form to request time off, and your requests.

1. Press **Book time off**.
2. Pick the **Start Date** and **End Date**, then the **Leave Type**. If yours isn't in the list, look for a **See more** button under it, for example **See 8 more types**.
3. For one day only, pick a **Duration**: **Full day**, **Morning**, **Afternoon** or **Exact hours**. **Morning** and **Afternoon** are charged as half a day, and **My Requests** shows, for example, "Half day (morning)". For **Exact hours**, see [Booking part of a day](#booking-part-of-a-day).
4. Add a note if you like, and press **Submit Request**. You see "Request submitted for approval".

If you are already off on those dates, the form says nothing comes out of your balance and tells you what to do: to book the days as another type, cancel the leave you have first, then book again.

If only some of the dates clash with leave you already have, the request is not sent. The message names the days that are still free, so you can change the dates to leave out the clash.

### Booking part of a day

Choose **Exact hours**, then a **Start time** and a **Finish time**. The times go in 15-minute steps, for example 10:30 to 11:45. Before you send it, the form checks the times and shows the working time the booking costs.

You can book hours on a day with no shift yet, or past the end of your shift: the minutes you pick are what is booked. Times that fall in a planned break, or overlap leave you already have, are refused, and the form says why.

**Public Holiday** is not in your list of leave types. Public holidays come from your organisation's holiday calendar, so you don't book them.

If you don't have enough leave left, the message says how much the booking needs, your balance and how much you are short, in days with the hours, for example "Not enough leave: this needs 3 days (24h) and the balance is 2 days (16h), so it is 1 day (8h) short."

Booking in a leave year that isn't set up yet is refused with "The leave year that … falls in is not open yet". Ask an admin to open it.

A leave type that comes out of another type's balance (for example a type set to come out of Annual Leave) is checked against that balance, so you see the Annual Leave you have left. Requests of that type still waiting for a decision count in **awaiting approval** on the Annual Leave card. See [Leave Types]({{ site.baseurl }}/docs/app/leave-types/).

There is one balance card for each allowance you have, for example Annual Leave. It shows:

- what you have left, for example **18 days left**, and **of 22 days for 2026**;
- what is **awaiting approval**, or **Nothing awaiting approval**;
- when something is waiting, what you would have left if it is approved, for example **16 days left if approved**. If a waiting request has no figure yet, the card says how much it takes off is not worked out yet, and shows no "if approved" figure;
- a line saying how it is worked out: leave already approved has been taken off, and the days are at your working day, for example "Days are at your 8h working day, so 18 days is 144h". If your working day is not confirmed yet, the card shows hours and says so.

Every figure comes from Timebreez itself, the same as your manager sees.

Leave types that don't come out of an allowance (for example Sick Leave or Unpaid Leave) get no card. They are listed once under **Other leave you can book**. That list also names types that come out of another allowance, and any allowance you should have but that has nothing on file yet: ask your manager about those.

Once next year is open, a line under the card shows next year's balance, for example "2027: 20 days left (carry-over added at year end)". Leave you book in next year comes off that, not this year's balance. You can cancel a pending request with **Cancel Request**: it says **Request cancelled**, and you can book the same dates again straight away. Its hours come off "awaiting approval" on the card straight away. Cancelling leave that is already approved puts the time back on your balance: "Approved leave cancelled — balance credited back". If a cancel is refused, for example on a closure day only a manager can cancel, the page shows the reason.

Each request in your list has a coloured badge: amber **Pending** while it waits for a decision, green **Approved**, red **Denied** with the reason if one was given, and grey **Cancelled**.

Prefer your phone's chat app? [Link Telegram]({{ site.baseurl }}/docs/app/my-settings/) and send `/off` with a date.

### Make a closure day unpaid

If your workplace allows it, **Leave** has a **Closure days** card. It lists the days your centre is closed that are booked from your leave. You are off either way. A paid day uses your leave. An unpaid day doesn't, so you can use that leave another time.

1. Press **Make unpaid** on the day.
2. Read what changes: you won't be paid for that day, and what your leave goes from and to.
3. Press **Make this day unpaid**. Nothing is saved until you do.

You can change it back with **Make paid** until the day before, if you have enough leave left. After that, ask a manager. While this is on, you can't cancel a closure day yourself.

**Example.** Aoife has 2 days left and Tuesday 29 December is a closure day. She makes it unpaid. Now she has 3 days to use in January, and that Tuesday isn't in her pay.

### Reporting sick, if your workplace has a rule

Some workplaces ask you to do more than one tap when you are sick. If yours does, the form and the Telegram bot tell you who to ring. Then you send a voice note or write a few words: when it started, when you think you'll be back, and if you could do part of the day. You don't have to name the illness. After that you can book the day.

Your workplace may also keep the day unpaid until your manager has a doctor's cert that covers it. If so, you are told before you book. Give the cert to your manager; the bot can't take photos. Only managers who approve leave can read or hear what you said, and it is deleted later.

## Team

**Who's working**: colleagues on the rota for the day, room by room, with start and finish times. Use the arrows to change day.

Team only shows when your manager has turned on **Staff can see who is off**. If they haven't, the page says "Your manager has not switched this on" and offers **See my shifts**. If nobody is on the rota that day, it says so; the rota may not be published yet. If the list can't load, it says that, with **Try again**, instead of showing an empty day.

## Settings

**Appearance** comes first: **Light**, **Dark** or **System** (follows your phone's setting). It is saved on this phone only. Then **Connect Telegram**, so you can link the bot from your phone (see [Link Telegram]({{ site.baseurl }}/docs/app/my-settings/#link-telegram)). Under it are your own notification choices.
