---
layout: default
title: Leave Requests
parent: Page by page
nav_order: 6
permalink: /docs/app/leave-requests/
---

# Leave Requests

**Who uses it:** admins and managers approve here. Staff request leave on [My Leave]({{ site.baseurl }}/docs/app/my-leave/), on the [staff app]({{ site.baseurl }}/docs/app/staff-app/) or on [Telegram]({{ site.baseurl }}/docs/app/my-settings/).

## What it does

Lists every time-off request for your organisation. You check what each request costs, then approve or deny it. Approving takes the time off the person's balance, and cancelling gives it back. Their card on [Employees]({{ site.baseurl }}/docs/app/employees/) shows the new balance straight away.

## Finding requests

The filters under **Show leave for** narrow the list (and the downloads below) to the people, dates and status you pick.

The requests are grouped as **Pending**, **Approved**, **Denied** and **Canceled**. Each group shows 20 at a time. At the bottom of a group it says, for example, "Showing 20 of 85". Press **Show 20 more (65 left)** to see the next ones.

For managers and admins, the requests waiting for a decision come first, at the top of the page under **Waiting for you (N)**, above the filters, downloads and carry-over. When nothing is waiting it says so. **Request Leave** (top right) is an outline button for managers, because the page's main job for them is deciding.

## Approving a request

Each request is a card. The card shows what the leave takes from the person's allowance, right above the buttons. Press **Approve** once: that records the figure you were shown and approves the request in one go.

**How was this worked out?** opens the full calculation: the days, the hours the person was scheduled, and any public holidays or closure days in the booking. Use it when you want to check a figure. It is never a required step.

