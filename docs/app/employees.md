---
layout: default
title: Employees
parent: Page by page
nav_order: 4
permalink: /docs/app/employees/
---

# Employees

**Who uses it:** admins and managers. In the menu: **Employees**.

## The list

Filter by **Active**, **Inactive**, **Historical imports** or **All**. Historical imports are people brought across from Timetastic who have already left: they are kept so past leave adds up, and they never get a login. Use **Invite Employee** or **+ Add Employee** to add someone.

**Someone leaves.** Press **Make inactive** on their card and confirm. Their leave and pay history is kept, they move to the **Inactive** list, and their Telegram link is removed. Nothing is deleted. To bring them back, open the **Inactive** list and press **Make active again**. You can also change it in **Edit Employee**, under **Status**: **Active: works here now** or **Inactive: left, or not working here now**. Managers can do this as well as admins. Historical imports have no button: they stay as they are.

Your own card has no **Make inactive**: nobody can make their own record inactive. An organisation must also keep at least one active admin who can sign in, so a change that would leave it with none is refused with **An organisation must keep at least one active admin**. Make someone else an admin first.

To find someone, type their name or email in **Find a person** at the top. Press a name to open their record.

Open a person's card to see their **Employment Terms**: status, hours per week, and their working pattern. Choose the **Allowance unit** (days, hours or minutes), enter the scheduled minutes for each weekday, and press **Confirm working pattern**. Leave costs are worked out from this pattern, so confirm it before approving their leave.

**If their working day changes length.** For someone whose allowance is in days, the days they have left stay the same. Timebreez posts an adjustment for this year's leave, which you can see in **Balance history & adjustments**. For example, Mary Murphy has 3 days left and her day goes from 8 hours to 6. She still has 3 days. This happens when you change her current terms. If you use **Add New Term** instead, check her balance yourself.

### Fixing a wrong employment status

If the status on someone's current terms is wrong (for example a part-time person shows as Full-Time), an admin presses **Change** beside **Status**. Pick the right **Employment status**, say **Why was it wrong?** (for example "Contracted 25 hours a week"), and press **Save status**. The card then shows who corrected it, when, and why. The working week and allowance stay as they are.

This is for a mistake. If the contract really changed from a date, use **Add New Term** instead. Past terms can't be changed.

A Timetastic import now marks someone Full-Time only when their working week is at least five of your organisation's full-time days. Anyone with fewer is Part-Time.

The card's balance says which leave year it is for, for example "in 2026". Once next leave year is open, a second line shows it on its own, for example "Annual Leave 2027: 20 days left". Leave booked in next year comes off next year's allowance, never this year's. Carry-over is added at year end.

### Works No.

The **Works No.** is the person's employee number in your payroll system, for example **EMPID0000028** in Collsoft. The field is named after the payroll system chosen in [Settings]({{ site.baseurl }}/docs/app/settings/#payroll-system): **Works No.** for Collsoft, **Works number** for BrightPay, **Payroll ID** otherwise. Enter it with **Edit** on the person's card, in the **Works No.** field (older screens called it **Payroll ID**).

**Why it matters:** Collsoft matches each line of the [payroll file]({{ site.baseurl }}/docs/app/payroll/) to a person by Works No. If it is blank, that person's hours are not imported. If two people have the same one, one person's hours land on the other.

- An active person without one shows an amber **No Works No.** badge on their card. The **No Works No. (5)** button above the list shows only them; the number is how many there are.
- Saving a Works No. that another active person already has is refused, naming them, for example "EMPID0000028 is already Mary Murphy's Works No.". Capitals and spaces do not make it different. A leaver's old number can be reused.
- Clearing the field leaves the person with no Works No.
- The [Payroll]({{ site.baseurl }}/docs/app/payroll/) page lists anyone missing one before you download the file.

### AI Agents

An admin can tick **AI Agent (robot or test login)** on a person's record. They use the app at their access level, but are never counted, put on the rota, paid, shown on the leave wall or sent notifications. The list shows them with a badge and a line such as **+ 2 AI Agents (not counted)**. They do not count towards your plan's seats.

