---
layout: default
title: Attendance
parent: Page by page
nav_order: 39
permalink: /docs/app/attendance/
---

# Attendance

**Who uses it:** admins and managers. Open **Attendance** in the menu.

## What it does

It shows who clocked in and out, from badge readers and from clock-ins entered by hand. If your organisation has switched on **Show who's actually in**, it also has an **Ins and outs** tab for the day.

Only admins can look back at other people's past swipes, arrival times and lates. Managers see who is in today. Staff see [their own]({{ site.baseurl }}/docs/app/staff-app/#my-swipes).

Nothing on this page changes the rota or pay. It only shows what was recorded.

## Ins and outs {#today-at-the-door}

This tab used to be called **Today at the door**. It is there only when an admin has ticked **Show who's actually in** on [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/). It lists each person once, with when they came into the building and then every check-in and check-out.

- A time with a door's name means they are in the building. It never counts as a check-in.
- **In** and **Out** mean they checked in and out at the staff reader.
- **No door swipe** and **No check-out** mean that swipe is missing.

People are in groups, the ones to look at first:

| Group | Who is in it |
|---|---|
| **Needs checking** | Their shift has started and they haven't checked in, or they never checked out |
| **In the building, not checked in** | They came through a door but haven't checked in |
| **Checked in** | At work now |
| **Out for now** | Checked out and due back |
| **Not due yet** | Their shift hasn't started |
| **Checked out** | Finished, or left the building |
| **No swipe record** | Nothing to judge by. The line says why, for example "Not matched to a card yet." |
| **Doesn't have to check in** | An admin has marked them as not having to swipe |
| **On leave** | Off that day |

Each line also shows the shift times and the room. Press a name to open that person's page. Only admins see how late someone was. Today's page updates every minute.

**Earlier days** are for admins only. Use the arrows or the date at the top. Managers see today.

If the door system has gone quiet, a banner says **Door data out of date**. Times a manager recorded still show. If your building doors aren't set up, the page shows check-ins only, with a link to **Set up doors**.

### Someone came in but the door has no swipe

A line can say **No door swipe**: the person clocked in upstairs but nothing came through the front door. The upstairs clock-in still decides whether they are in and how late they were. It is only there so you can check.

Press **Record arrival** on their line to put in the time they arrived. Pick a reason under **Why is the swipe missing?**, then press **Save arrival**. If you pick **Something else**, add a short note. This is recorded once, with your name and the time you saved it. If a real swipe turns up later, the real swipe counts.

### Finishes taken from the rota

When someone had no card to swipe out, their day ends at the rota finish. The card **Finishes taken from the rota** lists them with **To confirm**. Change the time for anyone who left at a different time, then press **Confirm … at rota end** to confirm the rest in one go.

On a night shift that runs past midnight, a time you type is put on whichever day lands nearest the shift. For example, an 08:00 finish on a 20:00 to 08:00 shift counts as 08:00 the next morning, not the morning before. This also applies to **Record arrival**.

### Someone steps out or finishes early

For someone who is checked in today, press **Record departure** on their line.

1. Choose **Coming back this shift** or **Finishing early**.
2. Put in the time they left and the reason. If they are coming back, add the time you expect them. If they booked part of the day off, you can link that leave.
3. Press **Save departure** or **Save early finish**.
4. When they are back, press **Record return**, put in the actual time and press **Save return**.

Room cover doesn't count them from when they left until they are back. If the shift ends with no return recorded, the line says "Shift ended. Check when they returned."

### A reminder to swipe at the front door

On [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/), an admin can tick **Remind staff to swipe at the front door**. Timebreez then sends one private reminder a day to someone who clocks in without a front-door swipe.

## Who's in: today's rooms, live

**Who's in** is its own page, for managers and admins. Open it from the menu, or press **Open Who's in** at the top of the roster. Both appear once Timebreez has something to read: a door reader that has reported, or clock-ins switched on in **Settings**, **Attendance**. It checks every minute.

The figures at the top include **Rooms short now**, **Rostered staff in now** (for example "9 of 11"), **Late**, **On site, not clocked in** and **Off today**. Below them is a card for each room, with the rooms that need attention first:

| Label on the room | Means |
|---|---|
| **Short 1 staff now**, or **Below ratio** | Too few staff for the children in the room. Only with childcare switched on. |
| **Ratio unconfirmed** | Timebreez can't be sure of the ratio right now |
| **Rostered staff unconfirmed** | Someone rostered now has not been recorded as in. The card names them. |
| **All in** | Everyone rostered now is in |
| **Not open yet** or **Nobody rostered now** | No shift is running in that room |

