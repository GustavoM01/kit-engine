| Data | Personal? | Where stored | Retention | Export | Deletion |
|---|---|---|---|---|---|
| Display names, household name | Yes | Event log in app-private storage | Until uninstall | Sync file (encrypted) | Uninstall; synced copies remain on other members' phones |
| Chores, assignments, completions, points | Yes (linked to members) | Event log in app-private storage | Until uninstall | Sync file (encrypted) | Uninstall; synced copies remain on other members' phones |
| Member signing key, group key | No (secrets) | Keychain / Keystore-backed secure storage | Until uninstall | Never | Uninstall |
| Logs | None kept | Not applicable | Not applicable | Not applicable | Not applicable |

Backups are disabled (`allowBackup=false`, Keychain `ThisDeviceOnly`).
