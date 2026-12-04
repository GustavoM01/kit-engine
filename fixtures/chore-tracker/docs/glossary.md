# Glossary (ubiquitous language)

| Term | Meaning | In code |
|---|---|---|
| Household | The group of people sharing chores | `Household`, `HouseholdId` |
| Member | A person in a household; one key pair per device install | `Member`, `MemberId` |
| Chore | A recurring task, e.g. "Wash the dishes", worth points | `Chore`, `ChoreTitle` |
| Assign | Make a member responsible for a chore (or nobody) | `ChoreAssigned`, `AssignChore` |
| Complete | Record that the author did a chore; earns its points | `ChoreCompleted`, `CompleteChore` |
| Points | Score earned by completing chores or awarded by others (1-100) | `Points` |
| Award | Bonus points from one member to another, never to oneself | `PointsAwarded`, `AwardPoints` |
| Archive | Retire a chore; history is kept | `ChoreArchived` |
| History | Who earned what, when, for which chore | `HistoryEntry` |
| Event | Immutable record of something that happened | `HouseholdEvent` |
| Sync file / bundle | Encrypted file with a household's events, exchanged between phones | `SyncBundleCodec` |
| Group key | Secret shared by members, encrypts sync files | `GroupKey` |
| Invite | Passphrase-protected file that gives a new member the group key | (Phase 4) |
