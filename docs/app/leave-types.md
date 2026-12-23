---
layout: default
title: Leave Types
parent: Page by page
nav_order: 12
permalink: /docs/app/leave-types/
---

# Leave Types Help

{: .note }
This page has not been checked against the current app yet. The pages listed under [Page by page]({{ site.baseurl }}/docs/app/) as checked are up to date.


## What It Does

Set up and configure the types of leave your organization uses - Annual, Sick, Unpaid, and custom types.

## Why It Matters

Different leave types can have different rules. Track them separately for accurate reporting and compliance.

## How To Use It

1. View your **leave types** in the list. Each one is listed once, under who can pick it
2. Click **Add leave type** to create a new one
3. Set the **name and code**
4. Choose a **color** for the wallchart
5. Configure if it **deducts from entitlement**
6. **Save** the leave type

## What each type tells you

Under each name, three lines say:

- **What it does:** paid or unpaid, which allowance it comes off, and whether it needs approval. If your sick pay rule covers the type, it says the rule decides which days are paid.
- **How much it is used:** the approved bookings, how many are current or still to come, and the last day booked.
- **Where it came from:** **Imported from Timetastic**, **Standard Timebreez type** or **Added in Timebreez**. If Timetastic called it something else, that name is shown too.

## Archive a type you don't use

1. Press **Archive** on the type.
2. Read what stays and what changes.
3. Press **Archive this type**.

Nobody can pick it for new leave after that, admins included. Leave already booked under it goes ahead, and balances and pay stay as they are. The type moves to **Archived** at the bottom of the page, where **Restore** brings it back.

**Example.** The import brought in "Paid Hourly Annual leave", but a few hours off is just Annual Leave. Archive it. Mary Murphy's old bookings keep their name, and new ones go under Annual Leave.

**In the payroll file**, an archived type loses its fixed column. If someone still has hours on it in that period, its column is added after the other leave columns. If your payroll system reads columns by position, check its import setup after you archive.

**It says the type can't be archived yet?** The message says why:

| What it says | What to do |
|---|---|
| Requests are waiting for an answer | Approve or decline them |
| Other leave comes off this allowance | Archive that other type first, or change what it comes out of |
| Your sick pay rule or another leave rule uses it | Change the rule in Settings |
| Staff can switch closure days to or from it | Turn that off under Closures & Public Holidays |

**Importing from Timetastic again?** Match an archived type to one you still use.

## Requires approval

