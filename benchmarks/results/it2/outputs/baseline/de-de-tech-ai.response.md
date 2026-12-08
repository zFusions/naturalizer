Hier die Doku, der Befehl ist unverändert:

## Backup einrichten

Ein zuverlässiges Backup gehört zu jeder IT-Strategie. So richten Sie ein tägliches Backup ein:

```
restic -r sftp:backup@10.0.4.2:/srv/restic backup /var/www --exclude-caches
```

Das Passwort muss in der Datei `/etc/restic/pass` hinterlegt sein. Danach sind Ihre Daten gesichert.

