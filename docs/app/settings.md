---
layout: default
title: Settings
parent: Page by page
nav_order: 3
permalink: /docs/app/settings/
---

# Settings

**Who uses it:** admins. In the menu: **Settings**. Settings opens on **Leave Setup**.

Type in the search box at the top to find a setting by the task, or by a room's name, and it takes you to it. Or browse: on a computer, the settings are listed in a column on the left, grouped by the job you came to do. On a phone, pick one from the **Setting** list at the top.

| Group | Settings |
|---|---|
| **Leave** | Leave Setup, Leave Types, Country Rules, Wallchart |
| **Pay** | Pay Rules |
| **Rota and rooms** | Rooms, Operating Hours, Closures & Public Holidays, Scheduler, Staffing Rules, Programs (only when you have more than one), Attendance |
| **Staff and messages** | Credentials, Messaging, Support tickets (managers and admins), Security, Org Notifications |
| **How Timebreez looks** | Vocabulary, Navigation, Features, Your sector, Childcare, Simple Mode |
| **My settings** | My Notifications, Calendar |

Managers and admins see every group. Staff see only **My settings**. Rooms is named the way your organisation calls them, for example **Rooms**.

## Decisions still open

At the top of Settings, a yellow box lists every rule that is not set yet and changes leave or pay, for example "Breaks in paid hours: not set, so the payroll file pays each shift with no break taken off", and any leave types nobody has confirmed. Press **Set it** to go straight to it. When nothing is open, the box turns green: **Nothing open. Leave and pay rules are all decided.**

## Leave Setup

### Leave defaults

These apply to everyone you invite.

| Field | What it means |
|---|---|
| Default annual allowance (days) | The starting allowance for a new person. Must be more than zero |
| Leave year starts on | The day and month your leave year resets |
| Default leave type | The type that comes off each person's allowance, usually Annual Leave. Created if it does not exist |

Press **Save leave defaults**. "Saved — your org is leave-ready" confirms it.

### Leave calculation rules

How Timebreez works out what a booking costs. Each rule applies **from a date you choose** and never changes leave that is already approved. Press **Change** next to a rule, pick the answer, set **Applies from**, write **Why** (kept with the change), and save.

| Rule | The question it answers | Answers |
|---|---|---|
| Full-time working day | How many paid minutes are in a full-time day? | A number of minutes, for example 495 for 8h 15m |
| What a half day costs | Half of 8h 15m is 4h 07½m. What happens to the half minute? | Round down (4h 07m), round up (4h 08m), never round (refuse), or a fixed length |
| Public holidays inside a booking | Does a public holiday inside a booking come off the allowance? | No, it costs nothing. Or yes, it costs the hours they were scheduled |
| Closure days inside a booking | Does a day you are closed come off the allowance? | Same two answers |
| Who may take a balance below zero | When a booking would take someone below zero, who may allow it? | Admins only, any admin or manager, only the people you choose, or nobody |
| Leave earned from hours worked | For staff who earn leave as they work, what share of their hours becomes leave, is it capped, and do paid leave hours count as hours worked? | A percent of hours worked, an optional cap in working weeks of the person's hours, and a tick for whether paid leave hours count |

A rule shown as "Not decided yet" stops any booking that needs it until you set it.

Each rule is your organisation's own, so two organisations can answer differently.

