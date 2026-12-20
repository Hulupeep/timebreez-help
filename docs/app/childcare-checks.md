---
layout: default
title: "Childcare: checks and records"
parent: Page by page
nav_order: 68
permalink: /docs/app/childcare-checks/
---

# Childcare: checks and records

The records an inspector asks for: fire safety, training, staff files and proof of ratios. Policies and risk assessments have [their own page]({{ site.baseurl }}/docs/app/policies-and-risk/).

These screens are in the **Childcare** section of the menu. They show when the childcare module is on (see [Settings]({{ site.baseurl }}/docs/app/settings/#childcare)). Examples use made-up children and staff.

## Fire safety

**What it is for:** fire drills, fire duties and the emergency lighting list.

1. Record each drill straight after: the date, the evacuation time and the persons in charge.
2. Keep the fire duties, with phone numbers, and the emergency lighting list on the same page.
3. Download it for the inspector.

*Example:* Drill on Thursday: evacuated in 2 minutes 10 seconds. Recorded in one minute.

## Training

**What it is for:** a log of courses and meetings, with what expires soon first.

1. Log a course once for everyone who went.
2. Read the top of the page: what expires in the next 60 days shows first.

*Example:* First aid renewals due in January show at the top.

## Staff files

**What it is for:** each person's file as one checklist: what is on file, who checked it and what runs out.

1. The first time, select **Use this checklist** to start with the staff file checklist.
2. Open a person and record each item that is on file and when it was checked.
3. Select **Print staff files** for a dated copy. Items received but not checked are marked "To check".

*Example:* Garda vetting for a new starter: tick it on file with the date checked.

## Room phones and teams

**What it is for:** each room's phone, and who can record on it with their own PIN.

1. **Room tablets:** to add a phone, choose its use and room, name it, and press **Get an enrolment code**. On the phone, open `/child-device/enrol` and type the code. It works once, for a set number of minutes.
2. If a phone is missing, press **Report lost** (or **Revoke** to switch it off) and give a reason. If a switched-off phone tries to sync, nothing is stored and you are shown whose PINs to reset.
3. **Room team:** pick a person, a role and the rooms, and press **Add to room**. Only people on a room's team can record on that room's phone. The card says how many people have no PIN yet; they set it in [My settings]({{ site.baseurl }}/docs/app/my-settings/#room-tablet-pin).
4. A long list starts folded to one line. Press **Show all** to see it.

*Example:* A new starter in Wobblers: add her to the Wobblers room team as Room staff, and ask her to set her PIN.

This used to be under **Settings**, **Childcare**.

## Rooms and services

**What it is for:** the services each room runs (full day, part time, sessional such as ECCE), with the hours and days of each, the ratios the rule pack sets for them, and how many adults the room needs through the day.

1. Open **Checks and records**, **Rooms and services**, and pick the room.
2. Press **Add service**. Choose the type, name it, and set its hours and days. For a funded programme such as ECCE, pick the scheme and the programme calendar.
3. Read the ratios on the service card. They come from your country's rule pack; you cannot type them in. The page refuses a service the pack does not allow, such as a sessional service longer than 3.5 hours in Ireland.
4. To change a service, press **Change**. The old version is kept in the history. Press **Stop** to end it, with a reason.
5. Under **Staff through the day**, type each group of children (how many, their age, which service they are booked into, and any second service they also attend), add the staff you expect, and press **Work it out**. Each part of the day shows the adults needed and **Why**.

*Example:* A preschool room runs full day 7:45 to 17:45 and ECCE 9:30 to 12:30. 22 children aged 4 are in full day and also attend ECCE. Before 9:30 and after 12:30 the room needs 3 adults (22 at 1:8). During ECCE it needs 2 (22 at 1:11). Each child is counted once.

This is a plan, not proof. It does not yet include AIM support, room capacity, floor space or breaks. For the record of a real day, use Ratio proof below.

### Programme calendars

**What it is for:** putting a funded programme's year (for example ECCE 2026/27) and its breaks in once, so every room service on that programme follows the same dates.

1. On **Rooms and services**, press **Programme calendars**.
2. Pick the **Programme** and the **Programme year**.
3. Paste one line for each open period and each break, or choose a CSV file. Each line is: kind (`open` or `break`), start date, end date, then a label. Dates can be 2026-08-31 or 31/08/2026. Leave out centre closures and public holidays: they are added for you.
4. Press **Check lines**. The page counts the open days and weeks, Monday to Friday, after breaks and closures, and lists any problems by line. Nothing is saved until you confirm.
5. Add where the dates came from if you like, then press **Confirm**. A change replaces the whole calendar, so include every line. Earlier versions are kept.

```
kind,start,end,label
open,2026-08-31,2027-06-25,Programme year
break,2026-10-26,2026-10-30,Mid-term break
```

Below the calendar, each room service on the programme shows **Follows this calendar**, or a button to set it. A service still on the centre calendar ignores these dates: open it and set **Calendar** to the programme calendar.

*Example:* Mary Murphy pastes the ECCE year and its three breaks, checks the week count against what she submits to the funder, and confirms. Preschool and ECC now open and close on the same days.

## Ratio proof

**What it is for:** showing an inspector the adult to child ratio for a room on a day.

1. Pick the room and the day.
2. Read the verdict and every short quarter-hour, with the rule it was judged against.
3. Select **Download proof**.

*Example:* Tusla asks about Toddlers on 11 December. The page shows each 15 minutes, how many children and adults, and which were short.

The ratio needs the Irish rule pack picked and staff qualifications recorded. Without them it says "not certain".
