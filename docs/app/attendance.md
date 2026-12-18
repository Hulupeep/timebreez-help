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

It shows who clocked in and out, from badge readers and from clock-ins entered by hand. If your organisation has switched on **Show who's actually in**, it also has a **Today at the door** tab for the morning.

Nothing on this page changes the rota or pay. It only shows what was recorded.

## Today at the door

This tab is there only when an admin has ticked **Show who's actually in** on [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/). It lists everyone rostered today, once for each part of their shift, in six groups:

| Group | Who is in it |
|---|---|
| **Needs checking** | Late, late back from a break, a missing swipe, a finish to check, or door data out of date. |
| **Expected** | Shift not started yet, or nothing recorded for them. |
| **On site, not clocked in** | Came through a door but hasn't clocked in. |
| **In the building** | Clocked in, or arrived and recorded by a manager. |
| **Temporarily away** | Out on a break, with the time they are due back. |
| **Finished** | Left, or their part of a split shift ended. |

Each line shows the shift times, the room, and a mark such as **Late 12 min**, **In 07:58**, **Out 12:30, back 13:00** or **Left 16:05**. Hover the mark to see where each time came from, for example "Arrived 07:58 · Paxton reader" or "Arrived 08:30 · Manual by Mary Murphy". A door swipe only means the person is on site. It never counts as a clock-in. The board updates every minute.

If someone clocked in upstairs without a front-door swipe, the line says **No front-door swipe**. The upstairs clock-in still decides when they arrived. An admin can also tick **Remind staff to swipe at the front door** on Paxton Setup: the person then gets one private reminder a day.

If the door system hasn't been heard from for a while, a banner says **Door data out of date**. Clock-ins entered by hand still show. Check **Connector Status** on Paxton Setup.

"Nobody is rostered today" means there is no rota for today, so there is nobody to wait for.

### Record a missed swipe

When someone is in but has no swipe, press **Record arrival** on their line.

1. Enter the time they arrived, not the time now.
2. Pick why: **Forgot to swipe**, **No card today**, **Card reader not working** or **Something else** (add a short note).
3. In a childcare centre, tick "I saw Mary Murphy in Toddlers at the arrival time entered" if you did.
4. Press **Save arrival**.

It is recorded once, with your name. Nothing is overwritten.

### Finishes taken from the rota

With **No card today**, the person's day ends at their rota end. These show in a box, for example **2 finishes taken from the rota**, marked **To confirm**. Press **Confirm 2 at rota end** to confirm them all, or change the time for anyone who left at a different time.

### When a room is short

In a childcare centre, if the adults confirmed in a room fall short, managers get a bell notice with the room and the count. It opens Attendance so you can record the missing arrival.

## Log

The **Log** tab lists every clock-in and clock-out, newest first. Each line shows the time, **IN** or **OUT**, the person, where it happened, and where it came from: Paxton Net2, NFC Badge, Manual Entry, CSV Import, TeachKloud or API.

- **Date Range** picks **Today** or **This Week**.
- **Filter by Employee** shows one person, or **All Staff**.

On the right, **Who's In** counts the people clocked in right now and lists them. If that panel can't load, it says so. It never shows zero when it simply failed to load.

## Late and missed swipes

In **Settings**, **Attendance**, an admin sets the rules for late and missed swipes: how many minutes of grace before an arrival counts as late, when to remind or escalate, and whether missed swipes count towards warnings or need payroll review. Each change is saved as a new version with the date it starts, who made it and why. Older versions are kept.

With no version saved, monitoring is off and the figures shown are examples.
