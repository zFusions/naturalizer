## Backup einrichten

Ein zuverlässiges Backup ist ein entscheidender Baustein Ihrer gesamten IT-Strategie.

Um ein tägliches Backup einzurichten, führen Sie folgenden Befehl aus:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Das Passwort muss in der Datei `/etc/restic/pass` hinterlegt sein. Damit sind Ihre Daten gesichert.

---
Notizen
- Sprache und Variante: Deutsch (Deutschland), technische Dokumentation, Ebene 2, Sie-Form beibehalten.
- Änderungen: "Tauchen wir ein in die Welt der Datensicherung!" gestrichen; "nicht nur eine technische Maßnahme, sondern ein entscheidender Baustein" direkt als Aussage formuliert; "Es ist wichtig zu beachten, dass" entfernt (das "muss" bleibt); "Herzlichen Glückwunsch - Ihre Daten sind jetzt sicher!" wurde zu einem sachlichen Schlusssatz.
- Unverändert: Überschrift, Codeblock mit dem restic-Befehl, Pfad `/etc/restic/pass`, IP-Adresse und Optionen.
- Hinweis zum Inhalt: Der Befehl allein richtet noch keine tägliche Ausführung ein (dafür bräuchte es z. B. einen Cronjob oder Timer). Das habe ich nicht ergänzt, weil es nicht im Text steht; ein Zusatz wäre sinnvoll.
