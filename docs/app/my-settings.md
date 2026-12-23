---
layout: default
title: My Settings and Telegram
parent: Page by page
nav_order: 9
permalink: /docs/app/my-settings/
---

# My Settings and Telegram

**Who uses it:** everyone. In the menu: **My Settings**.

My Settings has three tabs: **Notifications**, **Calendar** and **Messaging**. **Messaging** lists the messaging apps your organisation uses (an admin chooses them in [Settings, Messaging]({{ site.baseurl }}/docs/app/settings/#messaging)). On **Notifications**, the column for Telegram is called **Messaging app**.

## Link Telegram

Once Telegram is linked you get leave approvals and updates there, and you can request time off without opening Timebreez.

1. Open **My Settings**, tab **Notifications**, and press **Connect Telegram**. In the [staff app]({{ site.baseurl }}/docs/app/staff-app/#settings), it is first on the **Settings** tab.
2. Your personal link is ready. Press **Open Telegram**. If your browser asks to open the Telegram app, say yes.
3. Press the **Start** button at the bottom of the chat. On the Telegram web page it says **Start Bot**. Pressing Start sends your personal code, so the bot knows it is you. Typing the word "start" does not work.
4. The bot replies **"You're linked"**. You can close the page. The card now shows **Connected**.

**Browser says "invalid response" or "not secure"?** Your network is blocking the Telegram web link. Nothing is wrong with your link: use one of the two ways below.

**No Start button, or Telegram didn't open?** Press **Open straight in the Telegram app**, or press **Copy** and send the copied message to the bot. It does the same as pressing Start. If the link has expired, press **Get a new link** and start again.

To unlink, press **Disconnect**, or send `/stop` to the bot.

## What you can send the bot

Message the bot directly, not in a group. Type **/** in the chat to see the list of commands, so you don't have to remember them.

| Send | What happens |
|---|---|
| `/shifts` | Your shifts and leave for the next 7 days, one line a day, with the room. `/shifts next week`, `/shifts fri` or `/shifts 1-5 dec` work too. **Earlier** and **Next 7 days** move along a week |
| `/off` | Asks which day, with **Today**, **Tomorrow** and **Another day…** buttons, then which leave type. If yours isn't shown, press **See more types** when that button is there |
| `/off today sick`, `/off fri am`, `/off 1-3 dec annual` | Type the day in plain words, and the leave type if you like. `am` or `pm` asks for a morning or afternoon. Dates like `2026-12-01` or `1/12/2026` work too |
| `/off thu 2 hours`, `/off today 90 mins unpaid` | Part of one day, in hours. See [Booking part of a day in hours](#booking-part-of-a-day-in-hours) |
| `/sick` | Off sick today, one tap to confirm. `/sick tomorrow` or `/sick am` work too |
| `/bal` | Your balances. Shown in hours if your allowance is in hours, otherwise in days |
| `/status` | Your requests and whether they are waiting for a decision, approved, declined or cancelled. A declined request shows the reason |
| `/cancel` | Lists leave you can cancel: upcoming leave first, then past requests nobody has decided yet. Pick one, then **Yes, cancel it** (or **Yes, withdraw it** for a past request) or **Keep it**. The bot says how much went back and what you now have left. See [Cancelling leave on Telegram](#cancelling-leave-on-telegram) |
| `/carry` | Your unused days, the carry-over limit and any request. `/carry 2` asks to carry 2, `/carry withdraw` takes back a waiting request. [Carry-over]({{ site.baseurl }}/docs/app/carry-over/) |
| `/whosout` | Managers only: who is off today. `/whosout week` shows the next 7 days |
| `/demo` | A practice run before you use the bot for real, with **My shifts**, **Time off**, **Off sick** and **My balance** buttons. Every screen is the real one, but nothing reaches your manager, the rota or payroll. Each reply starts with "DEMO, nothing is booked." After a practice booking, **Skip ahead: your manager approves** shows the approval message. Works before you link Telegram (with made-up data). To type in the demo, put `/demo` first, for example `/demo off fri`. `/practice` and `/tour` do the same |
| `/support` | Something wrong? Tell support: type it, or send a voice note, screenshot or file, then press **Send**. It becomes a ticket for your workplace, and your workplace's support agent answers you here. If someone needs to come over and help, the agent says so. Your admins can read the tickets in [Settings, Support tickets]({{ site.baseurl }}/docs/app/settings/#support-tickets). If support isn't switched on for your workplace, the bot gives you the email address instead |
| `/tickets` | Your support tickets and where they are |
| `/help` | Lists what you can send |
| `/stop` | Unlinks Telegram |

Before anything is booked, the bot shows a card: the leave type and day, what it uses in words (for example "Uses: 2 days (16h)", "doesn't come off your allowance", or "days to be confirmed by your manager" when it can't be worked out yet, never 0), and your balance now and after. Both balance figures come from Timebreez itself, the same as the app. If the request would take more than you have, or the leave year isn't open yet, the card says so with a ⚠️ line and what to do. Press **Confirm** to send it to your manager. For a single day you can switch between **Full day**, **Morning only** and **Afternoon only**. **Different type** and **Cancel** are there too. If the dates are locked for that leave type, the card says so and has no Confirm.

If the dates clash with leave you already asked for or have, the bot names that request and offers **Cancel that leave** or **Keep it**. If you can't cancel that leave yourself, the bot says why and who to ask instead, with no button. Nothing new is booked either way: once the other leave is cancelled, send `/off` again. **Public Holiday** is not offered as a leave type: public holidays come from your organisation's holiday calendar.

A leave type that needs no approval, such as Sick Leave in most organisations, is booked as soon as you press **Confirm**. The bot replies **Booked** instead of **Requested**, and says your manager has been told and it is on the rota.

### Booking part of a day in hours

For an appointment or a late start you can ask for hours, not a whole or half day. Telegram only for now: the app and the staff app book whole and half days.

1. Send `/off`, the day and the hours, for example `/off thu 2 hours`. `1.5h`, `90 mins`, `1h30`, `an hour` and `half an hour` all work.
2. If you didn't name a leave type, the bot asks "Which type of leave for 2 hours on Thu 17 Dec?". Pick one.
3. Check the card: the type, the day, the hours, and what it uses. A type that doesn't touch your allowance says **Doesn't come off your allowance**. Otherwise you see "Uses:" and your balance now and after.
4. Press **Confirm**. The bot replies **Requested** and your manager decides, the same as any leave. **Full day instead**, **Different type** and **Cancel** are there too.

**Example.** Mary Murphy has a dentist appointment on Thursday afternoon. She sends `/off thu 2 hours unpaid`, sees "Unpaid Leave, Thu 17 Dec, 2 hours. Doesn't come off your allowance." and presses **Confirm**.

What the bot may say instead:

| Message | Why |
|---|---|
| "Hours are booked one day at a time. Which day is the 2 hours on?" | You gave a range of dates. Send one day |
| A ⚠️ line and no Confirm button | Timebreez refused the hours: more than you work that day, or not one of your working days. The line says which |
| "Booking hours isn't switched on yet. Book a full or half day, or ask your manager." | Hours booking has not reached your organisation yet |
| "Hours must be more than 0 and at most 24." | The number wasn't a usable amount |

Whether hours come off your allowance, and whether they are paid, depends on the leave type your admin set up. See [Unpaid leave and leave by the hour]({{ site.baseurl }}/docs/app/leave-types/#unpaid-leave-and-leave-by-the-hour).

### Cancelling leave on Telegram

The bot only offers a cancel that Timebreez will accept. When it can't, it says why and who to ask.

| Your leave | What you can do |
|---|---|
| Not decided yet, dates still to come | Cancel it |
| Not decided yet, dates already passed | Withdraw it. The bot says "Nothing has come off your allowance for it, so you can withdraw it." |
| Approved, ends after today | Cancel it |
| Approved, ends today or already ended | Only a manager can change it. The bot says, for example, "Ask Mary Murphy to cancel it in Timebreez." |
| A type set to **Only a manager can cancel**, such as a closure day | Only a manager can cancel it. The bot names who to ask. |
| Already cancelled, or declined | Nothing to cancel |

"Today" is your organisation's own day, not the server's.

**Example.** Mary Murphy asked for Annual Leave on 26 November and nobody decided it. On 4 December she sends `/cancel`. The request is listed after her upcoming leave. She presses it, the bot asks "Withdraw Annual Leave …?", and she presses **Yes, withdraw it**.

You can also just write, for example "sick today", "off tomorrow", "how many days have I got" or "am I working fri", and the bot treats it like the command.

If the bot says "Link your Telegram first", do the steps above again.

### Asking the bot about the business

Timebreez can let admins ask the bot about the business in a private chat, for example "are the rooms right?", "who isn't in?", "certs expiring?" or "staff cost this week". Answers are totals only, never a child's name, and end with the time they were read, for example "Timebreez · 09:12". It can offer to move someone between rooms, with **Go** or **No thanks**.

Staff can still only ask about themselves: their shifts, balance and requests, or "running 10 mins late". If a staff member asks a business question, the bot says "That's one for" and names your admins, and reads nothing. It only works in a private chat with the bot, never in a group.

This is **off** for every organisation until Timebreez support turns it on for you. While it is off, the bot answers exactly as above.

## Alerts for admins

If you are an admin with Telegram linked, the bot tells you when:

- someone asks for leave: who, which type, the dates, what it costs, and their balance now and after. If it is more than they have left, it says it needs your decision. **Review requests** opens Leave Requests;
- someone withdraws a request or cancels approved leave: how much went back to them. For approved leave it also says any shifts cancelled for it are back on the roster.

The new-request alert also says, for each day the person is rostered, how their room is left: for example "Mon 7 Dec, Toddlers: 2 left, 3 needed (15 children enrolled, 1:5). Short 1. Free floater: Mary Murphy." If a room has no child numbers or ratio set, it says it can't check. If the person isn't rostered on those dates, it says no room is affected.

### Approve or decline in Telegram

Admins and managers get **Approve** and **Decline** buttons on the new-request alert.

- **Approve** shows what will come off the balance, for example "Comes off: 2 days". Press **Yes, approve** to confirm you've checked that figure. If the figure changed since the alert, the bot shows the new one and asks again. If it can't work out the figure yet, it asks you to decide in Timebreez.
- **Decline** asks "Decline ...?". Press **Yes, decline**.
- **Back** changes nothing.

The same rules apply as in the app: you can't decide your own request, and only a request still waiting can be decided. When it's done the bot says "Approved" or "Declined" and the person is told.

### Morning message: who's off today

Each morning every admin and manager gets one message by email, and on Telegram if linked: who is off today, each room's adults against its ratio, who could cover (floaters first, then a room with an adult to spare), and the requests waiting, with Approve and Decline buttons on Telegram. An admin sets the time, the time zone, **Weekdays only**, and whether to send it at all, on the **Leave check** page.

Admins and managers also get an email for each new request, unless they switched that email off. Bookings brought in by the Timetastic import do not send alerts.

## Calendar

The **Calendar** tab gives you a feed address. Add it to Google Calendar, Outlook or Apple Calendar and your shifts and approved leave appear there automatically.

## Sign-in

Shown when you sign in with your own login. Turn on two-step sign-in here: a code from an authenticator app on your phone, asked for each time you sign in. See [Two-step sign-in]({{ site.baseurl }}/docs/app/signing-in/#two-step-sign-in).

## Room tablet PIN

This tab shows only when your organisation has the childcare module on (see [Settings, Childcare]({{ site.baseurl }}/docs/app/settings/#childcare)).

Set a 6-digit PIN and press **Save PIN**. It can't be 111111 or 123456. It only confirms what you do on a shared room tablet, such as a check-in. It is not your login. If a manager reset your PIN, the tab says so and why, and you set a new one here.
