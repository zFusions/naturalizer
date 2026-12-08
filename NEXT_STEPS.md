# Passation closée le 2026-12-07

Les étapes de l'ancienne liste sont faites. Rapport : `docs/BENCHMARK_REPORT.md`. Historique : `WORKLOG.md`.

## Fait

- Jugement à l'aveugle d'it2, quatre juges Grok 4.7 (Sonnet indisponible). Moyennes de ce run : mh 4.6, baseline 4.44, upstream 4.38. Elles ne se comparent pas aux moyennes d'it1.
- it3, forme des nombres : 8/8. Le « 1960 » reste « 1960 ». Trois évaluations avaient disparu à la lecture.
- Profils de langue mis à jour avec les comptes réels. Statut `partial` partout.
- it4 : une évaluation doit atterrir sur une phrase du texte final. 6/6. Les trois évaluations d'it3 sont revenues. Pas de nouveau score global.
- Validation du dépôt : `validate.py` 7/7, 18 tests unitaires, `quick_validate` valide. Installation essayée dans un dossier temporaire. Second passage sans `--force` refusé. `--force` crée une sauvegarde. Pas d'installation dans `~/.claude/skills`.

## Limites qui restent, sans tâche ouverte

- Aucune relecture par un locuteur natif.
- Une seule occurrence pour ar, it, ko, nl, pl, ru et pt-PT.
- Un seul passage par item, donc pas de variance.
- Le corpus Wikipedia d'avant 2022 a renvoyé HTTP 429 le 2026-12-07. La limite n'a pas été contournée.
- it4 n'a pas été jugé à l'aveugle. La moyenne de référence reste celle d'it2.
