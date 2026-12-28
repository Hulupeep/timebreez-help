---
layout: default
title: Wallchart
parent: Page by page
nav_order: 11
permalink: /docs/app/wallchart/
---

# Wallchart

**Who uses it:** everyone. In the menu: **Wallchart** or **Leave Map**.

A calendar of who is off, one row per person. Managers and admins see everyone's leave in full. What staff see depends on a setting (see [What staff see](#what-staff-see)).

## Month, 2 weeks or week

The wall shows a **month** by default. Press **2 weeks** or **Week** to see less. Your choice is remembered next time. Move with the arrows, or pick a month to open it from its 1st.

When you change the view while today is on screen, the new view includes today. If today isn't on screen, it opens at the first day you were looking at.

**Compact** gives thinner rows and narrower days, so a whole month fits on a laptop screen. **Expanded** shows each person's name, role and picture.

Bank holidays show on the wall and in each person's year. The wall has no Share button; to send the rota, use **Share** on the [Roster]({{ site.baseurl }}/docs/app/roster/#share-the-week).

Above the wall, a line counts the people shown and the leave requests in the period. When you filter by room, both counts are for that room's people only.

## Book leave from the wall

Click an empty day, or drag across several days, to book leave for those dates. The booking form opens with the dates filled in.

- Managers and admins can book on any row. The booking is for that person.
- Staff can book only on their own row, when **Staff can see who is off** is on.

## Lock dates

Managers and admins can stop staff asking for leave on certain days, for example an inspection week.

1. Press **Lock dates**.
2. Choose the dates, and who the lock is for: **Everyone**, **One room** or **One person**.
3. Say why. Staff see the reason.
4. Press **Lock these dates**.

Locked days show a padlock. Hover it to see the reason. Staff can't request leave on a locked day, except a leave type set to **Can be booked on locked dates** (for example sick leave, see [Leave Types]({{ site.baseurl }}/docs/app/leave-types/#can-be-booked-on-locked-dates)). Managers and admins can still book. Leave already booked stays as it is. To remove a lock, open **Lock dates** and press **Unlock** next to it.

## One person's year

Click a person's name to see their whole year, month by month. Each leave day shows its type when you hover it. A dashed outline means the leave is waiting for approval. Green is a bank holiday. Staff can open their own year.

## What staff see

This depends on **Staff can see who is off** in [Settings]({{ site.baseurl }}/docs/app/settings/), tab **Wallchart**. It is off unless an admin turns it on.

- **Off:** staff see **Team Coverage** (how busy each week is) and a **My Leave** list with their own leave. If they have none, it says "No leave booked for this period".
- **On:** staff see everyone's row, with a grey **Off** block on the days a colleague is away. They never see the type of leave or the reason. Their own row is in full colour, and they can click or drag on it to book.

With **Anonymous Mode** also on, staff see "Someone - Time Off" instead of names.

The same setting decides what staff see everywhere else, not only on the wall:

- **Booking leave.** With it off, the "also off on these days" list on a staff member's booking is empty. With it on, it names who is off and on which day, with the type shown only as **Off**. Managers and admins always see the full list.
- **Team Leave** on the staff app's Leave tab only shows when it is on.
- **Cover tools** (Find Cover, available cover staff, who is off duty) are for managers and admins only. A staff login can't use them to see who is off or a colleague's phone number.

**Example.** Your setting is off. Aoife books Friday off. Her form doesn't say that Mary Murphy is also off Friday. Her manager, approving it, sees both names.

## Leave someone already took

You can record leave after the day. On the wall, a manager clicks or drags across the past days on the person's row and books it as usual. In Telegram, staff write the date, for example `/off 25 nov sick`. A day and month with no year counts as this year if it is up to 60 days back; further back than that, the bot reads it as next year, so add the year.

**Example.** On Monday 30 November, Mary Murphy realises she never booked last Thursday. She sends `/off 26 nov annual`, checks the card, and presses **Confirm**.
