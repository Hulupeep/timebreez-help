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

This tab is there only when an admin has ticked **Show who's actually in** on [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/). It lists everyone rostered today, once each, in four groups:

| Group | What the line says |
|---|---|
| **Waiting for** | "due 08:00", or "not in · 12 min late". The latest are at the top. |
| **On site, not clocked in** | "on site 07:52, not clocked in": they came through a door but haven't clocked in. |
| **Clocked in** | "in 07:58" |
| **Gone home** | "gone 16:05" |

Each line also shows the shift times and the room. A door swipe only means the person is on site. It never counts as a clock-in. The board updates every minute.

If the door system hasn't been heard from in the last 15 minutes, a yellow banner says the door data may be out of date. Clock-ins entered by hand still show. Check **Connector Status** on Paxton Setup.

"Nobody is rostered today" means there is no rota for today, so there is nobody to wait for.

### Someone came in but the door has no swipe

A line can say **No front-door swipe**: the person clocked in upstairs but nothing came through the front door. The upstairs clock-in still decides whether they are in and how late they were. It is only there so you can check.

Press **Record arrival** on their line to put in the time they arrived. Pick a reason under **Why is the swipe missing?**, then press **Save arrival**. If you pick **Something else**, add a short note. This is recorded once, with your name and the time you saved it. If a real swipe turns up later, the real swipe counts.

### Finishes taken from the rota

When someone had no card to swipe out, their day ends at the rota finish. The card **Finishes taken from the rota** lists them with **To confirm**. Change the time for anyone who left at a different time, then press **Confirm … at rota end** to confirm the rest in one go.

On a night shift that runs past midnight, a time you type is put on whichever day lands nearest the shift. For example, an 08:00 finish on a 20:00 to 08:00 shift counts as 08:00 the next morning, not the morning before. This also applies to **Record arrival**.

### A reminder to swipe at the front door

On [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/), an admin can tick **Remind staff to swipe at the front door**. Timebreez then sends one private reminder a day to someone who clocks in without a front-door swipe.

## Late and missed swipe rules

An admin, or a manager allowed to, sets these in **Settings**, **Attendance**, under **Late and missed swipes**. Each save is a new version with the date it starts from and a reason, listed under **Policy history**. Nothing is overwritten.

You can choose, for example, a grace before an arrival counts as late, when a reminder goes and when it is escalated, and whether a no-card finish takes the **Rostered finish** or a finish time you enter. A **Worked example** shows what your figures would do. Saving these rules never deducts pay or sends a reminder by itself. With no policy saved, monitoring is off.

## Log

The **Log** tab lists every clock-in and clock-out, newest first. Each line shows the time, **IN** or **OUT**, the person, where it happened, and where it came from: Paxton Net2, NFC Badge, Manual Entry, CSV Import, TeachKloud or API.

- **Date Range** picks **Today** or **This Week**.
- **Filter by Employee** shows one person, or **All Staff**.

On the right, **Who's In** counts the people clocked in right now and lists them. If that panel can't load, it says so. It never shows zero when it simply failed to load.
