<div align="center">

# Foxi · فوكسي

**Un compagnon IA animé pour ChatGPT Work**

<img src="../../mudaqqiq-idle-preview.gif" alt="Repos" width="240">

[Télécharger le sprite V2](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · **Français** · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## À propos

Foxi est un petit renard animé et curieux pour ChatGPT Work. C’est un compagnon visuel, et non un modèle IA indépendant, une extension ou un moteur d’exécution de tâches.

| Caractéristique | Valeur |
| --- | --- |
| Version du sprite | V2 |
| Format | PNG transparent |
| Dimensions | 1536 × 2288 pixels |
| Taille du fichier | 3,117,916 octets (environ 2,97 Mio) |
| États d’animation | 9 |
| Directions du regard | 16 |

## Installation

### ChatGPT Work sur le web

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — Téléchargez le PNG original sans le redimensionner ni le convertir.
2. [ChatGPT](https://chatgpt.com/) — Ouvrez ChatGPT et connectez-vous.
3. Accédez aux paramètres indiqués ci-dessous. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. Dans la fenêtre d’importation, saisissez Foxi, la description facultative ci-dessous et choisissez le fichier sprite.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi est un renard animé et enjoué pour ChatGPT Work, créé par ABINADWAN, avec neuf états d’animation et seize directions du regard.
   - **Sprite sheet:** `foxi-v2.png`

5. Cliquez sur Upload, puis sélectionnez Foxi dans le sélecteur de mascottes.
6. Ouvrez une conversation Work compatible pour voir la mascotte.

> Compatibilité : la fenêtre observée durant le projet accepte les PNG ou WebP transparents de 1536 × 1872 (V1) ou 1536 × 2288 (V2), jusqu’à 20 Mio. Certaines versions de la documentation web officielle ne mentionnent que V1. Vérifiez que votre fenêtre accepte explicitement V2 ; sinon le fichier peut être refusé. Ne le redimensionnez pas arbitrairement. La disponibilité dépend du compte, de l’espace de travail et de l’interface. La réussite de l’installation n’a pas été vérifiée indépendamment ici.

Aucune extraction ZIP, programmation ni installation d’extension n’est nécessaire pour importer la mascotte.

### Application ChatGPT pour ordinateur

L’installation locale est recommandée sur ordinateur. Le mainteneur a confirmé le chargement local sous Windows ; les nouveaux scripts reprennent cette méthode. Le chargement dans l’application macOS n’a pas encore été testé. Téléchargez et vérifiez le script de votre système, ouvrez PowerShell ou Terminal dans le dossier de téléchargement et exécutez la commande correspondante. Redémarrez l’application, sélectionnez Foxi dans Settings → Pets si disponible, puis utilisez /pet. Aucune mascotte existante n’est écrasée. Les installations web et locales peuvent ne pas être synchronisées.

Foxi s’appelait auparavant Mudaqqiq. Le sprite principal s’appelle désormais `foxi-v2.png` ; l’identifiant local est conservé pour la compatibilité. Les installations existantes ne sont pas écrasées et peuvent conserver l’ancien nom affiché.

- [Installateur Windows](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [Installateur macOS](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[Installation détaillée et dépannage](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## Aperçus

| Mouvement | Repos |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="Mouvement" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="Repos" width="160"> |

- [Planche des images d’animation](../../mudaqqiq-contact-sheet.png)
- [Seize directions du regard](../../mudaqqiq-directions.png)
- [Images fixes](../../mudaqqiq-stills.png)
- [Planche V2 complète](../../foxi-v2.png)

## Fichiers du projet

Les sept archives originales ont été extraites dans des dossiers consultables ; les ZIP restent téléchargeables. Elles contiennent les ressources finales, les illustrations sources, les instructions de génération, les images, les aperçus et les rapports de validation.

| Partie | Fichiers extraits | Archive originale |
| --- | --- | --- |
| 1 | [Parcourir](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [Parcourir](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [Parcourir](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [Parcourir](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [Parcourir](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [Parcourir](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [Parcourir](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## Qualité et validation

[Rapport local de qualité](../../mudaqqiq-quality.json)

Le rapport indique une validation réussie, sans erreur, avec des avertissements sur les transitions du regard et la transparence. Le SHA-256 du sprite validé figure ci-dessous. Ce rapport ne garantit pas l’acceptation par tous les clients ChatGPT.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## Développement et validation

Exécutez ces contrôles en lecture seule depuis la racine du dépôt avec Python 3. Ils vérifient le PNG publié, son empreinte, les pixels alpha, les métadonnées de disposition et la correspondance des sept archives avec les copies extraites. Ils ne reproduisent pas le contrôle visuel historique et ne testent pas l’installation réelle.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[Architecture](../../ARCHITECTURE.md) · [Journal des modifications](../../CHANGELOG.md) · [Contribution](../../CONTRIBUTING.md) · [Accessibilité](../../ACCESSIBILITY.md) · [Sécurité](../../SECURITY.md) · [Liste de contrôle de publication](../../docs/release-checklist.md)

## Licence

Le logiciel original est sous MIT ; les illustrations originales sont sous CC BY 4.0 dans la mesure où le créateur peut les licencier. Consultez les informations de licence et d’attribution pour la portée et les exclusions concernant les tiers. [Licence et attribution](../../LICENSING.md).

## Dépannage

| Problème | Points à vérifier |
| --- | --- |
| Importation refusée | Prise en charge de V2, dimensions originales, PNG et limite de 20 Mio. |
| Option mascotte absente | Disponibilité de Pets et Work pour votre compte et espace. |
| Animation invisible | Ouvrez une conversation Work compatible ; sur ordinateur, réveillez la mascotte et vérifiez les réglages de réduction des animations. |
| Mauvais fichier | Téléchargez la planche originale plutôt qu’un GIF ou ZIP. |

## Crédits

Créé par [ABINADWAN](https://github.com/abinadwan).

Projet indépendant de mascotte personnalisée, non officiel et non affilié à OpenAI.

[Guide officiel des mascottes](https://learn.chatgpt.com/docs/pets) · [Signaler un problème](https://github.com/abinadwan/Foxi-pet/issues)
