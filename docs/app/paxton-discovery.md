---
layout: default
title: Paxton Setup
parent: Page by page
nav_order: 40
permalink: /docs/app/paxton-discovery/
---

# Paxton Setup

**Who uses it:** admins, when the organisation uses Paxton Net2 door access. Open **Paxton Setup** in the menu. It only appears when Paxton is switched on for your organisation.

## What it does

It connects your Paxton Net2 door system to Timebreez: which reader is which door, which badge belongs to which person, and whether the connector on your network is talking to Timebreez.

**Why it exists:** a swipe is only useful if Timebreez knows whose badge it was and what that door means. A front-door swipe means someone is on site. Only a check-in reader should start working time.

## Show who's actually in

At the top, **Show who's actually in** adds today's check-in marks to the rota and an **Ins and outs** tab on [Attendance]({{ site.baseurl }}/docs/app/attendance/). It only shows information. The rota, no-show marking and pay don't change.

## Tell admins when Paxton is not connected {#paxton-alert}

If the Paxton computer stops, new swipes don't reach Timebreez. With **Tell admins when Paxton is not connected** ticked, every admin gets a notification in Timebreez, and a Telegram message if they have linked it. It is on unless you untick it.

- **Tell them after** sets how long to wait. It starts at 30 minutes.
- There is one message a day while it is down, and one when it is back. They only go out in working hours, never on a closed day.
- A day with no swipes is not a fault, and sends nothing.
- While it is down, admins see a banner on every page saying since when and what to check. **See the connection** opens **Connector Status**.

## Reader Mappings

Each Paxton reader gets a line. **Add Reader** asks for:

- **Reader ID**, for example PAXTON-001, and a **Reader Name**, for example Main Entrance or Baby Room Door;
- **Semantic Role**: building or room, entry or exit, and the **Room** if it is a room door;
- **Does a swipe here count as working time?** Pick **Door only (presence, never starts a shift)**, **Staff check-in reader (starts working time)** or **Staff check-out reader (ends working time)**.

Staff often come in through a door before their shift starts. That is why only the check-in and check-out readers start or end working time.

## Match people

When the connector starts, and once a day after that, it sends the list of people in Net2. This tab suggests who each one is in Timebreez, by name, and says why. Check each suggestion, change it if it's wrong, or pick **Not one of our staff**, then **Confirm**. Nothing is linked until you confirm. After that, the person's swipes show on the door board.

Until the list arrives, you can link people by hand under **Card Mappings**.

## Card Mappings

**Add Card** links a badge **Card Number** from Net2 to an **Employee**. A card can be switched off and on again with **Deactivate card** and **Activate card**.

## Connector Status

This tab shows each connector installed on your local network: its status, **Last Heartbeat**, **Events Synced** and **Last Sync**. It refreshes every 60 seconds. "No on-prem connectors registered yet" means the connector isn't installed or hasn't started.