A manager whose **Can approve leave** box is unticked (a room leader) sees the card without **Approve** or **Deny**, and the line "You don't approve leave. An admin can change this on your Employees record." See [Room leaders who don't approve leave]({{ site.baseurl }}/docs/app/employees/#room-leaders-who-dont-approve-leave).

If approving would leave a room short of staff, the Approve button is amber or red. You are shown which days are short. To go ahead you press **Approve Anyway** and give a reason. The reason is kept in the audit log.

If your organisation has a coverage rule that counts only qualified staff (for example "Registered pharmacist" on the dispensary), the card warns first: "Approving this leaves too few qualified staff on duty", with the day, the room and how many are left against how many are needed.

If the figure changes between the card loading and your press (someone edited the person's terms or the rota), nothing is approved. The card shows the new figure and you press Approve again.

**Example.** Mary Murphy books Monday to Wednesday. She is rostered 8h 15m (495 minutes) each day. The card says the leave takes 3 days, 24h 45m. You press Approve and her balance drops by 1,485 minutes.

## Leave that books itself

A leave type with **Requires approval** off (usually Sick Leave) needs no decision. When someone asks for it, Timebreez books it straight away and puts it on the rota. A type that comes off an allowance still has to pass the balance check; if it doesn't, it stays pending for you to decide.

Managers and admins still see it first. It shows at the top of the page under **Booked automatically (N)**, with no Approve or Deny:

- "Mary Murphy is off: Sick Leave, Thu 10 Dec."
- "Booked automatically 10 Dec 2026 07:10. This type needs no approval, so nobody approved it."
- the shifts it took off the rota, each with **Find cover on Telegram** and **Open rota** (see [After you approve](#after-you-approve-fill-the-empty-shift));
- **Got it**, which moves the card to Approved. It also moves there by itself after the last day of the leave.

To undo one, use **Cancel leave** on the approved card. The manager's Telegram message says **Leave booked** instead of Leave request, with no Approve or Decline, and names any shift that is now empty.

## Sick reports

This panel shows only if your organisation has turned on the rule for [how people report sick]({{ site.baseurl }}/docs/app/settings/#how-people-report-sick). It is for people who approve leave.

- **I spoke to them** records that you talked, with your name and the time.
- **See what was said** opens their words or voice note. It is private to people who approve leave, and is deleted after the days set in the rule.
- **Record cert**: copy the first and last day written on the doctor's cert, not the day you got it, then press **Save cert**. If it doesn't cover all the days, the page says so.

Where the rule says so, a sick day with no cert is unpaid. A cert that comes late still counts: payroll checks the sick pay again, even for a closed week. When a manager books sick leave for someone, that counts as having spoken to them.

## After you approve: fill the empty shift

Approving leave in a week that is already rostered takes the person's shifts on those days off the rota. Under the approved message the page now says so, for example "Mary Murphy was rostered that day, so that shift is now off the rota. Fill it:", and lists each shift, such as "Baby Room, Thu 10 Dec 08:00-16:00 is now empty."

- **Find cover on Telegram** asks free staff to take the shift, the same way as [Someone leaves early or doesn't turn up]({{ site.baseurl }}/docs/app/roster/#someone-leaves-early-or-doesnt-turn-up). The message they get says "Someone is off that day." The result shows under the button.
- **Open rota** opens that week on the Roster, By Room.

## Leave for someone with no employment terms

**Employment terms** are a person's contract details in Timebreez: the date they start from, their employment status, how many days a week they work and how many hours a day. You set them on the person's card on the **Staff** page. Timebreez uses them to work out exactly what each day of leave costs.

When someone has no employment terms (or no confirmed working week) for the dates, the card shows an amber box labelled **Estimated** instead of an exact figure. The estimate is worked out like this, day by day:

| Day | Counts as |
|---|---|
| They are on the rota that day | Their shift, less any unpaid break your break rule gives |
| There is a rota that day but they are not on it, unpaid leave | 0 |
| There is a rota that day but they are not on it, **paid** leave | Not guessed. You are asked for the hours, see below |
| No rota has been made that far ahead | Your organisation's full-time day (set in [Settings]({{ site.baseurl }}/docs/app/settings/)) |
| Saturday, Sunday or a public holiday | 0 |

**What to do, in order of preference:**

1. **Best: set their employment terms.** Press **Set Mary Murphy's employment terms** in the box. It opens their Staff card. After that every leave for them is worked out exactly and the box goes away. Confirming their working week also works out requests that are already waiting, if every day can be worked out. Nothing is approved for you: check the new figure, then press **Approve**. Hours you typed yourself stay as they are.
2. **For this request, Approve is fine.** The estimate is saved with your name and how it was worked out, so anyone can see later where the figure came from.
3. **Only if you know their real hours differ on these days,** press the small **Change the hours** link under the card. Type the hours for each day (`7.5`, `7,5`, `7.333` or `7:30`; a blank day counts as 0). If a day can't be read, the box names that day and what you typed, keep or edit the reason, and press **Save hours**. Then approve.

### Hours needed: paid leave when they are not on the rota

Someone who is off sick has often been taken off the rota already, so an empty rota doesn't mean they don't work that day. For paid leave Timebreez asks you instead of saving 0, because a paid day at 0 is a day nobody gets paid for. The box is labelled **Hours needed** and **Approve** waits.

For each day, do one of these, then press **Save hours**:

- **They would have worked:** type the hours.
- **They never work that day:** leave it blank and tick **Not a working day**.

**Example.** Mary Murphy is out sick Monday to Wednesday and was taken off the rota. She works Monday and Tuesday but never Wednesday. You type 8 for Monday, 8 for Tuesday, and tick **Not a working day** for Wednesday. Payroll pays 16 hours of sick leave.

If an older booking was saved at 0, **Payroll** works the day out from the person's working week. If they have none for that date, the pay file stops and names the person and the day. Set a working week that covers the date and the file opens again.

Press **Why an estimate, and what should I do?** in the box for the same advice on the card itself.

**Example.** Mary Murphy has no employment terms and books Wednesday 30 December to Monday 4 January. She is on the rota Wednesday (8:00 to 17:00, with an unpaid 45-minute break, so 8h 15m) and not on it Thursday. Friday 1 January is a public holiday. The rota stops at Sunday, so Monday uses your full-time day of 8h 15m. The card says **Takes about 16h 30m**. You approve, and then set her employment terms so her next leave is exact.

If you press Approve on an estimate and it would take more than the person has left, the refusal says the figure is an estimate. The hours box opens: if their real hours on those days are fewer, type them in **Hours this leave costs** and press Approve again. **Change the hours** stays on the card while the request is waiting, even after hours were typed once.

If hours were already typed on the request, the refusal does not call them an estimate. It says the figure is the hours on record for those days: if they are not the person's real hours, change them in **Hours this leave costs** and press Approve again; if they are right, the person does not have enough leave left in that year.

If your organisation has no full-time day set and there is no rota for some of the dates, Timebreez cannot estimate those days. The hours box opens on its own, and Approve waits until you type the hours or set the full-time day.

## Denying a request

Press **Deny** and type the reason. The person sees it with the request.

## Booking leave for part of a day

Press **Request Leave**. For one day, the **Duration** choices are **Full day**, **Morning**, **Afternoon** and **Exact hours**. With **Exact hours**, pick a **Start time** and a **Finish time** in 15-minute steps. The form shows the working time it costs before you send it.

The **Working days** line counts only the days the person works, so weekends off are not in it. When Timebreez can't give a figure, the line says why, for example **Select a leave type** or **See the note below**. It never shows a guess.

Timed leave shows on the roster for just those hours, so the person is still counted for the rest of the shift, and payroll and its downloads use the same minutes. Approving it leaves the shift on the roster. Times in a planned break, or overlapping other leave, are refused with the reason.

## Messages you may see

| Message | What it means | What to do |
|---|---|---|
| The figure changed since this card loaded | Something the cost depends on changed (dates, terms, rota, a rule) | Check the new figure on the card and press Approve again |
| Your account is not linked to an employee record | Your login has no staff record, so the approval cannot be put in your name | Ask an admin to link your login to your staff record |
| Estimated: no employment terms | The person has no employment terms for these dates, so the figure is an estimate | See [Leave for someone with no employment terms](#leave-for-someone-with-no-employment-terms) |
| Hours needed: no employment terms | It is paid leave and the person is not on the rota, so Timebreez can't tell what to pay | See [Hours needed](#hours-needed-paid-leave-when-they-are-not-on-the-rota) |
| Days not calculated | Timebreez could not work out or estimate what this request costs. The **Why** line says what is missing | Do what the **Fix** line says |
| No figure yet for someone whose allowance is in hours | The person has no employment terms, so the cost can't be worked out when booking | Submit it anyway, then open it here and type what each day costs: the hours box opens on its own when there is no estimate, otherwise press **Change the hours**. The form calls this **Enter hours**. Approval waits for those hours. Staff are told their manager types the hours |
| Not enough leave: this needs 3 days (24h) and the balance is 2 days (16h), so it is 1 day (8h) short | The booking needs more than the person has left. Amounts are in the person's own unit: days with the hours when they have a confirmed working day, hours otherwise. A booking in next year names that leave year | Shorten the booking, book a type that does not come out of the allowance, or authorise an overdraft with a reason |
| They are already off on these dates | The dates overlap leave that is already approved, so nothing is booked and nothing comes out of the balance | To record the days as a different type, cancel that leave on Leave Requests first, then book again |
| This request also has days outside that leave | Only some of the dates overlap leave already booked or requested, so the request was not submitted. The message names the days still free and the days that clash | To book the free days, change the dates to leave out the clash. To book all the dates as a different type, cancel the existing leave first, then book again |
| They have no Annual Leave balance, so the … this asks for cannot come out of it | The leave type comes out of another type's balance (for example Annual Leave) and the person has no balance of that type | If the type should not come out of a balance, an admin sets **Settings > Leave Types >** the type **> Comes out of: No balance**. Otherwise an admin gives the person that balance |
| The leave year that 4 Jan 2028 falls in is not open yet | No allowance has been set up yet for the leave year those dates fall in, so leave from that date can't be booked | An admin opens that leave year on **Leave Years** first |
| Cover check is off: Mary Murphy has no home room | The person has no home room, so Timebreez cannot check room cover for this request | Give them a home room so cover is checked |

A refusal stays on screen until you close it, so you can read it.

When you book leave, the form names the leave year its balance is for, for example **Annual Leave 2027**. Leave in next year is checked against next year's balance, not this year's. A booking that runs across two leave years shows one year's part, labelled for example **This request, 2026 part:**.

## Closure days someone wants unpaid

If an admin has turned on [closure days that can be made unpaid]({{ site.baseurl }}/docs/app/settings/#closures-and-public-holidays), staff switch their own until the day before. The people who approve leave get one message each time. After that, or once pay for the week is closed, someone who approves leave does it from the person's page on **Employees**. If pay is already closed or the file was already made, the page warns you to correct your payroll system too.

## Downloads

Under **Download a spreadsheet (CSV)**:

- **Download leave list (n)**: the requests the filters show, one row each. Every booking is loaded, however many there are, so a date range far in the past is complete.
- **Download balances**: each person's balance today, per leave type. After the first six columns come **Balance Hours**, **Leave Year Start** and **Leave Year End**, the year's **Allowance** in working days and hours, what has been **Used, Booked or Adjusted** since, in days and hours, and **Next Leave Year Start** with next year's balance once it is open. When a balance has no leave-year record those columns are blank, not 0.

**Example.** Mary Murphy has 20 days for 2026 and has used 6. Her row shows Allowance 20.00, Used, Booked or Adjusted 6.00 and Balance 14.00 working days, with the same figures in hours beside them.

Neither is the payroll file. For pay, use [Payroll]({{ site.baseurl }}/docs/app/payroll/).

## Carry-over requests

Above the list, **Carry-over requests** shows the organisation's rule, requests waiting for a decision, and recent decisions. See [Carry-over]({{ site.baseurl }}/docs/app/carry-over/).

## Common questions

**Why can't I approve straight away?**
Because leave is pay. Timebreez shows you the figure it will deduct and records that you looked at it before you approve.

**Can I cancel leave that is already approved?**
Yes. Press **Cancel leave** on the approved card. Before anything changes, the card shows what cancelling does, from the figures Timebreez recorded:

- how much leave goes back, and the balance for that leave year before and after, for example "Annual Leave left goes from 12 days to 14 days";
- how many rota shifts come back, so payroll counts those days as worked. If none come back, it asks you to check the person's hours on the roster;
- if a pay week is already closed, that payroll will show it as changed after close, so correct it in your payroll system too.

Press **Cancel Mary's leave** to go ahead, or **Keep it**. If nothing was taken off a balance, it says nothing is given back.

**How do I change approved leave to other dates or another type?**
Cancel it, then book the right days again (drag across them on the [Wallchart]({{ site.baseurl }}/docs/app/wallchart/)) and approve them.

**Where do I import balances from a spreadsheet?**
Use the [Timetastic import]({{ site.baseurl }}/docs/app/timetastic-import/) instead. It checks every balance against Timetastic before you sign it off.
