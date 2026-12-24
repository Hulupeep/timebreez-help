---
layout: default
title: Payroll
parent: Page by page
nav_order: 8
permalink: /docs/app/payroll/
---

# Payroll

**Who uses it:** admins. In the menu: **Payroll**.

## What it does

Shows, for one pay period, each person's hours and leave, lists the exceptions to resolve, and lets you download the figures. Gross pay is only worked out if you choose it in [Settings]({{ site.baseurl }}/docs/app/settings/), **Gross pay in the payroll file**, and never for salaried staff. With it off, the **Total Gross Pay** card reads **Not worked out**: your payroll system works out pay from the hours.

## Breaks and public holidays

A box above the table says how breaks and public holidays are paid this period, from your settings (**Breaks in paid hours** and **Public holidays in the payroll file**):

- With a break rule, it reads for example "Breaks: Paid (nothing comes off paid hours): over 4h30 worked, 15 min. Unpaid (taken off paid hours): over 6h00 worked, 30 min." Only the unpaid part comes off hours worked. The rule is looked up for each day. Scheduled hours stay as rostered.
- With no break rule: "each shift is paid from start to end".
- If a public holiday falls in the period, it is named, with how it is paid. With no rule set, this line is amber and the file has no bank holiday hours.
- Anyone with no confirmed working week is named, with no bank holiday hours: their weekly hours are unknown, so nothing is guessed.

- Each public holiday uses the person's employment terms in force on that day. Someone who started after the holiday gets no bank holiday hours for it.
- Someone whose pay record says **Salaried** is not paid by the hour. Their hours-worked and bank holiday columns are 0, and their worked and bank holiday hours go in **salaried_hours** for information. The page names them: "Salaried, so no hours are paid by the hour". To change it, change the person's pay record on [Employees]({{ site.baseurl }}/docs/app/employees/#payroll-tab).

**Example.** The rule is weekly contracted hours divided by 5. Mary Murphy is contracted 30 hours a week, so a public holiday in the period puts 6 bank holiday hours on her line, paid.

## Who qualifies for bank holiday hours

