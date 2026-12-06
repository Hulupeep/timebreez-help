---
layout: default
title: Import Staff (CSV)
parent: Page by page
nav_order: 43
permalink: /docs/app/import-staff/
---

# Import Staff (CSV)

**Who uses it:** admins. There is no menu item for it yet: go to `/admin/import-staff` in the app's address bar.

## What it does

It adds many staff at once from a CSV file, instead of one at a time on [Employees]({{ site.baseurl }}/docs/app/employees/). It checks the whole file first and shows you every row before anything is saved.

If you're moving from Timetastic, use the [Timetastic Import]({{ site.baseurl }}/docs/app/timetastic-import/) instead. It brings people and their leave together.

## Before you start

Leave has to be set up first. Until it is, the page shows **Set up leave before adding your team** and the import button stays off. New people need a starting leave balance, so this stops anyone landing on zero.

## The file

Press **Template** to download an example. The columns are:

| Column | Needed? | Notes |
|---|---|---|
| `full_name` | Yes | |
| `email` | Yes | Must be a real email shape, and only once in the file. |
| `role` | No | `admin`, `manager` or `employee`. |
| `payroll_id` | No | |
| `phone` | No | Best as +353… |
| `default_room` | No | The room's name, spelled as in Timebreez. |

## Step by step

1. Drag the file onto the page, or press **Browse Files**.
2. Timebreez checks it and shows each row with its status and any issues, plus counts of valid rows and errors.
3. If any row has an error, the import button stays off. Fix the file and drop it in again. When every row is valid, press **Import 12 Employees**, or **Cancel**.
4. The result shows how many were **Created**, **Updated** and in **Errors**.

## What the checks mean

| Message | What happens |
|---|---|
| Full name is required / Email is required / Invalid email format | That row is an error, and nothing can be imported until it's fixed. |
| Duplicate email in CSV | The same email is in the file twice. That row is an error. |
| Invalid role. Must be admin, manager, or employee | That row is an error. |
| Employee exists - will be updated | Someone with that email is already in Timebreez. Their details are updated, not duplicated. The row is shaded amber. |
| Phone should be E.164 format (+353...) | A warning only. The row still imports. |
| Room not found: Baby Room | A warning only. The person imports without a room. Capitals don't matter. |

## If it's refused

"This file has already been imported" means the exact same file was imported before. Nothing was imported this time. If the import fails for another reason, the page says "Nothing was imported" and why.

**History** lists earlier imports with their date, status and counts.
