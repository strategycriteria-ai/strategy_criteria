# Strategy Is Criteria

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

Strategy Is Criteria est une compétence pour agents IA qui vous aide à décider quoi faire et quels faits vérifier. L’agent choisit la méthode d’analyse. Après avoir [configuré votre agent](#agents-compatibles), collez cette question dans une nouvelle conversation.

**Choisissez un seul outil.**

- [Claude](docs/installation.md#claude-hosted)
- [Cursor](docs/installation.md#cursor)
- [ChatGPT](docs/installation.md#chatgpt)

**Question à copier (cas fictif)**

```text
Utilise Strategy Is Criteria.
Dois-je signer le bail de mon
deuxième café ? Je ne signerai que
si les 90 cafés prévus par jour
suffisent à couvrir mes frais.

Ouverture : 25 jours par mois.
Frais fixes : 6 000 000 KRW par mois.
Prix du café : 5 000 KRW.
Ingrédients et emballage par café :
2 000 ou 2 500 KRW. Le fournisseur
confirmera son prix d’ici vendredi.
Réponds brièvement dès maintenant.
```

**Exemple de réponse · Attendez le devis avant de signer.**

| Coût par tasse | Minimum par jour | À 90 tasses |
|---|---:|---:|
| 2 000 KRW | 80 | +10 tasses |
| 2 500 KRW | 96 | −6 tasses |

**Vendredi**, demandez le devis au fournisseur. S’il confirme un coût de 2 000 KRW par tasse, vous pourrez à nouveau envisager de signer.

[Installation et agents compatibles](#agents-compatibles) · [Essayer l’exemple](#démarrage-rapide) · [Autres exemples](#autres-exemples) · [Le livre](#le-livre)

Les guides et les documents de référence cités sur cette page sont en anglais.

## Avant de commencer

Suivez les [instructions pour votre agent](#agents-compatibles), puis précisez la décision à prendre, l’échéance et les faits que vous avez pu vérifier.

## Comment l’agent choisit-il sa méthode ?

L’agent cherche d’abord **ce qui pourrait changer votre décision**. Parmi les 100 cadres d’analyse, il retient ceux qui répondent à la question avec les données disponibles. Il écarte ceux qui feraient double emploi.

![L’arbre des hypothèses permet de vérifier si un partenaire peut démarrer à temps. Il faut un engagement à démarrer sous 28 jours. A a besoin de 45 jours et B en prévoit 30. Mieux vaut reporter l’essai.](docs/images/framework-choice.fr.svg)

**Pourquoi un arbre d’hypothèses ?** Savoir quel partenaire est le plus rapide ne suffit pas. Il faut vérifier si l’un des deux peut démarrer à temps.

Ces trois méthodes sont des exemples, pas des étapes obligatoires. L’agent en utilise au plus trois par réponse. Il signale les faits ou les critères manquants avant de noter les options.

## Démarrage rapide

Ouvrez une nouvelle conversation et essayez ce cas fictif. Dans Codex, commencez par `$strategy-is-criteria`.

> Utilise Strategy Is Criteria. Quatre acheteurs ont signé une lettre d’intention. Aucun ne s’est engagé à payer. Nous avons six semaines pour tester un nouveau marché et il nous faut un partenaire pour y vendre notre produit. Faut-il le lancer maintenant ? Réponds avec ce qu’on sait.

![30 juin. Quatre lettres d’intention et aucun engagement de paiement. Reportez le lancement et demandez au partenaire de confirmer quand il pourrait démarrer un essai à petite échelle.](docs/images/decision-flow.fr.svg)

La phrase « Réponds avec ce qu’on sait » vous permet d’obtenir un avis provisoire. Sans cette précision, l’agent peut d’abord vous poser des questions.

## De la question à la décision

Deux semaines plus tard, envoyez ce message dans la même conversation.

> Point du 14 juillet. Deux acheteurs se sont retirés. Il faut qu’un partenaire confirme qu’il peut démarrer dans les 28 prochains jours. Le partenaire A a besoin de 45 jours. Le partenaire B estime qu’il lui en faudra 30. Faut-il toujours lancer l’essai ? Réponds dès maintenant.

![Il faut reporter l’essai. Le partenaire A dépasserait le délai de 17 jours. Même si le partenaire B tient le délai annoncé, il commencerait 2 jours trop tard.](docs/images/harborlight.fr.svg)

Revenez sur cette décision uniquement si un partenaire confirme qu’il peut démarrer à temps. [Lire le cas complet de Harborlight](docs/use-case-market-entry.md).

## Comment utiliser l’outil

Si vous avez de nouvelles informations, ajoutez-les à la conversation et demandez si elles changent la recommandation. Pour présenter la même réponse autrement, demandez simplement un changement de format. Les chiffres, les sources et le classement des options restent les mêmes.

## Choisir entre un rapport écrit et un diaporama

Si vous ne précisez pas le format, l’agent vous pose la question une seule fois, sauf si vous ajoutez « Réponds dès maintenant ». Dans ce cas, vous recevez directement un rapport d’une page.

- **Rapport.** « Faut-il ouvrir un deuxième magasin ce trimestre ? Réponds dès maintenant sous forme de rapport écrit. Précise ce qui pourrait changer ta recommandation et ce qu’il faut vérifier en premier. »
- **Diaporama.** « Prépare un diaporama pour expliquer à l’équipe s’il vaut la peine d’ouvrir un deuxième magasin ce trimestre. »
- **Changement de format.** « Transforme le rapport précédent en diaporama. Garde la même recommandation et les conditions dont elle dépend. »

Pour un diaporama, l’agent propose d’abord les titres de 5 à 7 diapositives et attend votre accord. Si vous ajoutez « Réponds dès maintenant », il rédige toutes les diapositives en une seule réponse. Vous pouvez obtenir un fichier `.pptx` uniquement si votre application permet d’en créer un.

L’agent peut recommander d’**aller de l’avant**, d’**attendre** ou de **renoncer**. Le rapport et la première diapositive portent le même verdict. Le manque de données ne justifie pas à lui seul un refus, ni un titre qui dit de ne pas ouvrir. Si une seule vérification suffit pour trancher, l’agent s’en tient à celle-ci.

**Deuxième magasin · Même recommandation dans le rapport et sur la première diapositive**

> **Attendre.** Décidez après avoir vérifié le nombre de commandes payées par jour et le montant des charges fixes mensuelles.
>
> Commandes payées par jour : `[À vérifier]`. Charges fixes mensuelles : `[À vérifier]`.
>
> **Prochaine étape.** Demandez au propriétaire un devis qui distingue le loyer des charges fixes mensuelles. Échéance : [À vérifier].

[Détail des formats](references/output-formats.md)

## Autres exemples

Ces trois cas sont fictifs. Cliquez sur la question qui vous intéresse. Pour le café, reprenez la conversation du [premier exemple](#strategy-is-criteria).

<details>
<summary>Avant d’investir : le chiffre d’affaires a augmenté de 20 %. Qu’en est-il si on exclut le premier client ?</summary>

> Utilise Strategy Is Criteria. Avant d’investir dans la Société X, je veux comparer ses rapports annuels de 2024 et 2025. Son chiffre d’affaires consolidé est passé de 100 à 120 milliards de KRW. Les ventes à son principal client, le même les deux années, sont passées de 20 à 40 milliards. Je ne poursuivrai l’analyse que si les ventes aux autres clients ont progressé. Est-ce le cas ? Pour chaque rapport, cite la date de dépôt et le tableau correspondant si tu les trouves. Signale ce qui manque sans inventer de références.

**Exemple de réponse**

**Non. Les ventes aux autres clients sont restées à 80 milliards de KRW.** Les 20 milliards de hausse proviennent du seul client principal. D’après votre critère, l’analyse s’arrête là. Sans les rapports, je ne peux vérifier ni les dates ni les tableaux.

| Ventes (milliards de KRW) | 2024 | 2025 | Écart |
|---|---:|---:|---:|
| Total | 100 | 120 | +20 |
| Premier client | 20 | 40 | +20 |
| Autres clients | 80 | 80 | 0 |

**Méthode.** L’arbre des enjeux (F089) distingue les ventes au client principal de celles aux autres clients. On voit ainsi d’où vient la croissance.

**À vérifier.** Consultez la note sur les principaux clients dans chaque rapport pour confirmer qu’il s’agit du même client et que les ventes sont comptabilisées de la même façon.

**Vous n’avez pas encore les chiffres ?** Joignez les deux rapports annuels publics ou les liens correspondants et posez cette question :

> Relève le chiffre d’affaires consolidé et les ventes au principal client dans les deux rapports annuels de [société]. Compare les chiffres d’une année à l’autre. Si rien ne permet de confirmer qu’il s’agit du même client, indique ce qui manque pour le vérifier.

</details>

<details>
<summary>Deuxième café : que change le devis reçu vendredi ?</summary>

> Le fournisseur m’a confirmé vendredi que les ingrédients et l’emballage coûtent 2 500 KRW par tasse. Le reste ne change pas. Si je vends 90 cafés par jour, combien me manquera-t-il par mois pour couvrir mes frais ? Réponds maintenant.

**Il vous manquera 375 000 KRW par mois.** Il reste 2 500 KRW par tasse. À 90 cafés par jour pendant 25 jours, cela représente 5 625 000 KRW pour couvrir 6 000 000 KRW de frais fixes.

**Méthode.** Avec le prix confirmé, le seuil de rentabilité (F077) est de 96 cafés par jour. Il manque donc 6 cafés × 2 500 KRW × 25 jours, soit 375 000 KRW par mois.

</details>

<details>
<summary>Quel fournisseur choisir si le moins cher livre trop tard ?</summary>

> Utilise Strategy Is Criteria. Nous avons deux offres fermes pour une commande identique. La livraison doit impérativement avoir lieu sous 10 jours calendaires. Parmi les offres qui respectent ce délai, retiens le prix total le plus bas. A propose 9 millions de KRW et livre en 14 jours. B propose 10 millions de KRW et livre en 8 jours. Qui choisir ?

**Exemple de réponse**

**Choisissez B.** C’est le seul fournisseur qui respecte le délai. A coûte un million de KRW de moins et livrerait avec 4 jours de retard.

**Méthode.** La matrice de décision (F097) applique les mêmes critères aux deux offres. On écarte d’abord celles qui dépassent le délai, puis on compare les prix totaux.

**À vérifier.** Ne réexaminez l’offre du fournisseur A que s’il confirme une livraison sous 10 jours calendaires au même prix de 9 millions de KRW.

</details>

## Agents compatibles

[Téléchargez le ZIP](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip) sans vous connecter à GitHub. Décompressez-le et renommez le dossier `strategy_criteria-main` en `strategy-is-criteria`.

**Choisissez un seul outil**

- [Claude](docs/installation.md#claude-hosted) · Recompressez le dossier au format ZIP, puis importez l’archive via **Plugins → Add → Upload plugin**.
- [Cursor](docs/installation.md#cursor) · Placez le dossier `strategy-is-criteria` dans `.cursor/skills/` à la racine de votre projet.
- [ChatGPT](docs/installation.md#chatgpt) · Si l’option est activée, sélectionnez **Plugins → Skills → Add → Upload**.

**Vous utilisez Grok Bot ou Muse (Meta) ?** Rien à installer sur votre appareil. Joignez `strategy-is-criteria.txt` à la conversation. Si vous n’avez que le ZIP, décompressez-le et [préparez la pièce jointe](docs/installation.md#chat-file) à partir du dossier obtenu.

> Utilise la méthode Strategy Is Criteria décrite dans le fichier joint pour répondre à cette question : [votre question]. Si tu n’arrives pas à lire le cadre d’analyse dont tu as besoin, dis-moi ce qui manque.

**Vous avez déjà le ZIP ?** Consultez le [guide d’installation à partir du ZIP](docs/installation.md#install-from-a-zip), puis suivez les [instructions propres à votre agent](docs/installation.md#platform-setup).

<details>
<summary>Installation avec Git sous macOS ou Linux</summary>

Exécutez ces commandes une seule fois. Sous Windows, suivez les [instructions pour PowerShell](docs/installation.md#shared-checkout).

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

</details>

**Gardez les informations sensibles hors de la conversation.** Anonymisez les données personnelles et donnez des fourchettes pour les montants confidentiels. Écartez les secrets d’affaires, les données financières non publiées et le texte des contrats.

| Agent | [Comment démarrer](docs/installation.md) |
|---|---|
| Claude Code | [`/strategy-is-criteria`](docs/installation.md#claude-code) |
| Claude hosted | Activez [l’outil importé](docs/installation.md#claude-hosted), puis posez votre question. |
| ChatGPT | [Importez la compétence](docs/installation.md#chatgpt) si votre espace de travail le permet. |
| Codex | [`$strategy-is-criteria`](docs/installation.md#codex) |
| Cursor | Demandez à l’agent d’utiliser [`strategy-is-criteria`](docs/installation.md#cursor). |
| Gemini CLI | Lancez [`/skills list`](docs/installation.md#gemini-cli), puis demandez l’outil par son nom. |
| OpenClaw | [`/skill strategy-is-criteria`](docs/installation.md#openclaw) |
| OpenCode | Demandez à l’agent d’utiliser [`strategy-is-criteria`](docs/installation.md#opencode). |
| Hermes Agent | [`/strategy-is-criteria`](docs/installation.md#hermes-agent) |
| Grok Bot | [Joignez le fichier à la conversation](docs/installation.md#grok-bot). Une fois la méthode testée, vous pouvez l’enregistrer comme compétence privée sous le nom `strategy-is-criteria`. |
| Muse | [Joignez le fichier à la conversation](docs/installation.md#muse) et posez votre question. Aucune installation dans Muse n’est nécessaire. |

OpenClaw · `openclaw skills check` · [Configurer `OPENCLAW_STATE_DIR`](docs/installation.md#openclaw)

## Le livre

Dans *CRITERIA: 비즈니스 판단의 기준* (« Les critères de décision en entreprise »), Joonmo Park et Eungang Choi présentent les 100 méthodes d’analyse qu’utilise Strategy Is Criteria. Vous pouvez utiliser l’outil sans acheter le livre.

Dans l’[exemple du café](#strategy-is-criteria), l’une de ces méthodes, le calcul du seuil de rentabilité, permet de savoir si vendre 90 tasses par jour suffit. À 2 000 KRW de coût variable par tasse, vous couvrez vos frais dès 80 tasses par jour. Si ce coût passe à 2 500 KRW, il faut en vendre 96. Les 90 tasses prévues ne suffisent plus.

## Six étapes de décision et six domaines d’analyse

Vous pouvez vous concentrer sur une seule étape, par exemple comparer deux fournisseurs, ou examiner la décision de bout en bout au fil de plusieurs échanges. Pour reprendre le travail plus tard, demandez un résumé de la décision, le `strategy_state`, et joignez-le à votre prochain message avec les nouveaux éléments.

<details>
<summary>Comment l’agent utilise les 100 cadres d’analyse</summary>

L’analyse complète suit six étapes. L’agent formule la question, examine les faits et identifie les contraintes. Il compare ensuite les options, vérifie les chiffres et précise les conditions à remplir pour obtenir le feu vert.

Les [100 cadres d’analyse](references/tool-index.md) sont répartis en six domaines. Une fiche présente chaque méthode en bref. L’agent peut utiliser jusqu’à trois fiches par réponse.

| Domaine | Fiches |
|---|---|
| Environnement externe et secteur d’activité | [F001–F015](references/domain-1-external-industry.md) |
| Clients et marchés | [F016–F035](references/domain-2-customer-market.md) |
| Capacités et opérations | [F036–F055](references/domain-3-capability-operations.md) |
| Organisation et changement | [F056–F070](references/domain-4-organization-change.md) |
| Finance et investissement | [F071–F085](references/domain-5-finance-investment.md) |
| Résolution de problèmes et prise de décision | [F086–F100](references/domain-6-problem-decision.md) |

</details>

## Pour aller plus loin

- [Comment l’agent traite les informations incomplètes](references/lay-path.md) · [Instructions détaillées](SKILL.md)
- [Maintenance et tests](docs/maintaining.md)

<details>
<summary>Source, crédits et extrait original de l’exemple</summary>

Les cadres d’analyse proviennent de `criteria-business-judgment-frameworks-100-v2.55.pdf`. Le PDF ne figure pas dans le dépôt.

- Page count: 288
- `PDF viewer page = printed footer + 2`
- SHA-256 `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`

L’évaluation s’appuie sur des profils fictifs issus des jeux de données [Nemotron-Personas-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea) et [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA) de NVIDIA, sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Le dépôt ne contient pas ces données.

Ces deux phrases reprennent la formulation anglaise du premier bilan de Harborlight.

```text
Preferred: bounded pilot within the approved limit.
Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.
```

</details>

## Licence

Copyright (c) 2026 Joonmo Park, Eungang Choi

La licence [MIT](LICENSE) couvre les fichiers d’origine de la compétence, les guides des cadres d’analyse, le code, la documentation et les schémas du projet. Vous pouvez les utiliser à des fins commerciales, les modifier, les redistribuer et les vendre. Toute copie ou partie substantielle doit conserver la mention du droit d’auteur et l’avis d’autorisation.

La licence MIT ne couvre pas le livre, y compris le manuscrit, le PDF, la couverture et la mise en page. Tous les droits sur le livre sont réservés. [Droits sur le livre et crédits des tiers](NOTICE).