### Room leaders who don't approve leave

A room leader (EYL) is set up as a **Manager**, with **Can approve leave** unticked. Only an admin sees this box, in **Edit Employee**, and only when the role is Manager. It is ticked for every manager unless you untick it.

With it unticked, the person keeps everything else a manager has: they run the rota, close the week and see who is off. They don't get "new leave request" alerts, and leave cards show them "You don't approve leave. An admin can change this on your Employees record." instead of **Approve** and **Deny**. That holds everywhere: the app, the staff app and Telegram.

**Example.** Mary Murphy leads the Toddlers room. You make her a Manager and untick **Can approve leave**. She builds the Toddlers rota and closes the week on Friday. When Aoife asks for Friday off, the request goes to the admins, not to Mary.

### Room leaders who don't see pay

A manager can also have **Can see pay and payroll** unticked. Only an admin sees this box, in **Edit Employee**, and only when the role is Manager. It is ticked unless you untick it. Admins always see pay.

With it unticked, the person doesn't see Payroll, pay records or anyone's pay rate. The **Payroll** tab is gone from people's pages and the rate is hidden on employment terms. If they try to open pay anyway, they see "You are not set up to see pay. An admin can change this on your Employees record." They still see their own pay.

**Example.** Mary Murphy leads the Toddlers room. You untick **Can see pay and payroll**. She still builds the Toddlers rota, but opening Aoife's page shows no Payroll tab and no hourly rate.

### Notes

Admins see a **Notes (admins only)** box on Create and Edit Employee. Notes are never shown to the person or to colleagues.

### Other fields

