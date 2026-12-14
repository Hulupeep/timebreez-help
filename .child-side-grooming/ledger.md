# Child-side grooming ledger

Read first each night. Body of truth for specs is GitHub; this file tracks grooming state and artifacts.

## Standing rules for the nightly run (read before writing anything)
- **PLAIN WORDS (Colm, 27 Nov 2026):** every question, decision or blocker put to Colm (summary, open questions in issues, this ledger) is explained in plain words with 1-3 short scenarios: an invented staff member or child, a time, a room, what happens if he says yes, what happens if he says no. Then the recommendation. Ids go after the explanation, in brackets, never instead of it.
- **Living docs are split** (65k body limit); later parts win: CHILD-REG #1496, #1497, **#1601**, **#1668**; CHILD-REG part 5 **#1761**; CHILD-ARCH #1498, #1499, **#1602**, **#1669**, **#1762** (#1762 FULL; part 6 = CHILD-ARCH #1794 (D-123..D-130, SEC-12..28) and CHILD-REG #1797; next free: D-131, SEC-29, IE-FUND-084, IE-MED-029, IE-CARE-017, ADR-031). Start a new part when a body nears 60k.
- **Existing ADRs come first (27 Nov 2026):** before writing any D-row, the architect reads every docs/architecture/**/ADR-*.md on main (leave ADR-001..015, platform ADR-016..020: org isolation, thin channels, rule packs not code, migration numbers, closed periods). Each D-row names the ADR it applies or extends; a D-row that conflicts with an ADR is flagged, never silently decided. Nights 1-2 cited only ADR-003; night 3 began citing ADR-006..020. Back-check D-01..D-39 vs ADR-016..020 DONE night 4 (#1762 §Z, BC-01..BC-17). ADR-021..026 (PR #1745) and ADR-027..030 (PR #1795) MERGED to main by 4 Dec 2026. TODO next night: small docs PR folding security amendments SEC-12..17 (#1794) into ADR-027..030 text (merged without them).
- **D-09 confirmed by Colm, 27 Nov 2026:** staff room taps, step-outs and breaks are their own workforce record, separate from Paxton clock-ins.

## Artifacts
- Pitch deck (Slides, private until Colm shares): https://claude.ai/artifact/VxYydcbQJaxs4hoBt6PPGD (CURRENT rev 15, 13 Dec 2026, 16 slides: 'what's proven today' 53/66 on staging, rollout = off TeachKloud before 1 Jan; second-crèche slide removed. Older note: rev 10, 4 Dec 2026, 14 slides; rev 10 changed how-it-works row 4 to the allergy briefing that follows whoever is responsible now, #1925, plus notes)
- Mockup: Toddlers check-in tablet (#1455, #1461): https://claude.ai/artifact/Gf2ekv1LwxHTpc216WPj19
- Mockup: Ratio proof report (#1471, #1502): https://claude.ai/artifact/3dWemvAYRM8YDEpwuF7VWB
- Mockup: Pickup collector check (#1457): https://claude.ai/artifact/7wCVAAWt2Sq64y6vwfdmkq
- Mockup: Country rules + Why this number (#1508, #1509, #1511): https://claude.ai/artifact/2Ymu3A6nNVJazgtAmWy4UQ
- Mockup: Child absences, staff + parent (#1458): https://claude.ai/artifact/8yZ2xWu8hzCPwkr1hNTjqq
- Mockup: Emergency roll call + drill record (#1464, #1577): https://claude.ai/artifact/3RFSn75y9a6ZwyzBtd5cs9
- Mockup: Morning room balance (#1469, #1600): https://claude.ai/artifact/383wzXDGzHno5tqLdA8oGr
- Mockup: Room tablet devices + quick PIN (#1504, #1579): https://claude.ai/artifact/2wYQgngUYeSBQ8BFmowo5z
- Mockup: Childcare module + inspector links (#1507, #1582): https://claude.ai/artifact/2czJ3dXgben2nzH8EbnvGD
- Mockup: Allergen badges + kitchen view (#1587, #1588): https://claude.ai/artifact/4XjvvcTGQTgBw3j9YXHDMT
- Mockup: Medication administration record (#1590): https://claude.ai/artifact/D6tvstcbqtSDXzxur2KeR6
- Mockup: Toddlers room tablet, my room now + step-out (#1594, #1595): https://claude.ai/artifact/6twbYHGmAPPAijbv7xuEBm
- Mockup: Monday funder return (#1673): https://claude.ai/artifact/NtnD5Nh5mRAnmgEgLutLKY
- Mockup: Billing preview, netted lines (#1677): https://claude.ai/artifact/GYQccBfVV4eS2K7vBEdxee
- Mockup: Wobblers care log (#1680): https://claude.ai/artifact/XCjP5XC314tKi2CdiLaGfD
- Mockup: Toddlers incident record (#1681, #1682): https://claude.ai/artifact/APSnMwcygu5TSJHJiHxswu
- Mockup: Parent portal (#1686): https://claude.ai/artifact/YTg1yAeTvNG9hoCVqZEjGu
- Mockup: Family messages, read receipts (#1690): https://claude.ai/artifact/5Tia2pq339ut6jknSkPUFp
- Mockup: Extra session request (#1693): https://claude.ai/artifact/Ph2yhZaAQ6NbqVxBvuojGp
- Mockup: Murphy Payer Account (#1770): https://claude.ai/artifact/RiN8pKnzkW6sNMbgWuouL9
- Mockup: Riverside Bank Reconcile (#1773): https://claude.ai/artifact/VsxzTMbEmdk3FEBoWJPcbK
- Mockup: Family Statements (#1774): https://claude.ai/artifact/8fYzqKcNXzwkFqgnu9Pfcf
- Mockup: Aged Debt Reminders (#1775): https://claude.ai/artifact/U8ULDvWsFmhPiiRK3E3NBX
- Mockup: Per-Service Funding (#1776): https://claude.ai/artifact/KyU4vpmDGxBa5nxAkEMizx
- Mockup: November Invoice Run (#1678): https://claude.ai/artifact/U3aGrsZLo6uPWtECE9aesJ
- Mockup: Seán's Day Delivery (#1763): https://claude.ai/artifact/RLRueqreEUvY5haTgw1UqQ
- Mockup: Toddlers Room Photos (#1764): https://claude.ai/artifact/Qth8JXHC1Mi8evriWJcLqw
- Mockup: Kelly Family Billing (#1765): https://claude.ai/artifact/UhfddTNL1d4MzwCCCTBC4t
- Mockup: Rose's Week Sign-off (#1767): https://claude.ai/artifact/8YLciJjZinhANWT98tXN8q
- Mockup: Little Acorns Complaints (#1768): https://claude.ai/artifact/FfUfStHiFKyMHcCFaRBNAP
- Mockup: Complaints Review Q4 (#1769): https://claude.ai/artifact/WA6bE6Q2HbqoBHQqB9yfUm
- Mockup: Hermes Switch-on (#1777): https://claude.ai/artifact/M4WDTsNhBVCYwXjeGRDEkQ
- Mockup: Hermes Morning Brief (#1778): https://claude.ai/artifact/QKxqGPXrt6FCejj1Ecgiez
- Mockup: Hermes Approvals Inbox (#1779): https://claude.ai/artifact/Wf28G4rqAAzaBozkJM3BwG
- Mockup: Riverside Services Settings (#1780): https://claude.ai/artifact/CMSLBA2kdF9RT4fNGNFEEz
- Mockup: Shared Staff Counting (#1781): https://claude.ai/artifact/TzAXmz53JSGyotRkvgykMz
- Mockup: Riverside Child Import (#1472): https://claude.ai/artifact/MNYFRFbDwyJ7zzb7vYEPnK
- Mockup: Riverside Cut-over Day (#1783): https://claude.ai/artifact/B8KHKjLAWDLJAPZiKqakbh
- Mockup: Daily staff roster record (#1503): https://claude.ai/artifact/AaafuMwHS3W3WGUThrzraq
- Mockup: Weekly roll book (#1460): https://claude.ai/artifact/TqePcMf2drctRZiRoBj8kF
- Mockup: Late pickup escalation (#1462): https://claude.ai/artifact/7ffimqG2GWC8UnDjKg3G2T
- Mockup: Visitor log (#1463): https://claude.ai/artifact/DDQ9vfKr28qJmRYBeazYuh
- Mockup: Room headcount checks (#1597): https://claude.ai/artifact/3CT4p2hKst17JLMzibCo1r
- Mockup: Room handover and close (#1596): https://claude.ai/artifact/LeGCwKaDhQSv2nmiDHquLQ
- Mockup: Expected vs received subsidy (#1679): https://claude.ai/artifact/JznBwZD1xwAUmHxKFnqdhP
- Mockup: Enrolments and booking patterns (#1670): https://claude.ai/artifact/XNxe7FeBT6Mh5tSNJKGeqh
- Mockup: Child Health Profile (#1585): https://claude.ai/artifact/KsiHNwq4Ef1ba7Dgb64FnN
- Mockup: Dietary Requirements (#1586): https://claude.ai/artifact/QdXaSSqiLu2h7iTaETGuc5
- Mockup: Allergen Record (#1584): https://claude.ai/artifact/6ZUKiLzkWV4WLcDaZ2mwPA
- Mockup: Medication Consent (#1589): https://claude.ai/artifact/BkpynWVX7XsZcgWWYvTMV9
- Mockup: Record Completeness (#1592): https://claude.ai/artifact/Hc9cSWjh85KJvhde7o8EiB
- Mockup: Room Moves and Outings (#1459): https://claude.ai/artifact/HRiN2oLFE5sNgNUryRedjS
- Mockup: Offline Tablet Sync (#1456): https://claude.ai/artifact/MZk77eNHdYSHKUCNdhULdt
- Mockup: Attendance Review Queue (#1501): https://claude.ai/artifact/1vQh6XTX6CXxkKg3JtJ7zF
- Mockup: Room Tablet Operator (#1598): https://claude.ai/artifact/J56uPL19ApXyL2SDpg1kjL
- Mockup: Room Fob Taps (#1470): https://claude.ai/artifact/TK1opQbAVWTHTRZVhYs6Su
- Mockup: Funding Registrations Mockup (#1671): https://claude.ai/artifact/3HteXEXSr7MQJtxDTyZ5xi
- Mockup: Programme Year Calendar (#1674): https://claude.ai/artifact/HUWheX9FQVcpgpuXu9ET7K
- Mockup: Fee Schedule Caps (#1675): https://claude.ai/artifact/XS7xGh1mp1hyux5TBLj5xR
- Mockup: Who Pays Payers (#1676): https://claude.ai/artifact/N3yWG5P3DHKA8e6iDpkwJQ
- Mockup: Service Closures Record (#1793): https://claude.ai/artifact/9AsqFqoNjAEMDDEjJWJTNY
- Mockup: Room Handover Notes (#1683): https://claude.ai/artifact/Ed4zrJe8Bgy222HPMLjVBa
- Mockup: Daily Summary Review (#1684): https://claude.ai/artifact/M9WpbVtQ8Zi59XhhdmpJvB
- Mockup: Safeguarding Concerns DLP (#1685): https://claude.ai/artifact/HJNdzwR4kPLN4Qoh4f7WEZ
- Mockup: Chat Absence Inbox (#1578): https://claude.ai/artifact/V9DhDYMNBqu3VLa74kuBB7
- Mockup: Parent Message Channels (#1689): https://claude.ai/artifact/EacQSyCHbBHXWjYPpCMffY
- Mockup: Consent Register Mockup (#1505): https://claude.ai/artifact/FyPv7xMamFosrBkDjPg8EU
- Mockup: Retention and Purge Mockup (#1506): https://claude.ai/artifact/5Jq5cQhA7ygTjUPtEWc25s
- Mockup: DPIA Builder Mockup (#1580): https://claude.ai/artifact/WpPvWkosUuo69u863H9hSi
- Mockup: Subject Access Requests Mockup (#1581): https://claude.ai/artifact/DTNvu8K5aHpZvbyJDqxF1k
- Mockup: Rectify, Erase, Restrict Mockup (#1694): https://claude.ai/artifact/7QzZfoZkK2NkmsLBingBAv
- Mockup: Emergency medicines, offline + school-age (#1591): https://claude.ai/artifact/BMbb8KQfw1aPwsVGj1iV9J
- Mockup: Ratio-countable staff facts (#1593): https://claude.ai/artifact/C6fHn6KreMAzVh8mVh2JZM
- Mockup: Pre-enrolment pack (#1687): https://claude.ai/artifact/3rockhrQyDUjArhsMUWTuR
- Mockup: Single-use link + collector code (#1691): https://claude.ai/artifact/FwzPDh2iHcVJSJkQpHmM8q
- Mockup: Chat safeguards (#1692): https://claude.ai/artifact/QL9yZHSWBSct9DJDJnqehy
- Mockup: Group totals across organisations (#1782): https://claude.ai/artifact/JRXuvAT8TEjGSon4ZuEFcM
- Mockup: Parent childcare terms (#1792): https://claude.ai/artifact/Q5dFjhfsz1igd9ahsTqUun
- Living docs: CHILD-REG #1496, CHILD-REG funding #1497, CHILD-REG part 3 #1601, CHILD-ARCH #1498, CHILD-ARCH part 2 #1499, CHILD-ARCH part 3 #1602, CHILD-REG part 4 #1668, CHILD-ARCH part 4 #1669, CHILD-REG part 5 #1761, CHILD-ARCH part 5 #1762, CHILD-ARCH part 6 #1794, CHILD-REG part 6 #1797

## Night log
- 2026-12-08 (night 14, light pass): integrator only (no agents: one finding, small edits). Source re-check found Tusla Regulatory Notice 02/2026 (EYI-RN12.6, Qualifications, in effect 30 Mar 2026) missing from the register: only appropriately qualified adults count for Reg 11 ratios; QQI Final Statement of Results accepted, Provisional not; students on placement and employment-support excluded. New CHILD-REG-IE-STAFF-009 in #1850 section H; #1593 re-groomed (evidence kind, 2 scenarios, 3 testids, still contracted). Walk-through deck N1AcBdo1aHUbfyhwAXNex9 now 46 slides: new 'quals' slide 'Who counts toward the ratio' (Ratios 2 of 8, screenshot of #1593 mockup Why? tab), ratios renumbered x of 8, how slide says 35 moments. Feedback sheet in step. Pitch deck unchanged (rev 11). Next free: IE-WATCH-004, IE-STAFF-010, IE-CARE-017.
- 2026-12-07 (night 13, light pass): 1 researcher agent + integrator. Walk-through deck N1AcBdo1aHUbfyhwAXNex9 now 45 slides: new 'short' slide (six must-ask questions if only 20 minutes, before training at 12:30) and new 'roll-call' slide (Ratios 7 of 7, emergency roll from live presence, #1464/#1577, screenshot of the roll-call mockup with one child unticked; example name Orla shown as Niamh in the screenshot only, mockup itself still says Orla Kelly). Cover/how no longer say 'thirteen moments' (6 processes, 34 moments). Feedback sheet in step (roll-call section, short-route line, six star headings). Source re-check: no value change; #1850 section G; Reg 26 drill duties already in IE-DRILL-001..003/RET-004 (no drill frequency in the regulation; monthly is QRF). Pitch deck unchanged (rev 11). Next free: IE-WATCH-004, IE-CARE-017.
- 2026-12-04 (night 10, light pass): 3 agents (researcher, scenario mapper, designer) + integrator. Source re-check: no rule change; S.I. 418/2026 (in force 31 Aug 2026) puts NCS income thresholds EUR 34,000/68,000 in law, min rate stays EUR 2.14 (FUND-071 still says announced: flag for Mella); gov.ie 403 on all pages, ncs/hive/pobal unreachable; section D in #1850. Colm's 3 Dec owner-steps-back scenario pack (#1466 comment) mapped in #1794 §AJ (BC-27..33, D-131..135, SEC-29..32); summary comment on #1466. New: #1925 CHILD-DIET-007 (spec:contracted, parent #1449), #1926 CHILD-PLACE-001 (spec:thin, parent #1448). Night-10 blocks added to #1578 (dated absence, place and fees unchanged), #1596 (cover hand-over), #1457 (chat never changes collectors), #1688 (no double send after worker loss). Conflict: #1779 + AI-004 forbid Hermes ranking/drafting offers vs scenario pack 'exact offer draft' (Hermes path). tabstax#1509 not readable. 2 mockups. Deck rev 10. Next free: BC-34, D-136, SEC-33, IE-WATCH-002.
- 2026-12-03 (night 9, light pass): 1 researcher agent + integrator. Source re-check: no pack value change; fixed #1850 label (2026/27 = Core Funding Year 5, caps already FUND-049); NCS EUR 2.50 and cap EUR 250 still have no start date. Cross-check in CHILD-ARCH #1794 §AI (BC-22..26): ratio alarm fix #1879/mig 166 counts rostered not present staff, silent 1:8 fallback, updates ratio_breach_log in place; #1904 Telegram paging fine; #1895 INS-RATIO should read #1502 slot verdicts. Deck rev 9. 0 contracted (all thin blocked on people). Next free: BC-27, IE-WATCH-002.
- 2026-12-02 (night 8, light pass): 2 agents (researcher, re-groom) + integrator. Source re-check: no funding/Tusla/DPC change; one new watch item: Tusla expects the School Age Services Regulations 2026 in Q4 2026, replacing S.I. 575/2018 (not published) -> CHILD-REG part 7 #1850 (IE-WATCH-001), comment on #1791. Re-groom of night-7 designer nits done on #1591 #1593 #1691 #1692 #1792 (mockup links verified intact; #1593 new example renamed Orla Kenny -> Gráinne Lynch per SEC-28; #1692 free_text locked off on WhatsApp/Telegram until Q-S10 accepted; #1591 mockup still shows old child name Aoife, harmless). Cross-check of new owner-filed crèche issues #1831 #1832 #1834 in CHILD-ARCH #1794 §AH (BC-18..21): #1831 hard-codes ECCE 1:11 09:30-12:30 (should read pack via #1502 slot verdicts); #1832 pages from frozen ratio_breach_log; #1834 is a second pitch to Mella. Deck rev 8 (rule-packs stamp + notes, privacy card: AI never between a ratio alert and a person). 0 contracted (all thin blocked on people). Next free: IE-WATCH-002, BC-22.
- 2026-12-01 (night 7): 6 agents (3 designers, 1 researcher, 1 rename re-groom, integrator). 7 mockups (#1591 #1593 #1687 #1691 #1692 #1782 #1792): every contracted UI story now has a mockup. Source re-check: no change (Tusla newest still CSR-RN14.3; no Core Funding Year 6 cap table; no ECCE 2026/27 rules/agreement; NCS EUR 2.50 start date still unpublished; attendance retention 2y care vs 6y funding = separate clocks, keep to later, already in RET-002/FUND-022/FUND-046). #1797 at 56.6k chars: next rules go in a new CHILD-REG part 7. Rename pass: 59 bodies, 342 replacements (Orla Kelly -> Niamh Byrne, or Sile Brennan where a Niamh already existed; Sandra-as-example -> Deirdre Walsh); left alone: #1736 (workforce side), #1794 SEC-28 history, owner/reviewer lines. Integrator: #1782 small-number scenario fixed (old example never exercised the second-cell rule); 3 mockup links lost to the concurrent rename edit and restored. Deck rev 7. 0 newly contracted: remaining thin stories all blocked on people. Designer-found spec nits for the next re-groom: #1591 "Aoife Byrne" is both a staff member and a child, two Seans ambiguous, no review-item kind for clock drift; #1593 Mary Murphy has two staff categories across scenarios, no exemption validUntil cited; #1691 sign-in link "is sent" vs a button testid, title shows day before it is picked; #1692 free_text data class has no rule for WhatsApp (Q-S10); #1792 no fee amounts cited (mockup labels its amounts invented). Scope now in light-pass mode.
- 2026-11-30 (night 6): 8 agents. 25 mockups (#1456 #1459 #1470 #1501 #1505 #1506 #1578 #1580 #1581 #1584 #1585 #1586 #1589 #1592 #1598 #1671 #1674 #1675 #1676 #1683 #1684 #1685 #1689 #1694 #1793), each linked under ## Mockup in its issue. Re-grooms done: D-129/D-130 key names in #1670 #1671 #1677 #1679; #1461 school-age regime (RAT-009..014, #1791 dependency); STAFF-008/RAT-013 cited in #1593 #1595; SEC-17 in #1765 #1770, SEC-15 in #1777; care-log contract name aligned. Source re-check: IE-CARE-012..016 added to #1797 (Tusla CSR-RN14.3 vetting every 36 months, first disclosure within 6 months, foreign police clearance, 5 PHECC first-aid courses, anti-choking devices banned); no funding change (no NCS EUR 2.50 start date, no Core Funding Year 6 cap table, no ECCE 2026/27 new edition). Deck rev 6 (mockup links, rule-pack re-check stamp, real names off slide faces). 0 newly contracted: every remaining thin story is blocked on a person. Still without mockup: #1591 #1593 #1687 #1691 #1692 #1782 #1792 (+ backend-only #1500 #1510 #1512 #1513 #1583 #1599 #1688 #1791). Leftover: #1461 and other older Gherkin still use 'Orla Kelly'/'Sandra' (rename pass). New open questions: vetting-expiry warning lead time (12 weeks = Tusla advice, not regulation); non-PHECC first aid certificates.
- 2026-11-29 (night 5): 10 agents. 30 rules sourced in CHILD-REG part 6 #1797 (IE-MED-016..028, IE-CARE-001..011, IE-FUND-078..083); FUND-052 effective date corrected (Budget 2027 says "from September", no year; no date for EUR 2.50). ADR-027..030 PR #1795 (docs, CI green, not merged). CHILD-ARCH part 6 #1794: D-123..D-130 (netting key settled = funding.crossScheme.nettingOrder D-129; ECCE expected subsidy D-130 amends D-51), security SEC-12..28. 5 stories spec:contracted: #1591 (split; unsourced emergency cases to new thin #1796), #1782, #1791, #1792, #1793 (last three new from gap audit). Still thin, all blocked on a person: #1672 (Hive sample / ncs.gov.ie unreachable from session), #1474 (Colm: Timebreez or Hubduck), #1766 #1771 #1772 (Q-B1), #1796 (reviewer). 8 mockups. Deck rev 5. Scope now nearly exhausted: next nights = mockups for the ~35 contracted stories without one, re-groom C-64 key names (#1670 #1671 #1677 #1679 to D-129 names), #1461 amend for school regime (#1791, SEC-23), #1593/#1595 cite STAFF-008/RAT-013, #1765 #1770 take SEC-17 and #1777 SEC-15, align care-log contract file name (feature_care_log.yml vs feature_child_care_log.yml), mockup palette must map to repo tb-brand blue (tokens.md), don't reuse the name Orla (seed data). Then light pass mode.
- 2026-11-28 (night 4): 10 agents. 66 rules sourced in #1761 (FUND-066..077, PAY-001..007, CONS-001..007, TAX-001..002, PAR-012..018, SVC-001..008, STAFF-009..012, GDPR-022..028, AI-001..005, MIG-001..002, US-CA-ATT-001, 4 GB-ENG sketch rows). Decisions D-87..D-122 in #1762 + back-check BC-01..17; security SEC-01..05 fixed 5 unsafe D-rows (amendment block in #1762). 19 stories spec:contracted: #1770 #1773 #1774 #1775 #1776 #1678 (payments), #1763 #1764 #1765 #1767 #1768 #1769 (parent comms), #1777 #1778 #1779 (Hermes), #1780 #1781 (multi-site), #1472 #1783 (TeachKloud import). Thin: #1766 #1771 #1772 (Q-B1 merchant account), #1782 (ADR-027 + same company or two). 21 new issues (#1761-#1783). 19 mockups. Deck rev 4. Next nights: write ADR-027..030 as docs; #1591; #1672 (Hive sample); #1474; light re-check of ECCE 2026/27 agreement copy (E27 cites one #1497 says missing); NCS 2026 thresholds confirm on ncs.gov.ie (FUND-071).
- 2026-11-27 (night 3): 10 agents. 52 rules sourced in #1668 (FUND-057..065, GDPR-006..021, PAR-001..011, LOG-001..005, SAFEG-001..006, GB-ENG sketch); decisions D-40..D-86 in #1669. 25 stories spec:contracted: funding #1670 #1671 #1673 #1674 #1675 #1676 #1677 #1679; care log #1680-#1685; parent comms #1686-#1693 #1694, plus #1578 and #1581 re-groomed. 27 new issues (#1668-#1694) + security #1697 (staff whatsapp-webhook fails open without secret, static reading). 7 mockups. Deck rev 3 (parent comms slide, edge join table; step-out slide removed). Still thin: #1672 (Q-F2 Hive sample), #1678 (Q-B5 VAT), #1474 (Timebreez vs Hubduck). Epic bodies #1447 #1448 #1450 #1451 #1453 #1454 updated; #1450 headline corrected per D-55. Next nights: CHILD-FUND-006 payments (Q-B1) + FUND-009, CHILD-PAR-004..006 and PAR-012 complaints, #1466, #1468, #1449 leftovers (#1591), #1595/#1470 once D-09 is answered.
- 2026-11-26 (night 2): 10 agents. 47 IE rules sourced (now 163 IE), incl. school-age 1:12 (S.I. 575/2018), Tusla medication guidance (two-person check, parent signs on collection), sleep. 31 stories spec:contracted (#1458 #1459 #1462 #1463 #1464 #1503 #1577 #1504 #1507 #1510 #1512 #1579 #1580 #1582 #1583-#1590 #1592 #1593 #1594 #1596-#1600 #1469). 24 new issues (#1577-#1602). 8 mockups. Deck rev 2. Living docs split: #1601, #1602. Still thin: #1470 #1578 #1581 #1591 #1595. Next nights: #1451 (funding stories CHILD-FUND-001..009 from #1497 netting rules), #1450 (care log, incidents: LOG-001..007; rules now in #1601 INC), #1453 (parent comms, CHILD-PAR-010 first), #1466, #1468; also CHILD-ENR-001 enrolments (D-39), CHILD-GDPR rights rules for #1581.
- 2026-11-25 (night 1): 10 agents. 116 IE rules sourced (60 care + 56 funding), GB-ENG sketch. 15 stories spec:contracted, 14 new issues, 4 mockups, deck rev 1. Next epics in order: #1449 (no stories yet), #1452, #1451 (stories from netting rules), #1450, #1453, #1466, #1468; also finish #1448 (#1458 #1459 #1462 #1463 #1464 #1469 #1470 #1472-1474 still thin).

## Issues
| Issue | Title | Label | Last groomed | Mockup | Open questions |
|---|---|---|---|---|---|
| #1448 | EPIC: Child-side A: Staff-confirmed offline child check-in/out + Hive-grade roll book (Pha | spec:thin | 2026-11-27 | - | - |
| #1449 | EPIC: Child-side B: Child profile, dietary needs, allergens and medication | spec:thin | 2026-11-26 | - | - |
| #1450 | EPIC: Child-side C: Teacher notes, daily care log and incidents | spec:thin | 2026-11-27 | - | - |
| #1451 | EPIC: Child-side D: ECCE/NCS funding, Hive week worklist and family invoicing | spec:thin | 2026-11-28 | - | - |
| #1452 | EPIC: Child-side E: Teacher tools (room tablet: my room now, step-out guard, handover, hea | spec:thin | 2026-11-26 | - | - |
| #1453 | EPIC: Child-side F: Parent communications (portal, messages with read receipts, absences,  | spec:thin | 2026-11-28 | - | - |
| #1454 | EPIC: Child-side G: Country policy layer (child policy packs: IE first; GB-ENG, US-state a | spec:thin | 2026-11-27 | - | - |
| #1455 | CHILD-ATT-001: Staff-confirmed child check-in/out that parents can start (pack-driven; IE  | spec:contracted | 2026-11-25 | https://claude.ai/artifact/Gf2ekv1LwxHTpc216WPj19 | build after #1504 online path |
| #1456 | CHILD-ATT-002: Offline kiosk/tablet: queue signed check-in events and sync later | spec:contracted | 2026-11-30 | https://claude.ai/artifact/MZk77eNHdYSHKUCNdhULdt | build after #1504 online path |
| #1457 | CHILD-ATT-003: Collector checks at pickup: photos, authorised list, one-time codes | spec:contracted | 2026-11-25 | https://claude.ai/artifact/7wCVAAWt2Sq64y6vwfdmkq | - |
| #1458 | CHILD-ATT-004: Child absences: staff-marked, parent-reported (portal) and auto no-show, wi | spec:contracted | 2026-11-26 | https://claude.ai/artifact/8yZ2xWu8hzCPwkr1hNTjqq | - |
| #1459 | CHILD-ATT-005: Room moves, outings and school runs as attendance segments | spec:contracted | 2026-11-30 | https://claude.ai/artifact/HRiN2oLFE5sNgNUryRedjS | - |
| #1460 | CHILD-ATT-006: Weekly attendance register (roll book) export: times, recorder, absences | spec:contracted | 2026-11-29 | https://claude.ai/artifact/TqePcMf2drctRZiRoBj8kF | - |
| #1461 | CHILD-ATT-007: Live ratio feed from staff-confirmed child attendance and real staff presen | spec:contracted | 2026-11-30 | https://claude.ai/artifact/Gf2ekv1LwxHTpc216WPj19 | - |
| #1462 | CHILD-ATT-008: Late pickup escalation in guardian contact order, with the staffing consequ | spec:contracted | 2026-11-29 | https://claude.ai/artifact/7ffimqG2GWC8UnDjKg3G2T | - |
| #1463 | CHILD-ATT-009: Visitor log: approved entry, pack-driven register fields and logged 1-year  | spec:contracted | 2026-11-29 | https://claude.ai/artifact/DDQ9vfKr28qJmRYBeazYuh | - |
| #1464 | CHILD-ATT-010: Emergency roll call: one tap, offline list of everyone on site, accounted-f | spec:contracted | 2026-11-26 | https://claude.ai/artifact/3RFSn75y9a6ZwyzBtd5cs9 | - |
| #1466 | EPIC: Child-side H: Hermes chief-of-staff agent for crèche admins (optional, MCP-connected | spec:thin | 2026-11-28 | - | - |
| #1468 | EPIC: Multi-location and multi-organisation tenancy (shared staff, site isolation, group r | spec:thin | 2026-11-28 | - | - |
| #1469 | CHILD-TT-006a: Morning room balance: suggested child moves, merges, splits and staff moves | spec:contracted | 2026-11-26 | https://claude.ai/artifact/383wzXDGzHno5tqLdA8oGr | - |
| #1470 | CHILD-TT-007: Staff tap into a room with their Paxton fob on the room tablet | spec:contracted | 2026-11-30 | https://claude.ai/artifact/TK1opQbAVWTHTRZVhYs6Su | Paxton fob Web NFC test result to record (not blocking) |
| #1471 | CHILD-ATT-011: Ratio proof report for any room and time window | spec:contracted | 2026-11-25 | https://claude.ai/artifact/3dWemvAYRM8YDEpwuF7VWB | - |
| #1472 | CHILD-MIG-001a: Staged child import for the move off TeachKloud: signed-off mapping report | spec:contracted | 2026-11-28 | https://claude.ai/artifact/MNYFRFbDwyJ7zzb7vYEPnK | - |
| #1473 | CHILD-P0: TeachKloud exit test with Sandra (discovery, no code) | spec:thin | - | - | - |
| #1474 | CHILD-LOG-006: Safety checklists and policy acknowledgement | spec:thin | 2026-11-29 | - | Colm: Timebreez or Hubduck (recommend record in Timebreez, Hubduck thin client) |
| #1500 | CHILD-ATT-000: Append-only `child_attendance_events`, legacy `child_attendance` backfill a | spec:contracted | 2026-11-25 | - | - |
| #1501 | CHILD-ATT-002b: Manager review queue for held attendance events (clock drift, conflicts, g | spec:contracted | 2026-11-30 | https://claude.ai/artifact/1vQh6XTX6CXxkKg3JtJ7zF | - |
| #1502 | CHILD-ATT-007b: Persisted 15-minute ratio slots and the room ratio timeline (with revision | spec:contracted | 2026-11-25 | https://claude.ai/artifact/3dWemvAYRM8YDEpwuF7VWB | - |
| #1503 | CHILD-ATT-011b: Staff roster record export per area per day (QRF3 Reg 11 CR3; S.I. 221/201 | spec:contracted | 2026-11-29 | https://claude.ai/artifact/AaafuMwHS3W3WGUThrzraq | - |
| #1504 | CHILD-SEC-002: Enrolled, revocable room tablets and kiosks (device keys, device API, quick | spec:contracted | 2026-11-26 | https://claude.ai/artifact/2wYQgngUYeSBQ8BFmowo5z | - |
| #1505 | CHILD-GDPR-001: Consent register, lawful basis per data class and processor register (pare | spec:contracted | 2026-11-30 | https://claude.ai/artifact/FyPv7xMamFosrBkDjPg8EU | - |
| #1506 | CHILD-GDPR-002: Retention classes from the pack, a single logged purge, and "left" status  | spec:contracted | 2026-11-30 | https://claude.ai/artifact/5Jq5cQhA7ygTjUPtEWc25s | - |
| #1507 | CHILD-MOD-001: Childcare module on/off switch per org, and child staff roles | spec:contracted | 2026-11-26 | https://claude.ai/artifact/2czJ3dXgben2nzH8EbnvGD | - |
| #1508 | CHILD-POL-001: Child policy packs, selection and org overrides | spec:contracted | 2026-11-25 | https://claude.ai/artifact/2Ymu3A6nNVJazgtAmWy4UQ | - |
| #1509 | CHILD-POL-002: IE child policy pack v1.0.0 (care, records, safety, data protection rules) | spec:contracted | 2026-11-25 | https://claude.ai/artifact/2Ymu3A6nNVJazgtAmWy4UQ | - |
| #1510 | CHILD-POL-002b: IE child policy pack 1.1.0 funding content (ECCE, NCS, Core Funding, AIM) | spec:contracted | 2026-11-26 | - | - |
| #1511 | CHILD-POL-003: "Why this number" trace for every pack-driven output (decision records + sh | spec:contracted | 2026-11-25 | https://claude.ai/artifact/2Ymu3A6nNVJazgtAmWy4UQ | - |
| #1512 | CHILD-POL-004: GB-ENG skeleton child pack as a schema test (proves a new country needs no  | spec:contracted | 2026-11-26 | - | - |
| #1513 | CHILD-SEC-001: No-anon contract and per-table RLS test harness for child data | spec:contracted | 2026-11-25 | - | - |
| #1577 | CHILD-SAFE-001: Fire drill and fire equipment records (pack-driven; IE S.I. 221/2016 Reg 2 | spec:contracted | 2026-11-26 | https://claude.ai/artifact/3RFSn75y9a6ZwyzBtd5cs9 | - |
| #1578 | CHILD-ATT-004b: Absences from parent chat messages, and the no-show prompt to the guardian | spec:contracted | 2026-11-30 | https://claude.ai/artifact/V9DhDYMNBqu3VLa74kuBB7 | - |
| #1579 | CHILD-SEC-002b: Offline quick-PIN check on enrolled devices (device-bound same-day verifie | spec:contracted | 2026-11-26 | https://claude.ai/artifact/2wYQgngUYeSBQ8BFmowo5z | - |
| #1580 | CHILD-GDPR-003: DPIA template and controller pack, pre-filled from live data | spec:contracted | 2026-11-30 | https://claude.ai/artifact/WpPvWkosUuo69u863H9hSi | - |
| #1581 | CHILD-GDPR-004: Data subject requests for child records (access with welfare withhold, era | spec:contracted | 2026-11-30 | https://claude.ai/artifact/DTNvu8K5aHpZvbyJDqxF1k | - |
| #1582 | CHILD-SEC-005: Inspector time-boxed read-only links to the pack's inspection exports | spec:contracted | 2026-11-26 | https://claude.ai/artifact/2czJ3dXgben2nzH8EbnvGD | - |
| #1583 | CHILD-DIET-001a: Art 9 health tables, H0/H1/H2 read tiers and locked legacy medical_notes  | spec:contracted | 2026-11-26 | - | - |
| #1584 | CHILD-DIET-001b: Structured allergens from the pack taxonomy, portal change requests and s | spec:contracted | 2026-11-30 | https://claude.ai/artifact/6ZUKiLzkWV4WLcDaZ2mwPA | - |
| #1585 | CHILD-PROF-001: Child record core: GP, immunisations, conditions, emergency contacts, emer | spec:contracted | 2026-11-30 | https://claude.ai/artifact/KsiHNwq4Ef1ba7Dgb64FnN | - |
| #1586 | CHILD-DIET-002: Dietary requirements, effective-dated (codes for the kitchen, detail for t | spec:contracted | 2026-11-30 | https://claude.ai/artifact/QdXaSSqiLu2h7iTaETGuc5 | - |
| #1587 | CHILD-DIET-003: Allergen badges everywhere, including cover staff the moment they are rost | spec:contracted | 2026-11-26 | https://claude.ai/artifact/4XjvvcTGQTgBw3j9YXHDMT | - |
| #1588 | CHILD-DIET-004: Kitchen view: menu x children present x conflicts, per-dish allergen decla | spec:contracted | 2026-11-26 | https://claude.ai/artifact/4XjvvcTGQTgBw3j9YXHDMT | - |
| #1589 | CHILD-DIET-005a: Medication consent per medicine (portal only), medicine receipt check and | spec:contracted | 2026-11-30 | https://claude.ai/artifact/BkpynWVX7XsZcgWWYvTMV9 | - |
| #1590 | CHILD-DIET-005b: Medication administration record with pack-driven two-person check and pa | spec:contracted | 2026-11-26 | https://claude.ai/artifact/D6tvstcbqtSDXzxur2KeR6 | - |
| #1591 | CHILD-DIET-005c: Emergency administration, offline medication recording and school-age sel | spec:contracted | 2026-12-02 | https://claude.ai/artifact/BMbb8KQfw1aPwsVGj1iV9J | unsourced emergency cases moved to #1796 |
| #1592 | CHILD-DIET-006: Child record completeness check from the pack's required fields | spec:contracted | 2026-11-30 | https://claude.ai/artifact/Hc9cSWjh85KJvhde7o8EiB | - |
| #1593 | CHILD-STAFF-001: Ratio-countable staff facts: category, qualification, first aid, person-i | spec:contracted | 2026-12-08 | https://claude.ai/artifact/C6fHn6KreMAzVh8mVh2JZM | - |
| #1594 | CHILD-TT-001: "My room now" on the room tablet: children in/expected/absent, staff in the  | spec:contracted | 2026-11-26 | https://claude.ai/artifact/6twbYHGmAPPAijbv7xuEBm | - |
| #1595 | CHILD-TT-002: Step-out and break guard on the room tablet: ratio effect, pack checks, cove | spec:contracted | 2026-11-30 | https://claude.ai/artifact/6twbYHGmAPPAijbv7xuEBm | - |
| #1596 | CHILD-TT-003: Room handover checklist and end-of-day room close (everyone accounted for) | spec:contracted | 2026-11-29 | https://claude.ai/artifact/LeGCwKaDhQSv2nmiDHquLQ | - |
| #1597 | CHILD-TT-004: Scheduled room headcount checks with drift alerts and recorded missed checks | spec:contracted | 2026-11-29 | https://claude.ai/artifact/3CT4p2hKst17JLMzibCo1r | - |
| #1598 | CHILD-TT-005a: Shared room tablet operator mode: staff PIN/fob unlock, switch, auto-lock,  | spec:contracted | 2026-11-30 | https://claude.ai/artifact/J56uPL19ApXyL2SDpg1kjL | - |
| #1599 | CHILD-TT-005b: Minimal encrypted room tablet caches and wipe evidence (incl. the emergency | spec:contracted | 2026-11-26 | - | - |
| #1600 | CHILD-TT-006b: Room balance cost effect and morning notice to the person in charge | spec:contracted | 2026-11-26 | https://claude.ai/artifact/383wzXDGzHno5tqLdA8oGr | - |
| #1601 | CHILD-REG (part 3): IE allergens, medication, incidents, sleep and school-age rules (night | doc | 2026-11-26 | - | - |
| #1602 | CHILD-ARCH (part 3): health data, room tablet tools, devices and night-2 decisions | doc | 2026-11-26 | - | - |
| #1668 | CHILD-REG (part 4): IE funding 2026/27 updates, GDPR rights, parent comms and care log rul | doc | 2026-11-27 | - | - |
| #1669 | CHILD-ARCH (part 4): funding ledger, care log, parent comms data model and security (night | doc | 2026-11-27 | - | - |
| #1670 | CHILD-ENR-001: Enrolments, weekly booking patterns and exceptions, checked against the liv | spec:contracted | 2026-11-30 | https://claude.ai/artifact/XNxe7FeBT6Mh5tSNJKGeqh | - |
| #1671 | CHILD-FUND-001: Funding registrations copied from the funder award, with overlap and award | spec:contracted | 2026-11-30 | https://claude.ai/artifact/3HteXEXSr7MQJtxDTyZ5xi | - |
| #1672 | CHILD-FUND-002: Funder export import and reconcile (read-only towards the funder; IE Hive  | spec:thin | 2026-11-29 | - | Q-F2 Hive sample or read Hive guides (ncs.gov.ie unreachable from session) |
| #1673 | CHILD-FUND-003: Monday funder worklist from the roll book, with the days and recorders beh | spec:contracted | 2026-11-27 | https://claude.ai/artifact/NtnD5Nh5mRAnmgEgLutLKY | - |
| #1674 | CHILD-FUND-004: Programme year, service calendar, readiness checklist and AIM supports (ro | spec:contracted | 2026-11-30 | https://claude.ai/artifact/HUWheX9FQVcpgpuXu9ET7K | - |
| #1675 | CHILD-FUND-005a: Fee schedules with sourced cap, fee-freeze and notice checks before publi | spec:contracted | 2026-11-30 | https://claude.ai/artifact/XS7xGh1mp1hyux5TBLj5xR | - |
| #1676 | CHILD-FUND-008: Universal payer model: family and agency payers, guardian members and per- | spec:contracted | 2026-11-30 | https://claude.ai/artifact/N3yWG5P3DHKA8e6iDpkwJQ | - |
| #1677 | CHILD-FUND-005b: Billing preview with ECCE and NCS netted per line and the rule shown on e | spec:contracted | 2026-11-30 | https://claude.ai/artifact/GYQccBfVV4eS2K7vBEdxee | - |
| #1678 | CHILD-FUND-005c: Hash-checked invoice run, gap-free numbering and self-explaining invoice  | spec:contracted | 2026-11-28 | https://claude.ai/artifact/U3aGrsZLo6uPWtECE9aesJ | - |
| #1679 | CHILD-FUND-007: Expected vs received subsidy with each variance explained from recorded ev | spec:contracted | 2026-11-30 | https://claude.ai/artifact/JznBwZD1xwAUmHxKFnqdhP | - |
| #1680 | CHILD-LOG-001: Quick-entry care log per child or whole room on the room tablet (meals, bot | spec:contracted | 2026-11-27 | https://claude.ai/artifact/XCjP5XC314tKi2CdiLaGfD | - |
| #1681 | CHILD-LOG-002a: Accident and incident record with coded body map, witnesses and first-aide | spec:contracted | 2026-11-27 | https://claude.ai/artifact/APSnMwcygu5TSJHJiHxswu | - |
| #1682 | CHILD-LOG-002b: Incident shared with parents and acknowledged at pickup (never blocks chec | spec:contracted | 2026-11-27 | https://claude.ai/artifact/APSnMwcygu5TSJHJiHxswu | - |
| #1683 | CHILD-LOG-003: Handover notes addressed to a room and time window, reaching whoever the ro | spec:contracted | 2026-11-30 | https://claude.ai/artifact/Ed4zrJe8Bgy222HPMLjVBa | - |
| #1684 | CHILD-LOG-004: Parent daily summary generated by template from each child's own care log,  | spec:contracted | 2026-11-30 | https://claude.ai/artifact/M9WpbVtQ8Zi59XhhdmpJvB | - |
| #1685 | CHILD-LOG-005: Restricted safeguarding notes and mandated report tracking (DLP only, never | spec:contracted | 2026-11-30 | https://claude.ai/artifact/HJNdzwR4kPLN4Qoh4f7WEZ | - |
| #1686 | CHILD-PAR-001: Passwordless parent portal with multiple guardians and separated-parent vis | spec:contracted | 2026-11-27 | https://claude.ai/artifact/YTg1yAeTvNG9hoCVqZEjGu | - |
| #1687 | CHILD-PAR-001b: Pre-enrolment information pack and About this centre, generated from live  | spec:contracted | 2026-12-01 | https://claude.ai/artifact/3rockhrQyDUjArhsMUWTuR | - |
| #1688 | CHILD-PAR-010: Parent-only WhatsApp and Telegram channels: fail-closed webhooks, store-fir | spec:contracted | 2026-11-27 | - | Q-S4/Q-S5: WhatsApp transfer basis, Telegram for IE controller |
| #1689 | CHILD-PAR-007: Parent channel preference with opt-in proved from the phone, one-tap switch | spec:contracted | 2026-11-30 | https://claude.ai/artifact/EacQSyCHbBHXWjYPpCMffY | - |
| #1690 | CHILD-PAR-002: Per-child threads and room/centre broadcasts with per-guardian read receipt | spec:contracted | 2026-11-27 | https://claude.ai/artifact/5Tia2pq339ut6jknSkPUFp | - |
| #1691 | CHILD-PAR-008: Sensitive actions portal-only via single-use action links that never sign i | spec:contracted | 2026-12-02 | https://claude.ai/artifact/FwzPDh2iHcVJSJkQpHmM8q | - |
| #1692 | CHILD-PAR-009: Chat safeguards: data-classed templates, sensitive messages portal-only, mi | spec:contracted | 2026-12-02 | https://claude.ai/artifact/QL9yZHSWBSct9DJDJnqehy | Q-S10: free text off until DPIA owner accepts |
| #1693 | CHILD-PAR-003: Parent actions hub and requests (extra session, change a day, add a collect | spec:contracted | 2026-11-27 | https://claude.ai/artifact/Ph2yhZaAQ6NbqVxBvuojGp | - |
| #1694 | CHILD-GDPR-004b: Rectification with parent statements, erasure checked against retention,  | spec:contracted | 2026-11-30 | https://claude.ai/artifact/7QzZfoZkK2NkmsLBingBAv | - |
| #1697 | Security: whatsapp-webhook accepts unsigned requests when WHATSAPP_APP_SECRET is unset (fa | security | 2026-11-27 | - | is WHATSAPP_APP_SECRET set on staging/live (unchecked) |
| #1761 | CHILD-REG (part 5): IE payments, complaints, multi-site, AI assistant and migration rules  | doc | 2026-11-28 | - | - |
| #1762 | CHILD-ARCH (part 5): payments ledger, complaints, multi-site tenancy, AI assistant and imp | doc | 2026-11-28 | - | - |
| #1763 | CHILD-PAR-004a: Daily summary delivered on each guardian's channel, chat-safe sections onl | spec:contracted | 2026-11-28 | https://claude.ai/artifact/RLRueqreEUvY5haTgw1UqQ | - |
| #1764 | CHILD-PAR-004b: Room photos with every child in the frame tagged, sent only under unbundle | spec:contracted | 2026-11-28 | https://claude.ai/artifact/Qth8JXHC1Mi8evriWJcLqw | - |
| #1765 | CHILD-PAR-005a: Parent billing view (read only): invoices with subsidy lines and rules, pa | spec:contracted | 2026-11-30 | https://claude.ai/artifact/UhfddTNL1d4MzwCCCTBC4t | - |
| #1766 | CHILD-PAR-005b: Pay now and Direct Debit set-up in the parent portal (blocked: whose merch | spec:thin | 2026-11-28 | - | Q-B1 whose merchant account |
| #1767 | CHILD-PAR-006: Optional parent attendance sign-off over the staff-recorded entries, with p | spec:contracted | 2026-11-28 | https://claude.ai/artifact/8YLciJjZinhANWT98tXN8q | - |
| #1768 | CHILD-PAR-012a: Complaint case with dated events, impartial handler and named-person locko | spec:contracted | 2026-11-28 | https://claude.ai/artifact/FfUfStHiFKyMHcCFaRBNAP | - |
| #1769 | CHILD-PAR-012b: Complaints review (trends, training evidence), inspector complaints file,  | spec:contracted | 2026-11-28 | https://claude.ai/artifact/WA6bE6Q2HbqoBHQqB9yfUm | - |
| #1770 | CHILD-FUND-006a: Family payment ledger: record and allocate payments, receipts, credit not | spec:contracted | 2026-11-30 | https://claude.ai/artifact/RiN8pKnzkW6sNMbgWuouL9 | - |
| #1771 | CHILD-FUND-006b: Centre's own payment account (two-person payee change) and one-off card p | spec:thin | 2026-11-28 | - | Q-B1 + provider choice |
| #1772 | CHILD-FUND-006c: SEPA Direct Debit mandates, pre-notices, collections and reversals (block | spec:thin | 2026-11-28 | - | Q-B1, Q-S15 IBAN storage |
| #1773 | CHILD-FUND-006d: Bank transfer and standing order reconciliation from an imported statemen | spec:contracted | 2026-11-28 | https://claude.ai/artifact/VsxzTMbEmdk3FEBoWJPcbK | - |
| #1774 | CHILD-FUND-006e: Family statements built from the ledger and sealed with a hash, with refu | spec:contracted | 2026-11-28 | https://claude.ai/artifact/8fYzqKcNXzwkFqgnu9Pfcf | - |
| #1775 | CHILD-FUND-006f: Aged debt and reminders that never reach a paid, queried, scheduled or re | spec:contracted | 2026-11-28 | https://claude.ai/artifact/U8ULDvWsFmhPiiRK3E3NBX | - |
| #1776 | CHILD-FUND-009: Per-service funding, never merged across services, with wrong-location and | spec:contracted | 2026-11-28 | https://claude.ai/artifact/KyU4vpmDGxBa5nxAkEMizx | - |
| #1777 | CHILD-COS-001: Hermes switch-on: DPIA and processor gates, per-call delegated identity, ar | spec:contracted | 2026-11-30 | https://claude.ai/artifact/M4WDTsNhBVCYwXjeGRDEkQ | - |
| #1778 | CHILD-COS-005: Hermes read-only morning brief over the same read functions, every number l | spec:contracted | 2026-11-28 | https://claude.ai/artifact/QKxqGPXrt6FCejj1Ecgiez | - |
| #1779 | CHILD-COS-006: Hermes drafts that a named person approves: exact payload, run once in the  | spec:contracted | 2026-11-28 | https://claude.ai/artifact/Wf28G4rqAAzaBozkJM3BwG | - |
| #1780 | CHILD-TEN-001: Services under one organisation: registration per premises, deadlines from  | spec:contracted | 2026-11-28 | https://claude.ai/artifact/CMSLBA2kdF9RT4fNGNFEEz | - |
| #1781 | CHILD-TEN-002: Shared staff counted per site: latest room tap on an enrolled device, vetti | spec:contracted | 2026-11-28 | https://claude.ai/artifact/TzAXmz53JSGyotRkvgykMz | - |
| #1782 | CHILD-TEN-003: Group reports as guarded totals: sharing agreement per organisation, group  | spec:contracted | 2026-12-01 | https://claude.ai/artifact/JRXuvAT8TEjGSon4ZuEFcM | build after ADR-027 Accepted (PR #1795) |
| #1783 | CHILD-MIG-001b: Cut-over day, rehearsal that never counts, first-week head-count check, le | spec:contracted | 2026-11-28 | https://claude.ai/artifact/B8KHKjLAWDLJAPZiKqakbh | - |
| #1791 | CHILD-POL-006: IE school-age service pack content: school enrolment decides the regime | spec:contracted | 2026-12-02 | - | - |
| #1792 | CHILD-FUND-010: Parent childcare terms that meet consumer law | spec:contracted | 2026-12-02 | https://claude.ai/artifact/Q5dFjhfsz1igd9ahsTqUun | - |
| #1793 | CHILD-FUND-011: Service closures from the pack: 4 weeks' notice, Force Majeure | spec:contracted | 2026-11-30 | https://claude.ai/artifact/9AsqFqoNjAEMDDEjJWJTNY | - |
| #1794 | CHILD-ARCH (part 6): ADR-027..030, D-123..D-130, SEC-12..28 | doc | 2026-12-02 | - | - |
| #1796 | CHILD-DIET-005d: emergency dose with no valid consent, later countersignature, centre stock medicine | spec:thin | 2026-11-29 | - | reviewer: Tusla acceptance of no-consent label and late countersign |
| #1797 | CHILD-REG (part 6): IE emergency medication, care duties, 2026/27 funding re-check | doc | 2026-11-29 | - | - |
| #1850 | CHILD-REG (part 7): IE watch items and night-8..12 source re-checks, IE-WATCH-003 | doc | 2026-12-06 | - | - |
| #1925 | CHILD-DIET-007: Safety briefing for a serious allergy or care plan, acknowledged by the staff responsible now, escalated by centre setting (no AI) | spec:contracted | 2026-12-05 | https://claude.ai/artifact/Sg2rspoTSGbJQXCXaR1z9U | - |
| #1926 | CHILD-PLACE-001: Confirmed vacancy to one approved place offer, centre's own waitlist rules, expiry, one live offer per slot | spec:contracted | 2026-12-06 | https://claude.ai/artifact/QunkQ7Vd9uuHbLvU8k6vbx | Colm 6 Dec: follow recommendations (Hermes no offers; tabstax#1509 dropped); waitlist order + retention are centre settings |

| #2043 | Room intervals in one shift (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/V9qub4m8vnSqkL9nqMtXUn | split #2064 |
| #2044 | Planning setup and blocks (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/V9qub4m8vnSqkL9nqMtXUn | planning minutes = org setting (FUND-092) |
| #2045 | Room phone shared Room mode (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/7ymfEbiaivz4JidHjhY1r8 | Colm: SEC-33 managers-only setup, SEC-34 name+PIN (defaults) |
| #2046 | Paired room check-out/check-in (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/D6wbwwSocdiZv9v3PS2cPj | split #2067 |
| #2047 | Arrange/replace/cancel room cover (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/V9qub4m8vnSqkL9nqMtXUn | split #2065 |
| #2048 | Room messages + auto cover updates (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/H1TAUY3coHy6aE9HsygxLM | - |
| #2049 | Confirmations + missed-swap alerts (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/8UzCwN2qr59ck4usWX7XiS | - |
| #2050 | Actual staffing evidence (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/2fuk6DimL3nZGNbSKHhnzn | premium split #2066 (IE-WATCH-004) |
| #2051 | Planning-time report (#2042) | spec:contracted | 2026-12-11 | https://claude.ai/artifact/2fuk6DimL3nZGNbSKHhnzn | - |
| #2064 | Room-interval readers: ratio rota tier, roster views, copy/publish (#2042) | spec:contracted | 2026-12-12 | https://claude.ai/artifact/JBx8qqX9CiEmdYFxVnmpB1 | - |
| #2065 | Needs cover / release cancel on absence (#2042) | spec:contracted | 2026-12-12 | https://claude.ai/artifact/16s5MqUQbHEEmQHUsn9i6q | SSST value for room_cover.replan.maxSuggestions at rehearsal |
| #2066 | Graduate Lead Educator Premium hours (#2042) | spec:thin | 2026-12-12 | - | Year 5 agreement Sch. 2 unreadable; assigned vs worked hours (Mella) |
| #2067 | Ad hoc cover + manager-verified fallback (#2042) | spec:contracted | 2026-12-12 | https://claude.ai/artifact/JWAHz9X7ZafTNS1nV4g4o9 | funding reviewer: does manager_verified count as Core Funding evidence |
| #2071 | CHILD-PAR-013a: Parent assistant in the portal (#1453) | spec:contracted | 2026-12-12 | https://claude.ai/artifact/4JBXwDPNBGWyFxZ1buS3Lb | build waits on ADR-032 (proposed, #2074) |
| #2072 | CHILD-PAR-013b: Guardian MCP for a parent's own AI assistant (#1453) | spec:thin | 2026-12-12 | https://claude.ai/artifact/4JBXwDPNBGWyFxZ1buS3Lb | Colm + DP reviewer: may a parent's own assistant receive care records (rec: link-only default) |
| #2073 | CHILD-PAR-013c: Closure answers + keep me updated (#1453) | spec:contracted | 2026-12-12 | https://claude.ai/artifact/4JBXwDPNBGWyFxZ1buS3Lb | - |
| #2074 | CHILD-ARCH (part 7): BC-44..61, D-143..157, SEC-39..48, ADR-032 proposed | doc | 2026-12-12 | - | next BC-62, D-158, SEC-49, ADR-033 |

## Artifacts (night 18 additions)
- Parent assistant walkthrough: https://claude.ai/artifact/4JBXwDPNBGWyFxZ1buS3Lb
- Pitch deck rev 15 (13 Dec): https://claude.ai/artifact/VxYydcbQJaxs4hoBt6PPGD

## Cross-night open questions
- Pam's day-to-day role (not on record; ask Colm).
- Named competent reviewer for IE rule content (care, and separately funding) (Q-R2).
- Attendance retention: 2 years after leaving (care) vs 6 years (funding) (Q-R1).
- Who does the Hive return and payroll at SSST day to day (Mella per memory, #1447 says Sandra's Hive week).
- Q-P1: who owns the DPIA / is DPO at Timebreez and at each centre (blocks DPIA sign-off #1580 and any pilot with real children, not the build).
- Q-B1: whose merchant account takes family money (blocks #1766 #1771 #1772; ledger, statements, bank reconcile and debt are contracted without it).
- Q-F2: a sample Hive export from Sandra (blocks #1672).
- Q-B5: answered from sources night 4 (childcare exempt, family invoice not a VAT invoice; TAX-001/002); #1678 contracted; accountant still to confirm.
- Q-S4 / Q-S5: lawful transfer basis for WhatsApp (Meta); is Telegram acceptable for an IE controller (#1688). Named data-protection reviewer.
- #1474: build checklists and policy sign-off in Timebreez, or deliver through Hubduck (Colm).
- Pack key name for netting order (#1510) and ECCE expected-subsidy model (D-51 vs #1679).
- Q-H1: does a portal typed-name signature meet "signed parental consent" (MED-001, MED-007)? Named reviewer.

- ADRs (27 Nov, Colm "adrs now"): child-side ADR-021..026 live in timebreez docs/architecture/child/ with static CI ratchets (scripts/adr/childChecks.ts), PR #1745 (#1742). New child decisions that are load-bearing go in an ADR, not only a D-row. Next free ADR: 027.

- Night 4: is the university crèche the same company as the first or a separate one (#1468, #1782)? Can one person be in charge of both? Who reviews payment, contract and VAT rules (an accountant and a solicitor)? Which LLM vendor would Hermes use and where does it process data? Absence/closure charging terms (solicitor). Current Tusla complaints process (2017 SOP vs current page).

- Night 5: when does the NCS EUR 2.50 rate start and does it cover children above senior infants (Budget 2027 text silent)? Is SSST a Core Funding Partner Service (fee cap EUR 280 to 250 matters to the deck)? Tusla acceptance of an emergency dose with no valid consent, and of a later countersignature (#1796).

- Night 10: waitlist order for #1926 (siblings first, or date joined first; centre setting either way). May Hermes draft place offers (recommend no: AI-004, #1779)?

- Night 11 (5 Dec 2026, light pass): staff-side go-live moved to Mon 14 Dec (training Thu 10 Dec, #1193); deck rev 11 updates 5 slides. New CHILD-REG-IE-WATCH-002 in #1850 (services to publish admissions policies, DCDE action plan) wired into #1926. #1926 date and testid nits fixed; #1925 testid nits fixed. IE-WATCH-001 still unpublished. Next free: IE-WATCH-003. Child issue bodies still say "go-live Mon 7 Dec" in their post-go-live line: harmless, fix when next touched.
- Night 11 open: may #1926 be contracted without reading Hulupeep/tabstax#1509 (Colm: add repo access or say ignore it)?

- Night 12 (6 Dec 2026, light pass): no pack value change. New CHILD-REG-IE-WATCH-003 in #1850 (DCDE consultation covers 2016 ELC regs + workforce rules, closed Oct 2025, no draft). Tusla newest notice still CSR-RN14.3; IE-WATCH-001 still unpublished. Deck unchanged (rev 11): nothing changed that alters the pitch. No Colm answers since night 11. Next free: IE-WATCH-004.
- 6 Dec 2026 (Colm reply): #1926 promoted to spec:contracted. Hermes never drafts place offers; tabstax#1509 dropped.

## PRIORITY UNTIL THU 10 DEC 2026: SSST walk-through (Colm, 6 Dec)
Childcare is a MODULE (off by default per org; café never sees it) with country packs. Colm is at SSST Thu 10 Dec (training 12:30). SSST will likely adopt the child side once the staff side works; Colm wants the child side validated with Sandra, Mella and Pam BEFORE build ("better plan than for Timebreez"). Nightly job stays nightly.
- Walk-through deck (validation, not the pitch): https://claude.ai/artifact/N1AcBdo1aHUbfyhwAXNex9 — 43 slides, 6 PROCESSES with scenarios (Colm 6 Dec: show process: Android tablet check-in and all its scenarios, pick-up, allergies, ratios, parent absence notices; capture Mella's questions). Each scenario = mockup screenshot in that state + one question. Screens made by clicking mockup demo buttons in Playwright. Feedback sheet: /mnt/project-files/child-side/thursday-10-dec/feedback-sheet.md
- Night 13 done (roll call + 20-minute route). Nights 14-15 (8-9 Dec): refine THIS deck first (clearer screenshots of the key state, plain words, no question SSST already answered: check #1193 and sandra-mella-preanswers), consider moments not yet in it (absence reported by a parent #1458/#1578, emergency roll call #1464, late pick-up #1462, allergy briefing #1925), keep the feedback sheet in step. Pitch deck VxYydcbQJaxs4hoBt6PPGD second.
- Build wave 0 (feedback-independent) proposed to Colm 6 Dec: #1507, #1508, #1509, #1511, #1504; then ratio core #1502, #1461, #1471 engine. Nothing child-side merges to main before staff go-live 14 Dec (main auto-applies migrations to live).

- Night 15 (9 Dec 2026, light pass, eve of Thu 10 Dec at SSST): no rule value change (#1850 §I; first-aid/anti-choking notices already CARE-015/016; School Age Regs 2026 still unpublished). Wave 0 foundation merged 8 Dec (PR #1943 + #1981, migs 174-184): #1447 body now has a build-status table (data layer only, no screens; issues stay open). Walk-through deck (8 slides) and feedback sheet now say "foundation built, screens designed, not built"; quals + staff-tap notes say the merged calculator never shows "in ratio" without qualifications on file and counts staff from rota + clock only. Pitch deck rev 12 (cover, ratio-proof, rollout). 0 contracted, 0 mockups (all UI stories already mocked). Next: fold Thursday answers from the feedback sheet into issues; next free IE-WATCH-004, IE-STAFF-010.

- Night 16 (10 Dec 2026, light pass, morning of the SSST visit): Tusla notices unchanged (newest CSR-RN14.3); School Age Regs 2026 still no S.I. Gap filled: CHILD-REG-IE-FUND-084 (NCS closures on the calendar beforehand, no retrospective change, max 10 subsidised per programme year) and FUND-085 (NCS bridging: request one week before a full-week closure, pays 90% of provisional allocation) in #1850 §J, from County Childcare Committee pages (secondary, not reviewed); wired into #1673 and #1793 bodies as prompts (labels unchanged). Feedback sheet: one optional Mella question on Christmas bridging under the funder return. Both decks unchanged (walk-through frozen for today; pitch rev 12). 0 contracted, 0 mockups (none owed). Next free IE-FUND-086, IE-WATCH-004, IE-STAFF-010. NEXT NIGHT: fold Thursday's feedback-sheet answers into issues (if Colm returns the sheet).

- Night 17 (11 Dec 2026): Thursday feedback sheet not returned (still blank). Colm filed epic #2042 (room phones, cover handovers, planning evidence; #2043-#2051, #2059 UAT, #2061 help) and #2035 (Core Funding reconciliation pilot, #1451) after the SSST visit; also a Child Paths integration idea (test-only) on #1447. Night 17 contracted all 9 stories, 6 mockups, split-outs #2064-#2067 thin. CHILD-REG #1850 §K: IE-FUND-086..093, IE-STAFF-010, IE-WATCH-004 (Year 5 agreement + Applicant Guidelines unread; earlyyearshive unreachable). CHILD-ARCH #1794 §AK (now 60.7k, next part 7): BC-34..43, D-136..142, SEC-33..38, ADR-031 proposed (plan vs actual). Pitch deck rev 13: new slide cover-planning after ratio-proof (15 slides). Next free: IE-FUND-094, IE-STAFF-011, IE-WATCH-005, BC-44, D-143, SEC-39, ADR-032. Open for Colm: SEC-33/34 defaults; for Sandra: does a planning swap by a non-graduate break the premium; relief cover vs application update.

- Night 18 (12 Dec 2026): contracted #2064 #2065 #2067 #2071 #2073 (5); #2072 (guardian MCP) and #2066 (GLEP, Year 5 text unreadable) thin. Mockups 4: JBx8qqX9CiEmdYFxVnmpB1 (#2064), 16s5MqUQbHEEmQHUsn9i6q (#2065), JWAHz9X7ZafTNS1nV4g4o9 (#2067), 4JBXwDPNBGWyFxZ1buS3Lb (parent assistant walkthrough #2071/#2073/#2072); screenshots /mnt/project-files/child-side/parent-assistant-shots/. CHILD-REG #1850 §L (50.8k): IE-FUND-094/095, IE-WATCH-005, IE-AI-006/007 (EU AI Act Art 50, Art 5(1)(f)), IE-GDPR-029/030. CHILD-ARCH part 7 #2074 created (integrator corrected BC-46/BC-48: publish_schedule_draft mig 189 and record_absence mig 349 exist). Pitch deck rev 14: new slide parent-assistant after parent-comms (16 slides). Next free: IE-FUND-096, IE-STAFF-011, IE-WATCH-006, IE-AI-008, IE-GDPR-031, BC-62, D-158, SEC-49, ADR-033. Open: Colm Q1 (parent's own AI assistant gets records?), Sandra Q5 (auto-cancel planning when no cover? rec no), Mella: GLEP hours assigned vs worked.

- Mockup night 19: Next step for Aoife (#2232, #2233, #2306, #2307): https://claude.ai/artifact/Dt6doin81NoFgg5tyAuh1A
- Mockup night 19: Reflection time for every role (#2234, #2308): https://claude.ai/artifact/GJN3dEgkq8GxayHejj9x8G
- Mockup night 19: Places for a whole term (#2237): https://claude.ai/artifact/2MM9e6gTXkymJSdHbiu5nN
- Mockup night 19: Past correction carried through (#2275): https://claude.ai/artifact/MGJHm6HZFRyMXLM7mcMJBh
- Mockup night 19: Term funding changes (#2238): https://claude.ai/artifact/9pDtN9J6hd8jRM1uMZuEFa

- Night 19 (13 Dec 2026): scope switched to Child Paths epic #2271 (all older child stories already contracted; the MVP is being BUILT in parallel threads, parity 53/66 PASS on staging 13 Dec 00:23 UTC). Contracted 17: #2232 #2233 #2235 #2236 #2237 #2238 #2240 #2241 #2242 #2276 + splits #2301 (billing what-if) #2302 #2303 #2304 #2306 #2307 #2308. Thin 4: #2234 (Q9 who may read a private reflection + keep after leaving), #2239 + split #2305 (Q11 separate practice centre vs rehearsal rows, BC-69), #2275 (Q8 ratio re-version needs ADR-046 amending ADR-035 rule 4). Mockups 5 (above). CHILD-REG part 8 = #2298 (IE-LRN-001..004, IE-STAFF-011, IE-REC-011, IE-FUND-096..098, IE-GDPR-031/032, IE-AI-008/009, IE-PAR-019). CHILD-ARCH part 8 = #2299 §AQ (BC-62..75, D-158..187, SEC-49..62, CHILD-106..119, proposed ADR-045 private reflection, ADR-046 corrections carry through, ADR-047 practice catalogue + AI picks only ids). Findings: bills follow booked hours so a check-out correction changes no bill (BC-62); child_billing_period_events (ADR-030) not built (BC-64); IE pack has no retention for learning/care-log (BC-65). No source value change (newest Tusla CSR-RN14.3; School Age Regs 2026 not on ISB). Deck rev 15. Next free: IE-WATCH-006, IE-STAFF-012, IE-CARE-017, IE-FUND-099, IE-MED-029, IE-AI-010, IE-GDPR-033, IE-LRN-005, IE-REC-012, IE-PAR-020; BC-76, D-188, SEC-63, CHILD-120, ADR-048.
- 13 Dec 08:10 (Colm): "go with your rec" on Q9: private reflection is author-only, deleted staffReflection.keepAfterLeavingDays days after leaving (org setting, required before switch-on). #2234 now spec:contracted. Manager notes = separate record, new #2331 (supervision notes, staff member can read and reply), spec:contracted, no mockup yet. Still thin: #2239, #2305 (Q11), #2275 (Q8).

- Mockup night 20: Supervision notes (#2331): https://claude.ai/artifact/XRQ3RR6m5RoBca59b94sne
- Mockup night 20: Split-day bookings (#2434): https://claude.ai/artifact/25Sm5d4GUifgsdeaxDvDKX

- Night 20 (14 Dec 2026, light pass, staff go-live day at SSST): new child issues since night 19 are build-thread tickets (parity/MVP/parent threads) that already carry Gherkin and are being built directly; not re-groomed. Groomed #2434 (split-day bookings, parent #1670): testids from mockup, size 0.5 LLM-coder day, decision "quick change offers Open full editor or Cancel only", spec:contracted. Mockups 2 (above); #2331 now has its mockup. Sources: Tusla regulatory notices page unchanged (newest CSR-RN14.3 Garda Vetting, Oct 2026); Enforcement Powers (EYI-RN03.1) already on file. No pack value change. Pitch deck rev 16: proven-today slide now 80 of 86 on staging (13 Dec 21:03 UTC, parity thread), 6 open rows in plain words. Still thin, blocked on people: #2239/#2305 (Q11), #2275 (Q8 ADR-046), #2072, #2066, #1766/#1771/#1772, #1672, #1796, #1473, #1474. Mockup ambiguities noted: #2331 "changed role retries save" is a write refusal, not a read one; register "next due" shown as agreed meeting date only.
