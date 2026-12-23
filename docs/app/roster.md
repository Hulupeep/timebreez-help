---
layout: default
title: Roster
parent: Page by page
nav_order: 7
permalink: /docs/app/roster/
---

# Roster

**Who uses it:** admins and managers. In the menu: **Roster**.

Build the week: put each person in a room, on a day, at set times. Rooms need the right number of staff all day. The roster is where you plan that, and it is what staff see in My Schedule.

## The views

| View | Shows |
|---|---|
| **By Staff** | One row per person, one column per day of the week |
| **By Room** | One row per room, so you can see each room's cover |
| **Timeline** | One room on one day, hour by hour. Pick the room and the date |

Move between weeks with the arrows. The heading gives the whole week, for example **Mon 14 – Sun 20 Dec 2026**, and under it where that week sits from today: **This week**, **Next week**, **In 3 weeks**, **Last week** or **2 weeks ago**. On a phone it is shorter, **14 – 20 Dec**. On any other week, **Go to this week** (**This week** on a phone) takes you to the current one. A one-line how-to sits above **By Staff**.

The **Create Shift** card says the same in its date line, for example **Mon 14 Dec (next week)**, so you can see you are on the week you meant.

### Back where you left off

When you sign in again, Timebreez takes you back to the page you were last on, and the roster opens on the week you last looked at. It remembers this in this browser, for each person and organisation, so two people sharing an office computer each get their own place back. A place older than 7 days is forgotten, and you start on this week.

## Before the first week

1. Add your rooms in **Settings, Rooms**. A new shift needs a room, so with no rooms nothing can be saved. The roster shows an **Add your rooms first** banner until you do.
2. Give each person a **home room** on their staff profile. New shifts for them then pick that room for you.

## Building the week