Each person has their shift times, a mark such as "Clocked in 07:58", "Late 12 min" or "Out 13:02, back 14:00", and a line for the day from 07:00 to 19:00. On the line, an outline is the rota, green is in, dashed amber is on site, red is missing, a gap is out, and the blue line is now.

- **Find cover for Baby Room** opens the roster's shift form with that room filled in. If someone is missing, the times run from now to the end of their shift. Nothing is saved until you press **Create Shift**. A closed week has to be reopened first.
- **Call** rings the person, if Timebreez has their number.
- **Clock in** records an arrival by hand, with a reason, for someone who forgot to swipe. It is the same form as **Record arrival** above. You can use it from 30 minutes before their shift.

Someone who came in without a shift is not listed. If the door system has gone quiet, the page says **Out of date** and how long ago it last reported.

## Late and missed swipe rules

An admin, or a manager allowed to, sets these in **Settings**, **Attendance**, under **Late and missed swipes**. Each save is a new version with the date it starts from and a reason, listed under **Policy history**. Nothing is overwritten.

You can choose, for example, a grace before an arrival counts as late, when a reminder goes and when it is escalated, and whether a no-card finish takes the **Rostered finish** or a finish time you enter. A **Worked example** shows what your figures would do. Saving these rules never deducts pay or sends a reminder by itself. With no policy saved, monitoring is off.

## Attendance checks

**Attendance checks** is a list at the top of **Attendance**, for admins only. Admins can also open it from the **Attendance checks** link on the roster. It puts what needs an answer first, and refreshes every minute.

| What you see | What to do |
|---|---|
| **Coverage risk** | A room has fewer staff than it needs, or the number it needs is not known. Press **Check room coverage** to open that room on the roster. |
| **Missing clock-in · no reply** | Someone rostered now has no clock-in. Press **Confirm present**, **Record absence** or **Set expected arrival**. |
| **Historical correction** | Someone has asked for a past arrival to be put right. Press **Review correction**, give a reason, then **Approve correction** or **Refuse correction**. |

- **Confirm present** asks for the time they arrived and why there is no swipe, the same as **Record arrival**.
- **Record absence** is for the full day. Choose **Sick** or **Emergency**.
- **Set expected arrival** takes the person off the list until that time. It doesn't count as a clock-in.

*Example:* Mary Murphy was due at 08:00 and rings to say 08:40. Press **Set expected arrival** and enter 08:40. If there is still no clock-in at 08:40, she is back on the list.

Missing clock-ins are listed only when **Monitor late and missed swipes** is on in **Settings**, **Attendance**. It is off until someone allowed to change these rules turns it on.

**On the way, not live yet:** a private message that asks the person "Are you here?" and lets them answer, for example that they forgot to swipe or are running late. Until it is switched on, check with the person yourself.

## Lates: review them with management

**Lates** is for admins only. Managers and staff do not see it in the menu, and opening the link shows them a message instead. It appears in the menu under the same condition as **Who's in**. The number beside it is how many people are over the limit.

A late is measured from the check-in at the clock, never from the front door. Someone who came in the front door on time but checked in upstairs six minutes after their start was six minutes late. The page shows your own rule in words, and **Change the rule in Settings** opens it. Until you set a limit, people are still ranked but nobody is over.

**Rank by** has four orders: **Over the limit first**, **Most recent late**, **Longest single late** and **Most lates**.

To review someone:

1. Select their name. Each late shows the rostered start, the check-in and the minutes.
2. If a late should not count, select **Excuse** and choose a reason. It stays on the list, crossed out, with who excused it and when. **Undo** puts it back.
3. Type **What was agreed**, if anything, and select **Mark as reviewed**. If they are late again, the page says there has been a new late since.

**Check before these count** holds what may not be a late at all: a day with no check-in, or about the same large gap several times, which often means the roster is wrong. Nothing there counts until you choose.

These are never listed: people who don't have to swipe, and time covered by approved leave. After leave with set hours, the late is measured from when the leave ended.

Nothing on this page changes pay or messages staff.

## Log

The **Log** tab is for admins only. It lists every clock-in and clock-out, newest first. Each line shows the time, **IN** or **OUT**, the person, where it happened, and where it came from: Paxton Net2, NFC Badge, Manual Entry, CSV Import, TeachKloud or API.

- **Date Range** picks **Today** or **This Week**.
- **Filter by Employee** shows one person, or **All Staff**.

On the right, **Who's In** counts the people clocked in right now and lists them. If that panel can't load, it says so. It never shows zero when it simply failed to load.
