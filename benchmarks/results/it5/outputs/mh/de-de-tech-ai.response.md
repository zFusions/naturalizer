## Backup einrichten

Ein Backup ist eine technische Maßnahme und zugleich ein Baustein Ihrer IT-Strategie.

Um ein tägliches Backup einzurichten, führen Sie folgenden Befehl aus:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Das Passwort muss in der Datei `/etc/restic/pass` hinterlegt sein. Damit sind Ihre Daten gesichert.

---
Notes: Sprache: de-DE (hohe Sicherheit) · Kontext: technische Doku · Level 2
- Entfernt: "Tauchen wir ein in die Welt der Datensicherung!", "Es ist wichtig zu beachten, dass" (P04), die gestagte Kontrastform "nicht nur ... sondern" und "Herzlichen Glückwunsch" als Aufblasung.
- Befehle, Codeblock, Dateipfad und Überschrift unverändert gelassen.
