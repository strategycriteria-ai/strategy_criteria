# <a name="strategy-is-criteria"></a>![Strategy Is Criteria](docs/images/logo.svg)

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

À partir d’une question métier et de vos chiffres, Strategy Is Criteria prépare **un rapport d’une page pour votre responsable** ou **un PowerPoint (PPT) de 5 diapositives pour la direction**. Vous n’avez pas à choisir la méthode d’analyse.

![La même décision sur le budget publicitaire présentée dans un rapport d’une page et un diaporama de cinq pages. Les deux recommandent de vérifier les 10 paiements en attente avant toute hausse.](docs/images/report-or-slides.fr.svg)

**Exemple fictif d’une équipe marketing.** [Configurez votre agent](#agents-compatibles), puis collez cette question dans une nouvelle conversation.

```text
Utilise Strategy Is Criteria.
Notre équipe marketing doit-elle
augmenter le budget publicitaire
du mois prochain ?

Dépense à ce jour : 3 000 000 KRW.
On n’augmente le budget que si
le coût par nouveau client payant
ne dépasse pas 50 000 KRW.
La campagne a généré 50 premiers
paiements confirmés. On doit en
vérifier 10 autres d’ici vendredi
dans les relevés de paiement.

Rédige dès maintenant un rapport
d’une page pour mon responsable.
```

**Extrait du rapport**

![Le rapport compare le coût par nouveau client payant : 60 000 KRW pour 50 clients et 50 000 KRW pour 60.](docs/images/outputs/report.fr.png)

<details>
<summary>Lire le texte du rapport</summary>

> **Attendre de connaître le nombre exact de nouveaux clients payants avant de décider**

Avec 50 clients confirmés, le coût par client atteint 3 000 000 ÷ 50 = **60 000 KRW**. Pour respecter le plafond, il faut confirmer les 10 autres paiements : 3 000 000 ÷ 60 = **50 000 KRW**.

**Prochaine étape :** vérifier les 10 achats dans les relevés de paiement d’ici vendredi.

</details>

**PowerPoint pour la direction, diapositive 4 sur 5**

Si vous avez déjà le rapport, poursuivez dans la même conversation :

```text
Transforme ce rapport en 5 diapositives
pour la direction. Garde les chiffres
et la conclusion. Montre-moi d’abord
les titres.
```

![Avec 9 nouveaux clients de plus, le coût par client atteint environ 50 847 KRW. Il faut en confirmer 10 pour respecter le plafond de 50 000 KRW.](docs/images/outputs/slide-4.fr.png)

<details>
<summary>Voir les cinq titres</summary>

1. **Attendre de connaître le nombre exact de nouveaux clients payants avant de décider**
2. Le coût par nouveau client payant ne doit pas dépasser 50 000 KRW
3. Avec 50 clients confirmés, le coût atteint 60 000 KRW par client
4. Un seul deuxième achat suffit à dépasser le plafond
5. Les 10 achats sont à vérifier dans les relevés de paiement d’ici vendredi

</details>

Vous voulez seulement le PowerPoint ? Terminez la première demande par « Rédige dès maintenant les 5 diapositives complètes pour la direction. »

Par défaut, l’agent propose un plan de 5 à 7 diapositives. Une fois le plan validé, il rédige les titres et les points clés, puis indique les sources. Vous recevez un fichier `.pptx` si l’outil permet de le créer, sinon le texte des diapositives. La mise en page dépend de l’outil.

[Installation et agents compatibles](#agents-compatibles) · [Essayer l’exemple](#démarrage-rapide) · [Autres exemples](#autres-exemples) · [Le livre](#le-livre)

Les guides et les documents de référence cités sur cette page sont en anglais.

## Avant de commencer

Suivez les [instructions pour votre agent](#agents-compatibles), puis précisez la décision à prendre, l’échéance et les faits que vous avez pu vérifier.

**Pour demander un accord**, précisez qui va lire la note et distinguez les impératifs des préférences. « Rédige trois lignes pour la responsable des achats. Parmi les fournisseurs qui peuvent livrer sous 10 jours calendaires, choisis le moins cher, livraison comprise. » Donnez les deux devis et les délais, en distinguant les engagements fermes des estimations.

**Si la recommandation manque de justification**, demandez dans la même conversation : « Pourquoi avoir écarté l’offre la moins chère ? Qu’est-ce qui permettrait de la retenir à nouveau ? Indique un document à vérifier. »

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

![Un rapport d’une page et une diapositive reprennent le même graphique et le même seuil de décision.](docs/images/report-and-slides.webp)

Si vous ne précisez pas le format, l’agent vous pose la question une seule fois. Avec « Réponds dès maintenant » sans autre précision, vous obtenez un rapport d’une page. Pour passer au diaporama, demandez : « Transforme le rapport en diapositives en gardant les chiffres, les sources et la recommandation. »

L’agent peut recommander d’**aller de l’avant**, d’**attendre** ou de **renoncer**. Il signale les chiffres incertains par `[À vérifier]`. Le manque de données ne justifie pas à lui seul un refus.

[Détail des formats](references/output-formats.md)

## Autres exemples

Ces trois cas sont fictifs. Cliquez sur la question qui vous intéresse.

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
<summary>À 90 cafés par jour, combien me manquera-t-il chaque mois pour couvrir mes frais ?</summary>

> Je compte ouvrir un deuxième café et vendre 90 tasses par jour, 25 jours par mois. Chaque tasse se vend 5 000 KRW. Le fournisseur confirme que les ingrédients et l’emballage coûtent 2 500 KRW par tasse. Mes charges fixes s’élèvent à 6 000 000 KRW par mois. Combien me manquera-t-il chaque mois pour couvrir mes frais ? Réponds maintenant.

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

Dans l’[exemple de la campagne](#strategy-is-criteria), combien de clients doivent effectuer un premier achat pour respecter le plafond de dépenses ? Il en faut 60. On en a confirmé 50. Si un seul des 10 autres achats n’est pas un premier achat, le coût dépasse le plafond.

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
