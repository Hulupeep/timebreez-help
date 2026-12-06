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

## Log

The **Log** tab lists every clock-in and clock-out, newest first. Each line shows the time, **IN** or **OUT**, the person, where it happened, and where it came from: Paxton Net2, NFC Badge, Manual Entry, CSV Import, TeachKloud or API.

- **Date Range** picks **Today** or **This Week**.
- **Filter by Employee** shows one person, or **All Staff**.

On the right, **Who's In** counts the people clocked in right now and lists them. If that panel can't load, it says so. It never shows zero when it simply failed to load.