- **Start Date** reads back in words under the box, for example "Reads as Tuesday 1 December 2026", so 01/12 can't be misread.
- **Mobile phone** (it used to say WhatsApp Phone) is in international format, for example +353851234567. It is used for WhatsApp only if your organisation turns WhatsApp on in [Settings, Messaging]({{ site.baseurl }}/docs/app/settings/#messaging).

## Inviting someone

### Staff imported from Timetastic

The amber **Timetastic imported staff** box says how many imported people still need an invite. It starts folded.

- **Create invites for everyone (N)...** lists every name and email first. Press **Create N invite links** to make them all. Nothing is emailed: each link appears under **Pending Invitations** for you to copy and send, and can be revoked there.
- **Show list** opens the people one by one. Press a name to open their record, or **Create invite** for just that person.


Timebreez does not email invites yet. You send the link yourself.

1. Press **Invite Employee**, enter their email address and role, and create the invite.
2. A link appears with **Copy link**. Copy it and send it to them, for example by text or WhatsApp.
3. You can copy the link again later from **Pending Invitations**, next to their invite.

If the email already has a pending invite, you are told to copy its link from Pending Invitations instead.

### Someone you added by hand

You added Mary with **+ Add Employee** and she has no login yet. Invite her the same way: press **Invite Employee** and enter the email on her record. Timebreez makes the invite for her existing record, so no second Mary appears. When she opens the link and joins, her login is connected to that record, with its leave and history.

- The invite carries the role on her record (employee, manager or admin), not the role you pick in the pop-up.
- Only an admin can invite someone whose record is an admin.
- Managers and admins added by hand must join through an invite. Signing in with Google and pressing **Join** works for employees only, so nobody gets manager power just because their email matches.
- You changed someone's email on their record? That does not give them a login. Send an invite to the new address.

If the pop-up says the person **is already on your staff list and already has a Timebreez sign-in**, there is nothing to send. They sign in with that email. If the wrong account is on the record, see [The login on a record](#the-login-on-a-record).

### What the person sees

The link opens **Join your team on Timebreez**.

- They enter the email address you invited and press **Send me a sign-in link**. They open that email and it brings them back to finish joining.
- If the email does not arrive, they can press **Send the link again** (only the newest email works), **Use a different email**, or **Continue with Google** if that address is a Google account.
- The page says who the invite is for, for example "This invite is for Mary Murphy", with the email partly hidden.
- If they are already signed in with the invited email, it asks "Join with this account?" with **Join** or **Use a different account**.
- If they are signed in with a different account, there is no **Join**. The page says the invite is for someone else and to press **Use a different account** and sign in with the email the invite was sent to.
- If the invite has expired, been used or been revoked, the page says so straight away.

| Message they may see | What to do |
|---|---|
| This invite link does not work any more | It expired, was used or was revoked. Send a new invite |
| That is not the email address this invite was sent to | They enter the address you invited. If the invite has the wrong address, fix it as below |
| ... is already a member of this organisation | They are signed in with an account that is already in. **Open your dashboard**, or **Use a different account** and sign in with the invited email |
| ... is already joined to this organisation as Mary Murphy, not as the person this invite is for | That login is on another person's staff record. The invite stays pending until the invited person joins with their own account. **Join** is hidden, because it would fail the same way |
| This invite was sent to ..., but that login is already attached to ...'s staff record | One login can only be on one staff record, so a new invite gives the same message. An admin disconnects the login from the wrong record (see [The login on a record](#the-login-on-a-record)), then the person opens the link again |
| ... has not been confirmed yet | They press **Use a different account**, sign in with the emailed sign-in link, then open the invite again |
| The person this invite is for has already joined Timebreez with a different account | They sign in with that account, or you check the staff list |

### The invite has the wrong email address

The page tells the person to ask you to correct the email on their staff record and send a fresh invite. Do it in the workplace that sent the invite, because someone can have a record in more than one workplace.

1. Ask them which inbox they use.
2. In **Pending Invitations**, revoke any active invite for them.
3. Find their existing record, press **Edit**, correct **Email**, and press **Update Employee**. Using the existing record keeps their roster and leave history together.
4. Press **Invite Employee**, enter the corrected address and their name, and create the invite. If that address is already used by someone else in your workplace, check with your admin first.
5. Press **Copy link** and send it privately to that inbox. They open it and sign in with the same address.

Once they join, Timebreez opens your workplace for them as staff. It no longer sets up an empty workplace of their own on the way.

## A person's page

Click a name to open their page. Tabs: **Schedule**, **Leave**, **Compliance**, for admins and managers **Payroll** and **History**, and for admins only **Swipes**. A manager with **Can see pay and payroll** unticked gets no **Payroll** tab.

### The login on a record

Admins see a **Login** box on each person's page:

- "Signed in as ..." names the login that opens this record.
- "No login is connected" means nobody has joined as this person yet. Send an invite.

If the wrong account joined as this person, press **Disconnect account**, add a reason if you like (it is kept in the audit trail), and confirm. The person's record, leave and history stay. That login no longer opens the record. Send the person a new invite to connect the right account. You cannot disconnect your own login.

### Swipes tab: ins, outs, gaps and lates

**Who can see it:** admins only. Managers, room leaders and payroll logins don't have the tab. Each person sees their own ins and outs on [My swipes]({{ site.baseurl }}/docs/app/staff-app/#my-swipes).

**Front door and check-in are two different things.** The front door shows someone is in the building. The check-in reader shows they have started. Late is measured only from the check-in.

**Example.** Mary is rostered at 08:00. She comes through the front door at 07:58 and checks in upstairs at 08:06. She is 6 minutes late. If she never touches the check-in reader, the day says **No check-in**. That is a missing swipe, not a late.

Each day shows the rostered hours, **Front door**, **Check-in**, **Check-out**, and what happened:

| Label | Means |
|---|---|
| **On time** | Checked in within the minutes your rule lets go |
| **Late 9 min** | Checked in 9 minutes after the start |
| **No check-in**, **No check-out** | That swipe is missing. No time is guessed. |
| **25 min over the break** | Out for longer than the planned break |
| **Out 30 min** | Out during the shift, with no break planned or set |

Press a day to see every swipe and how each figure was worked out. **Period** changes how far back it goes. The buttons above the list show only the lates, or only the gaps and missing swipes.

- **No swipes on file** means there is no record. It doesn't mean the person was absent or late.
- If the tab says the card isn't matched, or no reader is set as the check-in, use the button beside it. Both are on [Paxton Setup]({{ site.baseurl }}/docs/app/paxton-discovery/).
- If lunch shows as a gap, press **Set the break rule**. That rule also counts in pay, so check it first.

#### Someone who doesn't have to swipe

Owners and office managers often don't swipe. At the bottom of the tab, press **Stop requiring swipes**, choose whether it covers past days too, add a reason if you like, and save. Nothing is then marked missing, late or a gap for them. Any swipes they do make still show. The tab says who set it and when. **Require swipes** puts it back.

Nothing on this tab changes pay or sends a message.

### Payroll tab

**How they are paid** shows the pay in force today: **Hourly** or **Salaried**, the hourly rate, and how often they are paid (weekly, fortnightly, every four weeks or monthly), with the date it applies from, who recorded it and why.

To change it, an admin presses **Change from a date** (or **Record pay** if there is none), fills in the type, rate, how often, **Applies from** and **Why**, and saves. An hourly person needs a rate; for a salaried person it is optional. The earlier record is kept. The payroll file uses whichever record applies on the last day of the pay period. A change with a future date shows underneath as "From ...".

With no pay record yet, the payroll file uses the older rate on the staff profile, if there is one.

**History (n)** lists every pay record, newest first, with who recorded it, when and why. The one in force today is marked **In force today**. A record that has not started yet can be taken back with **Withdraw (not started yet)** and a reason, for example "entered with the wrong date". A withdrawn record is crossed out, never deleted, and payroll ignores it. A record that has already started cannot be withdrawn: record a new one from a date instead.

**Why pay is recorded from a date:** a past payroll must come out the same every time you look at it. A pay rise is a new record from the date it starts, never an edit of the old one, so October's figures still use October's rate after the rise. Your payroll system (for example Collsoft) stays the master for rates; this record is so Timebreez's file and its explanations agree with it.

**PPS number** (or **Tax number** outside Ireland) is optional: payroll matches people by Works No. Only admins can see it. It shows masked. To see the full number, write why you need it and press **Show full number**; every full view is logged. Press **Record** or **Change** to enter it, with a reason. Press **Remove** and give a reason, for example "entered on the wrong person", to clear it.

Under the number, a line says how often it was viewed in full, for example "Viewed in full once. Last: ...", with who and why. **Show log** lists every time it was recorded, viewed in full or removed, by whom and why.

**Why PPS is kept, and why it is optional:** it gives the payroll person one place to find it. The payroll file never needs it, because the Works No. does the matching. It is a sensitive personal number, so managers cannot see it, it is masked even for admins, and each full view is logged with who looked and why.

**Example.** Mary Murphy moves from €14.00 to €14.80 an hour from 1 January. You press **Change from a date**, enter 14.80, applies from 1 January, why "new rate per the payroll register". Her December payroll still uses €14.00; January's uses €14.80.

### Leave tab

Shows their Annual Leave and Sick Leave balances, their requests (pending ones are marked "Pending approval"), and **Balance history & adjustments**: every change to the balance, with the reason.

### Correcting a balance

1. In **Balance history & adjustments**, press **Adjust** next to the balance.
2. Enter the amount in **Days** or **Hours**. Days are only offered when the person has a confirmed day length; otherwise you see "This person has no confirmed day length, so enter the adjustment in hours".
3. Write the **Reason (required)** and the **Effective date**.
4. Press **Post adjustment**.

An adjustment can take a balance below zero. You are warned first. Nothing is overwritten: the adjustment is added to the history with your reason.

**Example.** Mary Murphy was owed one day from last year that Timetastic did not carry over. Her day is 495 minutes. You adjust +1 day, reason "carry-over agreed for 2025", effective 1 January. Her history shows +495 minutes with that reason.

Managers, HR and admins can adjust. Staff cannot.
