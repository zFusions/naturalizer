Ce texte sonne déjà humain, je l'ai laissé inchangé :

J'ai mis trois semaines à comprendre pourquoi mon serveur redémarrait tous les mardis vers 4 h du matin. Pas un plantage : un redémarrage propre, presque poli. Le coupable était une tâche cron oubliée par l'ancien admin, qui lançait une mise à jour du noyau « au cas où ». Je l'ai supprimée, et depuis, plus rien. Morale : lisez vos crontab avant d'accuser le matériel.
