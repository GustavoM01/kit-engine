# Product brief

## Problem
People sharing a home argue about who did what. Existing chore apps need accounts, a cloud service and broad permissions, which is more exposure than a list of chores deserves.

## Users
Members of one household (flatmates, couples, families with teens). Mixed Android and iOS. Often in the same place, rarely all online at once.

## What it does
- Create a **household** and invite members in person.
- Create **chores** (e.g. "Wash the dishes", "Clean the bathroom") with a point value.
- **Assign** chores to members; see who has what (**status**).
- Mark chores **done**: the doer earns the chore's points.
- **Give points** to another member (thanks/bonus); never to yourself.
- See **history** and a **points ranking**.
- **Sync** between phones when people are together: send/receive one encrypted file via the OS share sheet (Quick Share / Nearby Share, AirDrop, Bluetooth).

## Constraints
- No server, no accounts, no internet.
- Security is paramount: zero app permissions; data stays on members' phones.
- Works fully offline; sync is explicit and manual.

## Non-goals (for now)
Server or cloud sync, push notifications, reminders, photos of chores, chat, payments/allowances, web or desktop clients, direct Bluetooth inside the app (possible later via ADR).

## Success
A household of 2-6 people can run a month of chores, sync by file exchange, and every phone shows the same status, history and points.