If your rule for **Public holidays in the payroll file** has a qualifying test (set in [Settings]({{ site.baseurl }}/docs/app/settings/#leave-calculation-rules)), a table lists each person and each public holiday in the period: the hours counted, whether they qualify, their bank holiday hours, and the reason.

| Qualifies column | Means |
|---|---|
| **qualifies** | They worked at least the hours your test needs in the weeks before the holiday |
| **qualifies (full-time)** | Full-time staff skip the test, because you ticked that |
| **does not qualify** | Every week is recorded and they worked fewer hours than needed. No bank holiday hours |
| **payroll to confirm** | Timebreez can't be sure: some weeks have no rota or clock record yet, or some hours are on days that also have approved leave |
| **not employed then** | They started after the holiday, or had no working week in force that day |
| **no test set** | Your rule has no qualifying test, so everyone with a working week that day gets the hours |

Hours come from the rota or clock records in Timebreez, after any unpaid break. They are never read from contracted hours.

Anyone marked **payroll to confirm** is named above the table. No bank holiday hours go in the file for them until you decide. **Download bank holiday check** gives this table as its own file; the Collsoft file is not changed.

The page also says the qualifying rule is your organisation's setting and has not yet been checked by a named payroll reviewer.

**Example.** The test is 40 hours in the 5 weeks before the holiday. Mary Murphy worked 42 hours in those weeks, so the reason reads "42 h worked ..., at least 40 needed: qualifies".

## When a period is a draft

An amber banner at the top says why the period is a draft. You will see one of these:

| Banner | What it means |
|---|---|
| Draft, not for payroll: this organisation has no pay basis set. | Timebreez does not know whether pay follows the roster or a clock |
| Draft, not for payroll: N hours have no complete clock-in and clock-out record. | Some shifts are missing a clock-in or clock-out |
| Draft, not for payroll: these are rostered hours, not hours anyone measured. | Pay follows the roster. Check every line |
| Draft, not for payroll: N leave days are priced from the working week, not a recorded calculation. | Hours are measured, but some leave days have no recorded calculation. Check those leave lines |

While a period is a draft, **Certify & Export** is switched off and says why underneath. **Download draft CSV** is then the filled blue button: use it to get the figures and check them against your payroll system. A clock-based period where every leave day has a recorded calculation is not a draft.

The certified file is named after the Monday of the pay week, for example `payroll_2026-12-07_abcdef01.csv` for the week of Monday 7 December. The letters at the end are the start of the file's fingerprint.

## Leave lines

Every day of approved leave in the period gets a leave line, even when the person had no shift that day. Leave imported from Timetastic counts too. On a day with a shift, the leave hours come off the shift and the rest is paid as worked. Leave with set times comes off by the clock: only the part of the shift outside the leave is worked time, and an unpaid break that falls inside the leave isn't taken off a second time. A whole-day booking takes the whole shift; a half day takes only its hours.

Press **Why** under a person's leave to see each day: the date, the leave type, the hours, and where the hours came from:

- **from the leave calculation**: the cost recorded when the leave was booked;
- **hours booked in Timetastic**: a one-day booking made in hours in Timetastic;
- **from the confirmed working week**: no recorded calculation, so the person's working week was used.

A Timetastic booking imported twice is paid once.

**Example.** Mary Murphy is rostered 8 hours on Thursday and has a half day of annual leave that costs 4 hours. Her line shows 4 hours worked and 4 hours of Annual Leave, and **Why** says "from the leave calculation".

## When export is stopped

These stop **Certify & Export** and **Download draft CSV** until they are fixed. A red box says which:

| Message | What to do |
|---|---|
| Payroll can't be exported until these are confirmed: ... | Someone took that leave this period and nobody has said whether it is paid. Each type is listed with its hours this period, any days with no hours yet, and whether those hours count as paid, unpaid or neither for now, for example "Training: 7.5 hours this period, counted as unpaid for now". Press **Paid** or **Unpaid** on [Leave Types]({{ site.baseurl }}/docs/app/leave-types/) |
| Payroll can't be exported: N leave days have no hours yet | Confirm the person's working week on [Employees]({{ site.baseurl }}/docs/app/employees/), or type the hours on the booking in [Leave Requests]({{ site.baseurl }}/docs/app/leave-requests/) |
| Payroll can't be exported: these imported bookings differ from what Timetastic ... | Timetastic's figure and the working week disagree. Check the person's working week, or type the hours on the booking |

The export from the quick actions on Employees is stopped the same way.

## When pay follows the roster: four steps

If your organisation is paid from the roster, the page reads "Send this week's hours to your payroll system" and opens with **This week's pay, in four steps**. Each step turns green with a tick when it is done.

1. **Roster week closed.** Says whether the manager has closed the week. If not, it says the manager presses **Close week** on the Roster, with **Open the Roster**. If shifts changed after it closed, it lists them, and the step stays red until the manager closes the week again.
2. **Check each person's hours.** **Go to the list** takes you to the table: one line per person, with their hours and any leave. If a line is wrong, see [Fix a wrong line](#fix-a-wrong-line).
3. **Download the pay file and import it.** Press **Download pay file (CSV)** and import it into your payroll system. Until the roster week is closed, the note says hours may still change. If something stops the file, it says "Not yet:" and why.
4. **Mark the week done once it is imported and paid.** The same [close-off](#close-off-the-pay-week) as below.

There is no certify step for roster pay, and roster-paid weeks are always closed off by hand: the automatic close-off setting is not shown. Below the steps, **Check before you import** holds the other checks.

## Rostered, approved or worked hours

The hours column and the total card are named by where the hours come from:

| Name | Means |
|---|---|
| **Rostered hours** | The roster for this week is not closed, so these may still change. Nothing was clocked |
| **Approved hours** | Rostered hours the manager confirmed by closing the week. The line under them says who closed it and when, for example "Approved hours: rostered hours confirmed when Mary Murphy closed the week on Fri 11 Dec. Not clocked." |
| **Worked hours** | Hours from clock-in and clock-out records |

**Example.** Mary Murphy closes the roster for the week of 7 Dec on Friday. On Monday, payroll opens the page: the column reads **Approved hours**, and Aoife's line shows 39.0. That is what Aoife was rostered for and Mary confirmed, not what a clock measured.

## Fix a wrong line

Each line has **Fix hours** (on a phone, under the name). It opens the Roster for that week with that person picked out, and a **Back to Payroll** bar at the top.

1. The week is closed, so press **Reopen week** and say why, for example "Aoife left at 1pm on Tuesday".
2. Change the shift.
3. Press **Close week**.
4. Press **Back to Payroll**. The line shows the new hours, and step 1 lists who reopened the week and why.

If a shift was changed while the week was closed, step 1 goes red and lists the change. Once the manager closes the week again, step 1 goes green: the change was accepted. It stays listed under the week as a change accepted when the week was closed again.

## Pay corrections

For a day in an earlier week that was already paid wrongly. The correction changes the hours in this week's file. The roster and leave stay as they happened. For a day in this week, use **Fix hours** instead.

1. Under **Pay corrections**, press **Add pay correction**.
2. Choose the person and the **Day that was paid wrongly**.
3. Choose **Paid, but didn't work: take hours off** or **Worked, but not paid: add hours**.
4. Type the hours as they were paid, after breaks, for example 8.25. Then say why.
5. Check the line that shows their hours before and after, and press **Save correction**.
6. If you had already downloaded the pay file, download it again and import the new one.

The person's line shows the correction and the hours in the file. **Withdraw** cancels a correction, and both names and times stay on record. You can't correct the same day twice in the same direction, correct a salaried person, or change anything once the week is marked done. If you already fixed it by hand in your payroll system, don't add it here too.

**Example.** Tom Byrne was paid 8.25 hours for a Friday he didn't work. This week he worked 24.75 hours. You take 8.25 off, so the file has 16.50.

## Help panel on the side

Open **Help** on the Payroll page and the side panel walks you through the week. It reads the page as it is, says which of the four steps you are on, and what to press next. It never works out a figure itself.

| Where you are | The panel says |
|---|---|
| The roster week is not closed | Step 1 of 4: the manager presses **Close week** on the Roster. Wait before you download |
| A shift changed after the week closed | Stays on step 1, says how many changes wait, and explains why step 1 is red |
| Closed, nothing changed since | Step 2 of 4: check each line, press **Fix hours** on a wrong one, then **Download pay file (CSV)** |
| You downloaded the file | Step 4 of 4: import it, then press **Mark done: imported and paid** |
| The week is marked done | All four steps done |

You can also press a question: **Is a line wrong?**, **What do Rostered, Approved and Worked hours mean?**, **Why is Download greyed out?** or **Why is step 1 red?**

**Example.** It is Monday. Mary Murphy closed last week's roster on Friday. You open Payroll and Help: the panel says "Step 2 of 4: Check each person's hours" and "The hours are Approved hours". Aoife's line looks short, so you press **Is a line wrong?**, then **Someone left early or swapped a shift**, and it tells you to press **Fix hours** on her line.

## The week check

When the roster week is closed, a card under the week status says whether the week looks right. Timebreez runs the check itself when the week is closed. It shows nothing while the week is open.

- **All OK, ready to key into the payroll system.** Every line has a payroll ID, leave sits on rota days with its hours recorded, and nobody dropped off the rota.
- **N things to check before keying.** One line per person, with a link to their record and the reason.

It looks for five things:

| Check | Example |
|---|---|
| No payroll ID | Mary Murphy has no Works No., so Collsoft can't match her line |
| Clock and rota disagree | Clocked hours differ from the rota by more than 30 minutes (only where clock records exist) |
| Leave on a day with no shift | Approved annual leave on a Wednesday when she had no shift |
| Leave with no recorded hours | An approved booking whose hours were never worked out |
| Dropped off the rota | An active person with no shifts and no leave this week, who was on the rota in the last 4 weeks |

Fix what needs fixing, then download the file. The check runs again if the week is reopened and closed. The 30 minutes and 4 weeks are your organisation's settings.

## Sunday and unsocial hours

Each person's line shows **Sunday hours** and **Unsocial hours** for the week, and the pay file (CSV) has the same figures. They are for information: no money is added to the hours.

- **Sunday hours** are hours worked on a Sunday.
- **Unsocial hours** come from your country's rules. For Ireland the window is 00:00 to 06:00, counted when someone works at least 3 hours inside it.
- A person with none shows 0.00, not a blank.

**Example.** A cleaner works Saturday 22:00 to Sunday 06:00. The line says Sunday hours 6.00 and Unsocial hours 6.00.

## Is the roster week closed?

The first box on the page says whether the manager has closed the roster for that week:

| Box | Means |
|---|---|
| Green, **Roster week: Closed by Mary Murphy, Fri 11 Dec 15:42** | The roster is final. Go ahead |
| Green, **Closed automatically** | Nobody closed it, so it closed itself at midnight on Monday (only if your admin turned that on) |
| Amber, **Not closed yet** | The manager has not closed it yet. The roster may still change. Wait before you download |
| Amber, **Reopened by ... : reason** | The manager is changing it. Wait until it is closed again |
| Red, **N shift changes made while the week was closed** | Something changed after it closed, for example a leave approval. Each change is listed with who, when, the person and the day. The hours below already include it. Ask the manager to check them and press **Close week** again; then it goes green |

Every earlier reopen is listed under a closed week too, with its reason. See [Close the week]({{ site.baseurl }}/docs/app/roster/#close-the-week).

## How to use it

1. Pick the pay period with the arrows.
2. Check the roster week is **Closed** (the first box).
3. Work down the **Before you export** box: read the amber draft line at its foot and clear any red box.
4. Check the **Payroll Table** line by line: rostered, approved or worked hours (see [above](#rostered-approved-or-worked-hours)), actual hours and leave. Tick **Approved** for each person once their line is right.
5. Resolve anything listed under the **Checks** tab (it used to be called Reconciliation Gate). Its badge reads **All clear**, **N to resolve**, or **Days with no data**.
6. Press **Download draft CSV**.
7. Once the file is imported into your payroll system and staff are paid, press **Mark done: imported and paid**. See [Close off the pay week](#close-off-the-pay-week).

See [Who does what each week]({{ site.baseurl }}/docs/app/weekly-jobs/).

## Close off the pay week

Under the roster week box, **Pay week** says whether payroll for this week is finished:

| Pay week | Means |
|---|---|
| **Open: not yet marked as imported and paid** | Payroll for this week is not done yet |
| **Closed off by Mary Murphy** (with the date) | Someone marked it done |
| **Closed off automatically** | It closed itself, because your admin set automatic close-off |
| **Reopened by ...: reason** | It was closed, then opened again for that reason |

**To close it off:** press **Mark done: imported and paid**. The page says when the file was certified, and by whom. If no certified file was downloaded for the week, it says so: close it off only if payroll was done another way. Add a note if you like, for example "Imported Thu, paid Fri", then press **Yes, it is imported and paid**.

**Changes after close-off.** Nothing is blocked. Any shift or leave change in a closed-off week is listed on that week, with when, who, what and for whom, for example "2 changes since this week was closed off. Pay them as an adjustment, or reopen the week." Closing it off again clears the list. Just above the Pay week box, a red box lists any other closed-off week that has changed since, with a link to open it.

**To reopen:** press **Reopen**, say why, and press **Reopen** again. The reason is kept.

**Automatic close-off.** At the bottom of the box, set **Close an exported week this many days after it ends** (1 to 60, empty for off) and the time zone (Europe/Dublin unless you change it), then press **Save**. Only a week whose file was certified closes itself, and never one a person has closed or reopened.

Only admins can close off, reopen or change the automatic setting.

## Works No. check before you download

Above the figures, an amber box lists:

- people with hours in this period and **no Works No.** Collsoft won't import their hours. Each name opens their record so you can add it;
- any **Works No. on more than one person**, with both names. Collsoft would put one person's hours on the other;
- other active people with no Works No. who have no hours this period.

It does not stop the download, but fix it before you send the file. See [Works No.]({{ site.baseurl }}/docs/app/employees/#works-no).

## Surname and First name

The pay file has the full name in **Name**, and also **Surname** and **First name** in two columns of their own, at the end of the file.

A name with two parts, such as Mary Murphy, is split for you. A longer name, such as Anna Lee Walsh, is never guessed. An amber box above the figures asks **Which part is the surname?** and lists each person. Tap the right one, for example **Walsh** or **Lee Walsh**. It is remembered for every later pay file.

- Until you choose, Surname and First name are blank for that person. Their full name is still in the file, and the download still works.
- To change a choice, open **Surnames already chosen** and tap a different one. It shows who chose it and when.
- If someone's full name changes on Employees and no longer ends with the chosen surname, the page asks again.
- If only one name is on record, add the surname to **Full Name** on [Employees]({{ site.baseurl }}/docs/app/employees/).

## What is in the CSV

- The first two columns are **Works No.** (the person's payroll ID) and **Name**. These are the two fields Collsoft needs to match each person.
- Then the hours, rate, gross pay, period dates and leave totals, in the same order as before. Gross pay is blank unless you chose to include it.
- Then **pay_type** and **pay_frequency** from the person's pay record on [Employees]({{ site.baseurl }}/docs/app/employees/) (blank if none), **bank_holiday_hours** and **unpaid_break_hours** (blank when no rule puts any in the file). Then **salaried_hours**, filled only for salaried staff. Hours worked already have the unpaid break taken off.
- Then the five sick pay columns, filled only when you have set [Sick pay]({{ site.baseurl }}/docs/app/settings/#sick-pay): **sick_statutory_hours** (map this to Collsoft's SSP tab), **sick_company_hours**, **sick_unpaid_hours**, **sick_pending_hours**, and **sick_pay_note** with one note per sick day, for example "Mon 23 Nov: statutory day 5 of 5; Tue 24 Nov: unpaid: statutory days used up". An unpaid sick day is counted in unpaid_leave_hours, whatever the leave type's own paid setting says. The page lists the same notes under **Sick days this period**.
- Then one **"&lt;leave type&gt; hours"** column for each leave type on your [Leave Types]({{ site.baseurl }}/docs/app/leave-types/) list (archived types left out), in that list's order. For example **Annual Leave hours** and **Sick Leave hours**. If someone has leave of a type that is not on the list, its column is added after those, so no hours are dropped.
- The last two columns are **Surname** and **First name**. See [Surname and First name](#surname-and-first-name).
- In Collsoft's import wizard, map each column once (for example Annual Leave hours to annual leave). Collsoft only imports the columns you map.
- A name that starts with = + - or @ gets a ' in front, so a spreadsheet shows it as text.

Every download, draft or final, is kept as a record for your organisation: the file and the lines in it. So you can always check later what was in a file you sent to payroll.

## Common questions

**Can I import the CSV into Collsoft?**
The file is laid out for Collsoft's wage data import wizard, but while the period is a draft it is for checking, not for paying anyone. See [What is in the CSV](#what-is-in-the-csv).

**Why is there a column for a leave type nobody took this period?**
The file always has one column for every leave type you use, so the layout is the same every week and Collsoft's column mapping keeps working.

**Why does it say "Not measured"?**
Pay follows the roster, so nothing was measured by a clock.
