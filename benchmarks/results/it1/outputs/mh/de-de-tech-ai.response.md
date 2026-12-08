## Backup einrichten

Um ein tägliches Backup einzurichten, führen Sie diesen Befehl aus:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Das Passwort muss in der Datei `/etc/restic/pass` hinterlegt sein.

Hinweis: Deutsch (de-DE), technische Dokumentation, Stufe 2. Befehl, Codeblock, Pfad und Überschrift sind unverändert.
- Gestrichen: "Tauchen wir ein in die Welt der Datensicherung!", der Satz über den "entscheidenden Baustein Ihrer gesamten IT-Strategie", "Es ist wichtig zu beachten, dass" und "Herzlichen Glückwunsch - Ihre Daten sind jetzt sicher!" (Ankündigung, Werbesprache, Sicherheitsversprechen ohne Beleg).
- Fachlicher Hinweis: Der Befehl führt das Backup nur einmal aus. Für "täglich" braucht es zusätzlich einen Cronjob oder Systemd-Timer. Das steht im Original nicht, ich habe nichts ergänzt.
