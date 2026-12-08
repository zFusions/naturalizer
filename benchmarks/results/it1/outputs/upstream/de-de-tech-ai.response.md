**Erste Fassung:**

## Backup einrichten

Ein zuverlässiges Backup ist ein wichtiger Teil Ihrer IT-Strategie. Um ein tägliches Backup einzurichten, führen Sie folgenden Befehl aus:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Beachten Sie, dass das Passwort in der Datei `/etc/restic/pass` hinterlegt sein muss. Damit sind Ihre Daten gesichert!

**Tells, die noch übrig sind:**
- Der Schlusssatz mit Ausrufezeichen ist ein Abschluss-Jubel ohne neue Information (§2, §13).
- "Wichtiger Teil Ihrer IT-Strategie" ist noch aufgeblasen (§13).
- "Beachten Sie, dass" ist ein Anlauf vor der eigentlichen Aussage (§4).

**Endfassung:** (Befehl und Pfade unverändert)

## Backup einrichten

Ein zuverlässiges Backup gehört zu jeder IT-Strategie. Für ein tägliches Backup führen Sie diesen Befehl aus:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Das Passwort muss in der Datei `/etc/restic/pass` hinterlegt sein.
