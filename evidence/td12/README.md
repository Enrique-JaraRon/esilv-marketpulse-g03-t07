# TD12 — Integration + Release

**Contribution — Mathis2103**

J’ai ajouté le dashboard Dash à partir du snapshot partagé `build_market_snapshot()`, déclaré les dépendances dans `requirements.txt` et documenté les commandes de lancement dans le README principal.

J’ai vérifié le terminal et le dashboard sur `main` après la fusion de la PR #10. J’ai reproduit le lancement dans un nouveau clone avec un environnement Python virtuel.

**Configuration validée**

- Fournisseur : Bloomberg, mode `APPROVED_SAMPLE`
- Instrument : AAPL
- Benchmark : SP500
- Période : un mois, fréquence quotidienne, 21 séances alignées
- Rendements : AAPL +6,48 %, SP500 +2,15 %, écart +4,33 points

**Preuves**

1. [Résultat dans le terminal](01_final_market_data.png)
2. [Dashboard et comparaison en base 100](02_dash_dashboard.png)
3. [Fusion de la PR d’intégration](03_final_pull_request.png)
4. [Exécution depuis un clone propre](04_reproducible_run.png)

La PR #10 a été fusionnée après mes tests. La relecture par un autre membre de l’équipe reste à faire.