With **Requires approval** on, a manager approves each request. With it off, requests are booked straight away and managers are told. The booking still goes through the normal checks: a type that comes off an allowance must have the balance, or it stays pending for a manager. See [Leave that books itself]({{ site.baseurl }}/docs/app/leave-requests/#leave-that-books-itself).

Leave types made by the [Timetastic import]({{ site.baseurl }}/docs/app/timetastic-import/) start with **Requires approval** on. Turn it off only for types such as Sick Leave that you want booked without a decision.

## Paid or unpaid: confirm each type

A leave type the [Timetastic import]({{ site.baseurl }}/docs/app/timetastic-import/) creates is **unpaid** until a person says otherwise, and nobody has confirmed it yet. In the list it shows an amber line: "Nobody has confirmed whether this leave is paid", with **Paid** and **Unpaid** buttons.

1. Press **Paid** or **Unpaid** for each amber line.
2. The line changes to, for example, "Unpaid, confirmed by an admin on 19 Nov 2026".

Changing the **Paid leave** switch when you edit a type also confirms it. A type you create yourself here is confirmed when you save it.

This matters for payroll: paid and unpaid leave hours go to different columns in the payroll CSV.

## Comes off the allowance: confirm each type

A leave type the Timetastic import creates does **not** come off anyone's allowance until a person confirms it. Types imported before this change are also marked as not confirmed. The list shows a line: "Nobody has confirmed whether this leave comes off the allowance", with **Comes off the allowance** and **Does not** buttons. The line also says what happens until you confirm.

Requests of a type that comes off the allowance are checked against the person's balance. Other types are not. The import screen has the same step, with what Timetastic did as a suggestion: see [Timetastic import]({{ site.baseurl }}/docs/app/timetastic-import/).

## Comes out of: which balance it uses

When you add or edit a type, **Comes out of** says which balance a booking uses:

- **Its own balance**: it comes off this type's own allowance.
- **Another type**, for example Annual Leave: it comes off the person's Annual Leave balance. The booking keeps its own type, so it still shows under its own name on the wallchart and in payroll.
- **No balance (nothing is taken off)**.

A type that other types come out of keeps its own balance. When someone books it, the booking form says, for example, "Comes out of your Annual Leave balance". The balance history names both types. Cancelling puts the time back on the balance it came off.

**Example.** You add "Moving day" and set it to come out of Annual Leave. Mary Murphy books one Moving day: her Annual Leave balance goes down by one day, and the wallchart shows "Moving day".

## Unpaid leave and leave by the hour

Two switches decide what a leave type does, and they are separate:

| Setting | What it decides |
|---|---|
| **Paid leave** | Which payroll column the hours go to: paid or unpaid |
| **Comes out of** | Whether a booking takes anything off an allowance, and whose |

So "unpaid" does not by itself mean "doesn't touch the allowance". Check both. A type that is unpaid but still comes out of Annual Leave would cost someone holiday for time they weren't paid for.

Staff can book part of a day in hours on Telegram, for example `/off thu 2 hours`. See [Booking part of a day in hours]({{ site.baseurl }}/docs/app/my-settings/#booking-part-of-a-day-in-hours). Any type they are allowed to book can be booked in hours. The type's settings decide what those hours cost.

### Add an unpaid type for hours

Use this for unpaid time off for appointments, where nothing should come off anyone's holiday.

1. Open **Leave Types** and press **Add leave type**.
2. Name it, for example "Unpaid Hourly Leave", and pick a colour.
3. Set **Comes out of** to **No balance (nothing is taken off)**.
4. Turn **Paid leave** off.
5. Leave **Requires approval** on if a manager should agree each time.
6. Set **Who can book it** to **Everyone**, and save.

**Check it.** In the list the type should read as unpaid and as not coming off the allowance. Then ask one person to send `/off tomorrow 1 hour` on Telegram and pick the new type: the card must say **Doesn't come off your allowance**. If it shows "Uses:" and a balance, **Comes out of** is wrong. Press **Cancel** on the card and fix the type.

**Already have "Unpaid Leave"?** You don't need a second type. Staff can book hours against it. Add a separate hourly type only if you want the hours listed apart from whole unpaid days on the wallchart and in payroll.

**Came from Timetastic?** An imported type is not confirmed as paid or unpaid, or as coming off the allowance, until you press the buttons described above. Confirm both before staff use it.

## What staff see when they book

Staff don't need to read every leave type your centre has. **Who can pick it**, beside each type, decides where it goes:

| Choice | What staff see |
|---|---|
| **Staff, shown first** | In the list as soon as they open it |
| **Staff, under See more** | One tap away, behind a button such as **See 8 more types** |
| **Managers and admins only** | Not offered to staff |
| **Admins only** | Not offered to staff or managers |

Your choice is saved straight away, and the type moves to that group. The line at the top says what staff see now, for example "Staff see 5 types first, and 8 more under See more." The arrows change the order inside a group.

A new type starts as **Staff, shown first**. Bookings, balances and pay stay the same. Managers and admins booking for other people still see their full list.

**Example.** Your centre has 16 types, and staff sometimes ask for "Service Closure" by mistake. Set it to **Admins only**. Mary Murphy no longer sees it, and an admin can still book the closure for everyone.

On Telegram, `/off` shows the same short list, with a **See more types** button under it.

## Who can book it

**Who can book it** is **Everyone**, **Managers and admins** or **Admins only**. Others can't pick it in the app, in the staff app or on Telegram. An admin can still book it for anyone.

## Only a manager can cancel

Tick **Only a manager can cancel** for leave you book for everyone, like a closure day. Staff still see it, but they can't cancel it in the app, the staff app or on Telegram. If they try, they are told, for example, "That Service Closure can only be cancelled by a manager. Ask Mary Murphy to cancel it in Timebreez." Admins and managers can still cancel it. It is off for every type until you tick it.

## Can be booked on locked dates

When managers lock dates on the [Wallchart]({{ site.baseurl }}/docs/app/wallchart/#lock-dates), staff can't book leave on them. Tick **Can be booked on locked dates** on a type for leave nobody can plan, like sick leave: staff can still book that type on locked days. Every other check still applies. It is off for every type until you tick it.

## Common Questions

### What's the difference between paid and unpaid leave?

Paid leave (like Annual) deducts from your entitlement balance. Unpaid leave doesn't use your balance but may affect pay.

## Tips

- Use clear, recognizable names
- Choose distinct colors for each type