1. Pick the week with the arrows at the top. **Fill from Last Full Week** starts you from the last week you were fully open and rostered, or from any week you pick. If this week already has shifts you choose **Add to existing shifts** or **Replace shifts on open days**. Copying never overwrites unless you choose Replace. See [Fill from Last Full Week](#fill-from-last-week) for what it copies and what it leaves out.
2. In **By Staff**, press **+** in a person's cell for that day, or open **Staff Availability** on the left and drag them onto a day in their own row.
3. A **Create Shift** card opens. Nothing is saved yet. The room is their home room if they have one; change it if they work elsewhere that day.
4. The times start at 7:30am to 4:30pm. That is a suggestion only, not the person's own pattern. Set the shift they will actually work, then press **Create Shift**.
5. Click a shift to change it, drag it to another day to move it, or drag it into another person's row to give it to them. Timebreez checks the new person's leave and other shifts first. Hover and press the red **x** to remove it.
6. Press **Share** to send the week. You can copy the picture or a link, download it, or send it with the messaging apps your organisation switched on in **Settings, Messaging** (Telegram, Slack or Teams). See [Share the week](#share-the-week).

There is no Publish button. A shift shows in the person's [My Schedule]({{ site.baseurl }}/docs/app/my-schedule/) as soon as you create it. When the week is over and the roster matches what really happened, [close the week](#close-the-week).

### Public holidays on the roster

In **By Staff** and **By Room**, a public holiday or closed day is marked at the top of its column, and the column is tinted. The mark gives three things:

- what it is: **Bank holiday** (a national public holiday), **Holiday** (one your organisation added) or **Closure**
- its name, for example Christmas Day
- **Closed** or **Open**, from your **Operating Hours** in **Settings**

If the closure is one where staff must use leave, it also says **Staff take leave**. In **By Staff**, an empty cell on a closed day says **Closed** in place of the **+**. You can still press it to add one shift for one person, as in [Closed dates](#closed-dates).

### Closed dates

A date your organisation is closed (in **Settings**, **Operating Hours**) takes no ordinary shifts. **Fill from Last Full Week** skips it and says so, and the **Create Shift** card says **Closed on** the date and why, with a link to **Review closures in Operating Hours**. If one person really has to work that day, a manager or admin ticks **Schedule Mary Murphy for this shift only**. That covers that one shift, for that person, on that date. [On-call shifts](#on-call-shifts) can still go on closed dates.

### On-call shifts

Tick **On-call / out-of-hours shift** on a shift to mark someone as on call. An on-call shift can run a full 24 hours, and it shows an **On-call** badge on the roster, the wall chart and the staff app. Two ready-made templates come with it: **Out-of-hours on-call** (18:00 to 08:00) and **24-hour on-call** (08:00 to 08:00).

If an admin sets the hours that need on-call cover in **Settings**, **Scheduler**, under **Out-of-hours cover required**, the roster lists **Out-of-hours cover gaps** for any of those hours with nobody on call. It is off until an admin turns it on.

### Night shifts

A shift can run past midnight. Set an end time earlier than the start, for example 20:00 to 08:00, and the card says "Ends the next day. 12h shift." It counts as 12 hours on Payroll, the staff app, the Excel export and hours earned. The next-morning clock-out is matched to it, so it isn't shown as a missing clock-out. A start and end at the same time is refused: "Start and end times are the same. Change one of them."

### Cover with no room yet

A cover shift can be on the roster before anyone has chosen its room. In **By Staff** it shows on the person's row as a card with a dashed outline: **Cover**, its times and **No room yet**. It is paid like any other shift. **By Room** can't show it until it has a room.

- **Give it a room:** click it, choose the room, then press **Save Changes**. You can also change its times and leave the room for later.
- **Remove it:** hover and press the red **x**, as for any shift.

**Need cover?** is not offered on it until it has a room, because cover is asked for a room.

### Two shifts at the same time

Payroll adds up every shift, so two shifts at the same time pay the shared hours twice. If you add a shift for someone who is already rostered then, the **Create Shift** card names the other shift, with its day and times, and won't save until you choose:

- **Move the cover shift to Baby Room** (your room's name), when the other shift is cover with no room yet. It keeps its own times and no second shift is added.
- Change the times so they don't overlap.
- Tick **Add a second shift anyway**.

One shift ending as the next starts is not an overlap. On-call is only compared with on-call, so an on-call shift can sit over an ordinary one.

**Edit Shift** shows the same warning but lets you save. If it is there, change the times or remove one of the two shifts. Overlaps already on your roster are not removed for you.

**Example.** Mary Murphy has a cover shift with no room on Tuesday, 09:00 to 14:00. You add her to Baby Room that day from 09:00 to 14:00. Press **Move the cover shift to Baby Room** and she has one shift, paid once.

**Autofill** shows how many gaps the week has. Pressing it opens a preview of proposed assignments for understaffed rooms; nothing changes until you apply them.

```mermaid
flowchart TD
    A[Rooms set up?] -->|No| R[Add rooms in Settings]
    R --> A
    A -->|Yes| B[Pick the week]
    B --> C[Drag a person onto their row, or press +]
    C --> D[Card opens: check room and times]
    D --> E[Create Shift]
    E --> F{More shifts?}
    F -->|Yes| C
    F -->|No| G[Share the week]
```

## Close the week

**Close week** tells payroll the roster for that week is final. Do it on Friday, once the roster matches what really happened (sick days, swaps, early finishes).

1. Pick the week. Next to the week it says **Not closed yet**. **Close week** is the one filled button on the page; **Share** and **Export** are outline buttons.
2. Press **Close week**, then **Close week** again on the card.
3. It now says, for example, **Closed by Mary Murphy, Fri 11 Dec 15:42**. Payroll sees the same words.

A closed week is locked. Adding, changing, moving or removing a shift is refused with a message, and **Fill from Last Full Week** and **Autofill** are hidden for that week.

### Changing a closed week

1. Press **Reopen** next to it.
2. Say why, for example "Mary was out sick Tuesday". You can't reopen without a reason.
3. Make the changes, then press **Close week** again.

Payroll sees the reopen, who did it, when and the reason. If a shift in a closed week changes any other way (for example a leave approval cancels it), it is not blocked, but payroll sees a red line saying what changed, who changed it and when.

### Close the week automatically

An admin can turn on **Close the week automatically when the new week starts** in **Settings, Scheduler**. At midnight on Monday (in the time zone set there, Europe/Dublin unless you change it) last week closes itself if nobody closed it. The chip then says **Closed automatically**. A week someone reopened is never closed automatically; a person has to close it. It is off until an admin turns it on.

```mermaid
flowchart LR
    A[Open: build and edit] --> B[Close week, Friday]
    B --> C[Closed: payroll can trust it]
    C -->|Reopen with a reason| D[Reopened: payroll sees why]
    D --> B
    A -->|Monday midnight, if auto-close is on| C
```

## Fill from Last Full Week
{: #fill-from-last-week}

It copies an earlier week's shifts onto the same days of the week you are filling, and then lists everything it did not copy and why.

**Which week it copies.** It starts on the last full week, so after a Christmas closure it skips the closed week and any half week. The box names the week and how many shifts it has before you copy anything. A full week is one where no day you normally open was closed, and no day you normally roster was left empty. If none of the last 12 weeks was full, it starts on the most recent week with shifts and says what is missing.

**To copy a different week,** open **Copy from** and choose one of the last 12 weeks. For an older week choose **Pick a date** and enter any day in it. The whole week, Monday to Sunday, is copied.

What it copies and leaves out:

- **Leave in the week you copy:** a shift that was cancelled because the person was on leave then is copied back, if they are not on leave in the week you are filling.
- **Leave in the week you are filling:** a person on approved leave does not get that shift. The list names them.
- **Closed days:** days you are closed this week, and public holidays, are left empty. The list says which days. If you open on public holidays, turn on **We open on public holidays** in **Settings, Operating Hours**. To open on one holiday only, add it there as altered hours.
- **People who have left** are not copied.
- **Shifts already there** are not added twice, so pressing it again is safe.
- **Two shifts at the same time** for one person are not both copied. A shift with a room is kept over cover with no room. The list names the person, the day, what was kept and what was left out, so you can check it. A shift already on this week's roster is kept too.
- **Roles for the day,** such as who is opening, are not copied. Set them again for the new week.

The panel is green when everything was copied and amber when something was left out. The coverage warnings, the Timeline and the cover list update straight away after Fill from Last Full Week or Autofill; before, they showed the old week until the page was reloaded.

**Example.** You are building the week of 4 January. You were closed from 24 December to 1 January. The box starts on 14 to 20 December, your last full week. Mary Murphy was on leave that Friday, so her Friday shift was cancelled. She is working on Friday 8 January, so her shift is copied back.

## A shift on a leave day

If you create, edit or add a cover shift for someone with approved leave that day, a warning says a shift saved on that day stays on the rota and is paid as worked, on top of the leave. You can only save after ticking **They are working this day anyway**. Dragging a shift onto someone's leave day is refused, with the reason.

If Timebreez cannot check the person's leave for that day, Add Shift, Edit Shift and Add Cover say "Couldn't check this person's leave for this day. Check the leave calendar before saving." It does not mean they have no leave.

## Share the week

**Share** opens a picture of the week. Choose **Full roster (all rooms)** or **Room-by-room**.

- **Copy image**, **Copy link** and **Download** work for everyone.
- **Send to Telegram group** opens Telegram so you can pick the staff group. **Send to Slack** and **Send to Teams** post to the staff channel set up in Settings. These buttons work as soon as Share opens; you do not need to press Copy link first.
- If your organisation set a [roster notice]({{ site.baseurl }}/docs/app/settings/#roster-notice) and the week's first shift is sooner than that, Share warns "This rota gives less than the configured N-day notice before its first shift. You can still continue." You can still share it.
- You only see the apps an admin switched on in **Settings, Messaging**. If none is on, Share says **Choose your messaging app in Settings → Messaging**.

## Leave by the hour in the Excel export

In the **By Staff** Excel export, someone with a few hours of leave keeps their shift in the cell, with the leave beside it, for example "08:00-16:00 (Baby Room); Annual Leave 14:00–16:00 (2h)". The full shift counts in **Total Hours**, so the leave hours are not taken off there. A full day of leave shows only the leave type and adds no hours.

## Rooms in By Room

Each room's name shows its ratio and how many children it holds, for example **up to 9**. Hover it to see why: "Room holds up to 9 children. At 1:3 that needs 3 staff." Click the room name to open that room's settings.

Each day cell reads, for example, **4 on / 3 needed**. Hover it for the reason, for example "9 children at 1:3 needs 3 staff. 4 rostered: 1 spare." Cancelled and no-show shifts are not counted, and nobody is counted twice. People who have left are not shown.

| Status | Means |
|---|---|
| OK | Enough staff for the ratio and the number of children |
| Min | Exactly the staff the ratio needs, with no spare person for breaks or sickness |
| Under | Fewer staff than the ratio needs. Add staff to this room |
| Not set (grey) | The room has no number of children, so cover can't be checked. Click the room name to set it |

A room that is **Not set** is not counted as compliant, and the banner says how many rooms can't be checked.

To take someone off a day, press the **×** on their chip, or drag the chip onto the **Drop here to take Mary Murphy off** strip that shows while you drag. A person can't be moved onto a day they already work.

### Rooms with more than one service

When a room runs two or more services, for example full day care and a morning ECCE session, **By Room** shows one line for the room and a line under it for each service.

- The room line says, for example, **1 room, 2 services**. It carries the cover check, which is for the whole room and counts each person once.
- Each service line shows its hours, its ratio when your country's rules have one for that room's ages, and the people on it. Press **Add staff** on a line, or **+** when someone is already there, and the form opens with that service's hours.
- People are listed under the service their shift hours fit best. Someone there from 08:00 to 17:00 is under full day care, and the ECCE line adds "Also in the room" with their initials. To list a person under the other service, change their shift times.
- **Not running** means the service has no session that day.

The By Room export has the same lines. Set up a room's services in [Rooms and services]({{ site.baseurl }}/docs/app/childcare-checks/#rooms-and-services). To go back to one line for each room, see [Settings]({{ site.baseurl }}/docs/app/settings/#rooms-with-more-than-one-service).

*Example:* The Naíonra runs full day care from 07:30 to 17:45 and ECCE from 09:30 to 12:30. You no longer need a second room called "Naíonra ECCE" to see who is on the morning session.

## Someone has asked for a day off

A leave request that is waiting for a decision shows on the roster straight away. The person stays on the rota until it is approved.

- **By Staff:** a dashed flag above the shift, in the leave type's colour, for example "Sick Leave · asked 07:10 · waiting for approval". Requests from an earlier day show the date instead of the time.
- **By Room:** the person's chip has a small dashed tag such as "Sick Leave?", and the cell says, for example, "1 asked off, waiting for approval". They are still counted in the room's staff, so if it is approved the room is short by that many.

Approve or decline it on [Leave Requests]({{ site.baseurl }}/docs/app/leave-requests/). Approving takes the shift off the rota, and the page then tells you which shift is empty, with **Find cover on Telegram**. A type that needs no approval skips the flag: it is booked and goes on the rota as leave at once.

## Locked cells

| Cell | Why it is locked |
|---|---|
| Shaded grey | The day has passed. You can still add or change shifts there until the week is closed, so the roster matches what really happened. Once the week is closed, press Reopen and say why. |
| A leave type's name, such as Annual Leave or Sick Leave | The person is on leave that day. The cell uses that leave type's colour from Settings, the same as the wallchart. A type with no colour shows green for paid and light green for unpaid. Change or cancel the leave first if that's wrong. |
| Any cell in a closed week | The week is closed. Press **Reopen** and give a reason first. |

Hover any locked cell to see the reason.

## Who's actually in today

If an admin has switched on **Show who's actually in** (on the Paxton door setup page), shifts on the roster carry a small mark from the door and clock swipes. Today and the earlier days of the week you are looking at have marks; future days have none. A split shift gets a mark for each part, so a late return after lunch shows as **Late back 10 min**.

| Mark | Means |
|---|---|
| **in 08:02** (green) | Clocked in at that time |
| **gone 16:35** (grey) | Clocked out |
| **on site 07:55, not clocked in** | Swiped the door but has not clocked in |
| **not in · 12 min late** (orange) | Shift has started and there is no swipe |
| **due 09:00** | Shift has not started yet |

Other marks you may see: **Missing swipe**, **Check finish**, **Rota end** (the finish was taken from the rota because there was no card), **Door entry** (came through the door, which is not a clock-in) and **Door data out of date**.

Tap or hover a mark to see the arrival, the departure and where each came from: a reader, a manager who recorded it, or the rota. A finish a manager recorded names who recorded it and when. The marks only show information: the rota, no-show marking and pay are not changed. An open roster refreshes them every minute.

Approving or cancelling leave now shows on the roster straight away, without reloading the page.

## Availability

The **Staff Availability** panel lists who is free. Search by name, or press **Show Available Only**. Click a name to see that person's week. A cancelled shift does not count towards anyone's hours, so someone whose leave was approved (which cancels their shifts) no longer looks full.

Each card shows **FT** or **PT**, worked out from the person's contracted hours against your full-time day in [Settings]({{ site.baseurl }}/docs/app/settings/#leave-calculation-rules) times 5. If Timebreez doesn't know, it shows **?**, never a guess. A QQI badge shows only when a qualification is recorded.

The **Cover Pool** shows today when today is in the week you are looking at. Drag a person from Staff Availability onto the Cover Pool to add them as cover for that day.

## Full screen and a second screen

Press **Full screen** at the top of the roster:

- **Fill this screen** hides the menu so the roster uses the whole screen. You can still edit. Press **Esc** to leave.
- **Open on a second screen** opens a new window, large and **View only**, for a wall screen or a second monitor. It shows when it was last updated and refreshes by itself every minute, and straight away when someone saves a change in the main window.

## Make the week wider

- **Hide menu** (the button at the top of the main menu, on a computer) folds the main menu away. **Show menu** brings it back.
- **Staff Availability** folds to a narrow strip on the left. Press it to open the panel again. In **By Staff** it starts folded, because each row is already a person. In **By Room** it starts open.
- **Cover Pool** folds the same way. It folds by itself when nobody is available, and the strip shows 0.

Each choice is remembered in this browser. The roster also remembers whether you last used By Staff, By Room or Timeline.

## Coverage warnings

If a room falls below the staff it needs, a warning shows on the roster. The warnings and the count start from today; days already gone are left out. Fix it before the day, or the same warning appears when someone's leave is approved.

Coverage rules are set on **Compliance**, under **Coverage Rules**. A rule can run overnight, for example Reception, at least 1, 23:00 to 07:00 ("Ends 07:00 the next day."). It counts the people rostered on that room at that moment, in your organisation's time zone. A rule can also count only people with a job title or a verified credential, for example "Registered pharmacist". The roster, Compliance and leave approval all use the same count. Below the minimum is a breach; exactly the minimum is a warning.

## Short rooms first

Some organisations have a panel above the grid that lists the rooms short of staff, soonest first. It is off unless Timebreez switches it on for your organisation; to look at it once, open the Scheduler with `?layout=gaps` on the address.

- The top line says how many rooms are short, for example "3 rooms are short of staff". Rooms with enough people across the day but fewer at some times are folded under "more to check".
- Each room's row gives the day and times, for example "Mon 14: 2 short, 07:30 to 15:30".
- Pick a row for the fixes: **Add staff to** the room opens the shift form with the room, day and short times filled in. It also lists who is not rostered that day with their hours left (press **Add** beside a name), and rooms with someone to spare at that time.
- In a childcare centre, when the short day is today, **Move children** opens [Room balance]({{ site.baseurl }}/docs/app/room-balance/).
- **Hide** folds the panel to its top line, and **Show** opens it again. The browser remembers.

**Short** means fewer people rostered that day than the room needs. **Thin at times** means enough people over the day but fewer at some time. The roster can't tell how many children are in at that time, so thin is a prompt to check.

## Someone leaves early or doesn't turn up

Click their shift to open **Edit Shift**. Under **Need cover?**:

- **Leaving early:** move the end time earlier. Press **Save and find cover 15:00-18:00** (the times are the part they won't work). The shift is shortened and cover is asked for the rest.
- **Didn't turn up:** press **Mary Murphy didn't turn up: find cover**. The shift is marked as a no-show and cover is asked for the whole shift.

Timebreez asks up to 3 free people on Telegram. Free means they are active, have no approved or pending leave that day, and have no shift at the same time. Cover staff are asked first, then people who worked in that room in the last 4 weeks. Only people who have [linked Telegram]({{ site.baseurl }}/docs/app/my-settings/#link-telegram) can be asked.

Each person gets **Yes, I'll cover** and **Can't** buttons. The first Yes gets a cover shift in that room. The others are told it's covered, and you are told who is coming, on Telegram and in the inbox. If everyone says Can't, you are told that too.

## Common questions

### Why can't I drop someone on a day?

Hover the cell to see why. Days before today are locked. A person on leave that day shows their leave type and can't be dropped there; to give them a shift anyway, see [A shift on a leave day](#a-shift-on-a-leave-day). In By Staff, a person can only go on their own row. With no rooms set up, no shift can be saved. Help (the **?**) also tells you why.

### Why can't I change a shift last week?

The week is probably closed: the chip next to the week says who closed it. Press **Reopen**, say why, make the change and close it again. See [Changing a closed week](#changing-a-closed-week).

### Why does it ask me for a room?

A new shift needs a room, because room ratios depend on it. The one exception is [cover with no room yet](#cover-with-no-room-yet). Give each person a home room on their staff profile and it is chosen for you.

### Why is someone paid twice for the same hours?

Look at their row in **By Staff** for two shifts at the same time, often a room shift and a dashed **Cover** card. Remove one. See [Two shifts at the same time](#two-shifts-at-the-same-time).

### Where do the 7:30 to 4:30 times come from?

They are a starting suggestion, not the person's own pattern. Always set the real shift times before saving.

### Where do messages appear?

Confirmations and errors show as a message on the screen, not a browser pop-up.

## Help panel

Open Help on the roster and it tells you what to do next for the week you are looking at, for example whether rooms or home rooms are missing, with links to fix them.

See also [Who does what each week]({{ site.baseurl }}/docs/app/weekly-jobs/).