Inside **Leave earned from hours worked**, an admin can also tick **Only leave they have earned can be booked**. See [Hours staff]({{ site.baseurl }}/docs/app/hours-staff/#if-only-earned-leave-can-be-booked).

There is no built-in rate for leave earned from hours. Until you set it, people on the **Hours staff** page earn nothing and recording their hours is refused.

**Example.** Your full-time day is 495 minutes and half days round up. A half day costs 248 minutes, so two half days cost 496 minutes: one minute more than a full day. The booking's calculation shows that minute and why.

**Before a Timetastic import:** set the full-time day and the half-day rule with an **Applies from** date on or before the start of the leave year you are importing. Otherwise the balances step will not use them.

### Templates

**Choose a template** for your kind of business and press **Apply template**. It only fills rules you have not decided yet. Anything you already set is kept.

### How people report sick

Off until an admin sets it up. Until then, staff report sick with one tap and sick pay doesn't wait for a cert. Press **Set this up**, tick **Use this rule**, then choose:

| Choice | What it does |
|---|---|
| **They must ring, not only message** | Staff are told who to ring, with the number if you give one |
| **A voice note is fine instead of typing** | They can send a voice note. You set the shortest length, and the fewest words if they type |
| **Days to keep what they said, then delete it** | What they said is deleted after this many days |
| **Unpaid until a doctor's cert covers the day** | A sick day isn't paid until a manager records a cert for it, even if it comes late |
| **Ask for a cert once they are off for a few days** | You choose the day it is needed from |

**What this does** puts your choices in plain words. Set **Starts on**, say why, and press **Save the rule**. Check the wording with your HR adviser first. How many days are paid is set under [Sick pay](#sick-pay). Managers follow up on [Leave Requests]({{ site.baseurl }}/docs/app/leave-requests/#sick-reports).

## Pay Rules

The payroll system you use, the three rules only the payroll file reads, and your sick pay rule. They used to sit under Leave Setup. They are set the same way: **Change**, pick the answer, **Applies from**, **Why**, save.

| Rule | The question it answers | Answers |
|---|---|---|
| Gross pay in the payroll file | Should the payroll file work out gross pay (paid hours x rate), or carry hours only so your payroll system applies its own rates? | No, hours only. Or yes, paid hours x rate, for hourly staff only |
| Breaks in paid hours | How long is the break on a shift of a given length, and which part of it is paid? | Two lists of bands, **Paid break** and **Unpaid break**. Each band is **Shift longer than (minutes)** and **Break (minutes)**, for example "longer than 360: 30" |
| Public holidays in the payroll file | When a public holiday falls in a pay period, how many hours go in the file's bank holiday column? | None, your payroll system works it out. Or each person's weekly contracted hours divided by a number you choose, for example 5. With that choice, also pick who qualifies: everyone with a working week on the day, or only people who worked enough hours in the weeks before the holiday |

### Sick pay

**Which leave types are sick leave, and how many sick days a year are paid?** Press **Change** next to **Sick pay** and fill in:

| Field | What it means |
|---|---|
| Leave types that are sick leave | Usually just **Sick Leave**. Leave a type such as **Unpaid Sick Leave** unticked if it is always unpaid |
| Statutory sick days paid each leave year | For example 5 |
| Weeks of service before sick pay starts | For example 13 |
| Days at full pay (company sick pay) | 0 if you pay statutory sick pay only. Otherwise at least the statutory days, because company pay replaces statutory pay |

Then each sick day is marked **statutory day N of M**, **company day N of M**, **unpaid** (the paid days are used, or the person has not worked the weeks yet) or **pending** (no start date recorded). The person sees it when they book sick leave, and so does their manager on the request. It also goes in the payroll file.

There is no built-in number. Your country's statutory rule is kept as a rule pack in Timebreez. Once a reviewer has confirmed that pack, Timebreez checks your setting against it. If the law gives more days or a shorter wait than your setting, Timebreez uses the law and says so on each day. The Ireland pack is not confirmed yet.

Until you set them, the payroll file has hours only (no gross pay), takes no break off, and has no bank holiday hours. The [Payroll]({{ site.baseurl }}/docs/app/payroll/) page says so, with a link here.

**Why the three payroll rules start off:**

- **Gross pay in the payroll file** is off so Timebreez never sends a money figure your payroll system did not work out. Your payroll system applies its own rates until you choose otherwise.
- **Breaks in paid hours** is off because break rules differ from place to place (some pay lunch, some do not). Nothing is taken off until you say how long the break is and whether it is paid.
- **Public holidays in the payroll file** is off because your payroll system usually works out bank holiday pay itself. Putting hours in the file as well could pay the day twice.

**Who qualifies for public holiday hours.** If you choose **Only people who worked enough hours in the weeks before the holiday**, fill in **At least this many hours** and **In this many weeks before the holiday** (for example 40 and 5), and tick **Full-time staff qualify without the hours test** if that applies. There is no built-in number. Put where the rule comes from in the **Why** box. Hours come from the rota or clock records in Timebreez. When those do not cover every week, the person is listed on [Payroll]({{ site.baseurl }}/docs/app/payroll/#who-qualifies-for-bank-holiday-hours) for you to confirm, with no bank holiday hours until you decide.

For breaks, a shift can have a paid part and an unpaid part. For example, a 15-minute paid tea break and a 30-minute unpaid lunch on the same shift.

- **Paid break:** still paid. It shows as break time and nothing comes off paid hours.
- **Unpaid break:** taken off paid hours. For staff who earn leave by the hour, it also comes off the hours that earn leave.

In each list, the longest band a shift is over decides that part of the break. On a part day of leave, only the worked part counts. There is no built-in break length. Press **Add a paid band** or **Add an unpaid band** to start a list, and **Add a longer-shift band** for the next one. Under the lists, **What this does** works out an example shift for each band, for example "7h00 shift: 15 min paid break, 30 min unpaid, so 6h30 is paid." To save, every band needs both numbers, each longer band must start after the one above it, and there must be at least one band. A rule saved before this change still works.

### Payroll system

Under **Pay Rules**, choose **Payroll system**: Collsoft, BrightPay, Thesaurus Payroll Manager, Sage 50 Payroll, Xero Payroll, another system, or none. Staff records then name each person's payroll number the way your payroll does: **Works No.** for Collsoft, **Works number** for BrightPay, and **Payroll ID** otherwise. To use your own wording, fill in **Name for the payroll number**. Press **Save**.

## Leave Types

The kinds of leave your organisation uses (Annual Leave, Sick, Unpaid and so on), their colours and their rules. See [Leave Types]({{ site.baseurl }}/docs/app/leave-types/).

## Messaging

Choose which messaging apps your team uses. Sharing the rota, cover requests and other sends only offer the apps you switch on here. Only an admin can change these; managers can see them.

| App | What it needs |
|---|---|
| **Telegram** | Each person links their own Telegram once, in [My Settings]({{ site.baseurl }}/docs/app/my-settings/#link-telegram). Managers can send the rota to the staff group |
| **Slack** | Paste the incoming-webhook link for your staff channel (Slack: Apps, Incoming Webhooks) |
| **Microsoft Teams** | Paste the webhook link for your staff channel (Teams: channel, Workflows, "Post to a channel when a webhook request is received") |
| **WhatsApp** | Needs a WhatsApp Business account. Contact Timebreez support to set it up |
| **Email** | Uses each person's email address on their profile |

Slack and Teams show **Needs webhook link** until a link is saved, then **Ready**. Saved links are never shown to staff.

### Rota messages on Telegram

Timebreez can send each person their **own** rota on Telegram. It is **off** until an admin turns it on here.

- **Daily**, at the time you set: for example "Today you're on Toddlers, 08:00–17:00" or "You're on Sick Leave today".
- **Weekly**, on the day and time you set: the coming Monday to Sunday, one line per day with the room and hours, their own leave, or "off".

Press **Save rota messages**. Each person gets only their own shifts and leave, never anyone else's. It only goes to people who have [linked Telegram]({{ site.baseurl }}/docs/app/my-settings/#link-telegram), and people with nothing on that day or week get no message. If Telegram is switched off above, nothing goes out.

Times are your organisation's local time. A message goes out within 15 minutes of the time, and not at all if more than 3 hours have passed, so switching it on in the afternoon starts tomorrow.

**Example.** You tick Weekly, Sunday, 18:00. On Sunday at about 6pm Aoife gets "Mon: Toddlers 08:00–17:00, Tue: off, Wed: Annual Leave ...". Mary Murphy hasn't linked Telegram, so she gets nothing until she does.

## Operating Hours

### Logo

At the top of the tab, add your organisation's logo: a PNG, JPEG or WebP image, under 1 MB. Replace it with **Replace image**, or take it away with **Remove logo**. For now the logo shows here only.

If saving your opening hours fails, the page now says why.

### Special dates

Public holidays, one-off closures and days with altered hours. Press **Add Date**, pick the date, choose **Public Holiday**, **Closure** or **Altered Hours**, give it a name, and add it. The list shows every date from 1 January this year on, so a closure for next January stays listed after you add it.

Each date can have one special date. If you add a date that already has one, you are told, for example, "2 January 2027 already has a special date. Remove it from the list first, or pick another date." Only managers and admins can add them.

## Closures & Public Holidays {#closures-and-public-holidays}

A calendar of the year's centre closures and public holidays. **Enter a shutdown** adds a closure.

**A day off for a public holiday.** Some public holidays fall on a day you never open. Press **Set a day off** beside the holiday, pick the day and press **Save day off**. The centre closes that day and it counts as a public holiday, so leave booked over it costs nothing for that day. Pay for the holiday stays on its own date. If people already have leave booked or shifts that day, the page says how many. Leave already booked keeps its charge, so check it in [Leave Requests]({{ site.baseurl }}/docs/app/leave-requests/).

**Example.** St Stephen's Day is Saturday 26 December and you close at weekends. You give Monday 28 December as the day off.

**Let staff make a closure day unpaid.** Off until an admin turns it on. Choose the leave type closure days are booked as, and the unpaid type a switched day becomes, then press **Turn on for staff**. Staff can then [make a closure day unpaid]({{ site.baseurl }}/docs/app/staff-app/#make-a-closure-day-unpaid) and get the leave back. If you turn it off, days already switched stay as they are.

## Scheduler

### Close week

**Close the week automatically when the new week starts.** Off unless an admin turns it on. When on, at midnight on Monday last week's roster closes itself if nobody closed it, and payroll sees **Closed automatically**. A week someone reopened stays open until a person closes it. Set the time zone for "midnight on Monday" in the box below it (Europe/Dublin unless you change it), then press **Save**. Only admins can change it. See [Close the week]({{ site.baseurl }}/docs/app/roster/#close-the-week).

### Staff check their hours before payroll

Tick **Tell staff their hours when a manager closes the week** to send each person their own hours on Telegram when the week is closed. Off until an admin turns it on.

- **Reply by, the week after:** the last day to say something is wrong. Choose a day before you run payroll.
- **If something is wrong, contact:** the person named in the message.

Press **Save hours check**. See [Tell staff their hours]({{ site.baseurl }}/docs/app/roster/#tell-staff-their-hours-when-the-week-closes).

### Roles and duties

Write down what each role does, so someone new can follow it. People see the duties for the roles they hold. A role doesn't change what anyone can open in Timebreez.

1. Press **Add opener**, or **Add another role** for anything else.
2. Choose who holds it: one person each day, the people you name, or everyone on a shift in a room.
3. Write the duties, one per line. For a role held by one person each day, there is also a list **To do the working day before**.
4. For a daily role, tick **Send a Telegram message the working day before** and set the time. Managers on Telegram are told if nobody is chosen, or if the person can't be reached.
5. Press **Save role**.

For a daily role, you then choose the person [above the roster]({{ site.baseurl }}/docs/app/roster/#who-opens-each-day). A role can also be part of another, for example Training as part of Room leader.

### Staff hours colours

The colours of the **Staff Availability** cards on the roster: **Full hours**, **Short of hours** and **Over hours**. They start as green, orange and red. Press **Save Changes** after changing them.

### Roster notice

**How many days of notice should managers give before the first shift?** Off until an admin sets a number of days. When set, sharing a rota whose first shift is sooner than that shows "This rota gives less than the configured N-day notice before its first shift. You can still continue." The rota still shares.

### Rooms with more than one service

**Show each service on its own line.** On unless you turn it off. A room that runs, for example, full day care and a morning session shows a line for each on **By Room**, under the one room. Staff are counted once, for the whole room. Press **Save Changes** after changing it. See [Roster]({{ site.baseurl }}/docs/app/roster/#rooms-with-more-than-one-service).

### On-call cover

**Out-of-hours cover required** sets the hours that need someone on call, for example weekends all day. When it is on, the roster warns about hours with nobody on call. **On-call shift templates** lets you mark a template as on-call. Off until an admin turns it on. See [On-call shifts]({{ site.baseurl }}/docs/app/roster/#on-call-shifts).

### Night premium and 48-hour roster cycle

For organisations that pay a night premium. Tick **Enable night-premium shift flags and 48-hour roster-cycle average**, choose the **Roster cycle length** (1 to 6 weeks) and the date it starts, and press **Save night and cycle rules**. Shifts that qualify get a badge on the roster and are counted per person in payroll and its downloads, and anyone whose average week goes over 48 hours across the cycle is flagged. The card shows the rule it uses and its source. Leave the amount blank to count shifts only. Off until an admin turns it on.

## Security

Your own two-step sign-in, and for admins the switch **Everyone here must use two-step sign-in**. See [Two-step sign-in]({{ site.baseurl }}/docs/app/signing-in/#two-step-sign-in).

## Support tickets

When staff send `/support` to the Timebreez bot on Telegram, each message becomes a ticket for your workplace. Your hired support agent answers it. **Settings**, **Support tickets** is a logbook for admins and managers: what staff sent and what the agent did. The one thing you can do there is **Mark the visit as done** on a ticket that needed someone to walk over and help.

If support tickets are off, `/support` tells staff to email support@timebreez.com instead. If they are on but no support agent is hired yet, the page says so. Ask Timebreez to set either up.

## Features

Admins choose which parts of the app appear in the menu. **Leave Management** is always on. The others can be switched off:

| Feature | Screens |
|---|---|
| **Scheduler / Roster** | Roster, My Schedule |
| **Payroll** | Payroll |
| **Live floor (rooms, check-in, attendance)** | Control Desk, Headcount, Reality Panel, Compliance, Children, Attendance, Ops Inbox, and the reconciliation screens |
| **Insights (analytics, staff care)** | Analytics, Staff Care |

**Children** and **Headcount** also need the childcare module on (see [Childcare](#childcare)).

Live floor and Insights are on for every organisation until an admin switches them off. Switching a feature off removes it from the menu, and its screens say "This screen is switched off for your organisation". Nothing is deleted. Switch it back on here and everything is as it was.

## Your sector

A sector adds the rules, staff file and words for your kind of business. Until an admin chooses one, nothing changes. A business that [started itself]({{ site.baseurl }}/docs/app/signing-in/#starting-a-new-organisation) chose one then.

1. Open **Settings**, then **Your sector**. Pick one from the list.
2. Read **What will change**.
3. Press the button that starts with **Use**, for example **Use Nursing home**.

Your own words and opening hours are kept if you ever changed them. Documents already on staff files are kept too. Only an admin can change the sector.

| Sector (Ireland) | What it adds |
|---|---|
| **Nursing home** | A check for a registered nurse on duty day and night, the nursing home staff file, policies and risk assessments |
| **Disability centre** | A check for someone on duty day and night, the disability centre staff file, policies and risk assessments. A nurse check is there too, off until you turn it on |
| **Pharmacy** | A check for a registered pharmacist whenever you are open, the pharmacy staff file, policies and risk assessments |

The other sectors, such as hotel, restaurant, café and shop, set words, opening days and usual shift times only. The three in the table also get their own section in the menu for managers and admins.

The rules are taken from the published law. No qualified person has reviewed them in Timebreez yet, and the page says so. Check them against your own advice.

### Who must be on duty

Managers and admins open **Who must be on duty** in the sector's menu section. It checks the roster for the next two weeks, hour by hour, across the whole building. **Check four weeks** looks further ahead.

- Each gap is listed, soonest first, for example "Mon 4 Jan, 20:00 to midnight. No registered nurse on the roster." Press **Fix on the roster** to open that week.
- People on leave, off sick or on call don't count.
- A nurse or pharmacist counts only when their registration is on their [staff file]({{ site.baseurl }}/docs/app/childcare-checks/#staff-files), checked by a manager and in date. If nobody has one yet, the page says **Needs a registration** and links to **Open staff files**.
- An admin can press **Turn this rule off** and give a reason. The name, date and reason are kept.

This is the plan, not proof of who turned up. For that, use [Attendance]({{ site.baseurl }}/docs/app/attendance/).

## Childcare

**Childcare module: on** or **off**. It decides whether the child screens are in the menu. When it is on, they sit together in one **Childcare** section of the menu, in six groups that follow the day: **Every day**, **Parents**, **Children's records**, **Every week**, **Learning**, and **Checks and records**. Each group folds. Until you choose, **Every day** is open, and the group of the page you are on opens by itself. The line under it says where the setting came from: the default for your business type, or the admin who set it and why. To change it, press **Switch on** or **Switch off**, type why, and confirm.

When it is on, more parts show. An **On this page** list at the top jumps to each one.

- **Country rules (policy pack):** the country rules your ratios are checked against. Pick one under **Use a pack**, choose the date it applies from, and press **Select pack**. It says whether a named reviewer has checked the rules, and lists any house rule that is stricter than the pack, with who approved it and why. With no pack, ratio checks show "no pack".
- **Breaks and cover:** how staff breaks are planned and covered in the rooms. It is on the **Scheduler** tab. See [Breaks and cover]({{ site.baseurl }}/docs/app/break-cover/).
- **Room phones and teams, the week's menu and learning set-up** moved to their own places in December 2026. The **Elsewhere in Childcare** card links to each: [Room phones and teams]({{ site.baseurl }}/docs/app/childcare-checks/#room-phones-and-teams), [Week's menu]({{ site.baseurl }}/docs/app/childcare-every-week/#weeks-menu), and **Set up** on [Learning stories]({{ site.baseurl }}/docs/app/childcare-learning/#learning-stories).
- **Staff messages and family groups:** two switches, off by default: staff can message each other, and staff can make a group with several families. See [Parents]({{ site.baseurl }}/docs/app/childcare-parents/#families).
- **Centre settings:** for example how long a tablet check-in has to be confirmed, when a child counts as not arrived, and how many wrong PIN tries lock it.
