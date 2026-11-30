<div align="center">

# Foxi · فوكسي

**Ein animierter KI-Begleiter für ChatGPT Work**

<img src="../../mudaqqiq-idle-preview.gif" alt="Ruhezustand" width="240">

[V2-Sprite herunterladen](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · [Français](./README.fr.md) · **Deutsch** · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## Über das Projekt

Foxi ist ein neugieriger kleiner animierter Fuchs für ChatGPT Work. Er ist ein visueller Begleiter, kein eigenständiges KI-Modell, Plugin oder System zur Aufgabenausführung.

| Spezifikation | Wert |
| --- | --- |
| Sprite-Version | V2 |
| Format | Transparentes PNG |
| Abmessungen | 1536 × 2288 Pixel |
| Dateigröße | 3,117,916 Byte (ca. 2,97 MiB) |
| Animationszustände | 9 |
| Blickrichtungen | 16 |

## Installation

### ChatGPT Work im Web

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — Lade das Original-PNG herunter, ohne es zu skalieren oder zu konvertieren.
2. [ChatGPT](https://chatgpt.com/) — Öffne ChatGPT und melde dich an.
3. Öffne die unten angegebenen Einstellungen. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. Gib im Upload-Dialog Foxi als Namen und die optionale Beschreibung unten ein und wähle die Sprite-Datei.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi ist ein verspielter animierter Fuchs für ChatGPT Work von ABINADWAN, mit neun Animationszuständen und sechzehn Blickrichtungen.
   - **Sprite sheet:** `foxi-v2.png`

5. Klicke auf Upload und wähle Foxi in der Haustierauswahl.
6. Öffne einen unterstützten Work-Chat, um das Haustier zu sehen.

> Kompatibilität: Der während des Projekts beobachtete Upload-Dialog akzeptiert transparente PNG- oder WebP-Dateien mit 1536 × 1872 (V1) oder 1536 × 2288 (V2) bis 20 MiB. Einige Versionen der offiziellen Web-Dokumentation nennen nur V1. Prüfe, ob dein Dialog ausdrücklich V2 unterstützt; andernfalls kann die Datei abgelehnt werden. Skaliere sie nicht beliebig. Die Verfügbarkeit hängt von Konto, Arbeitsbereich und Oberfläche ab. Eine erfolgreiche Installation wurde hier nicht unabhängig getestet.

Zum Hochladen sind weder ZIP-Entpacken noch Programmierung oder Plug-in-Installation erforderlich.

### ChatGPT-Desktop-App

Für den Desktop wird die lokale Installation empfohlen. Der Maintainer hat das lokale Laden unter Windows bestätigt; die neuen Installer verwenden dieses Verfahren. Das Laden in der macOS-App wurde noch nicht getestet. Lade das Skript für dein System herunter, prüfe es, öffne PowerShell oder Terminal im Downloadordner und führe den passenden Befehl aus. Starte die App neu, wähle Foxi unter Settings → Pets (falls verfügbar) und nutze /pet. Bestehende Haustiere werden nicht überschrieben. Web- und Desktop-Installationen werden möglicherweise nicht synchronisiert.

Foxi hieß früher Mudaqqiq. Der Hauptsprite heißt jetzt `foxi-v2.png`; die lokale Pet-ID bleibt aus Kompatibilitätsgründen erhalten. Bestehende Installationen werden nicht überschrieben und können den früheren Anzeigenamen behalten.

- [Windows-Installer](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [macOS-Installer](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[Detaillierte Installation und Fehlerbehebung](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## Vorschau

| Bewegung | Ruhezustand |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="Bewegung" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="Ruhezustand" width="160"> |

- [Übersicht der Animationsbilder](../../mudaqqiq-contact-sheet.png)
- [Sechzehn Blickrichtungen](../../mudaqqiq-directions.png)
- [Standbilder](../../mudaqqiq-stills.png)
- [Vollständiges V2-Sprite-Sheet](../../foxi-v2.png)

## Projektdateien

Die sieben Originalarchive wurden in durchsuchbare Ordner entpackt; die ZIP-Dateien bleiben zum Download verfügbar. Sie enthalten fertige Assets, Quellgrafiken, Generierungsanweisungen, Einzelbilder, Vorschauen und Validierungsberichte.

| Teil | Extrahierte Dateien | Originalarchiv |
| --- | --- | --- |
| 1 | [Ansehen](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [Ansehen](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [Ansehen](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [Ansehen](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [Ansehen](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [Ansehen](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [Ansehen](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## Qualität und Validierung

[Lokaler Qualitätsbericht](../../mudaqqiq-quality.json)

Der Bericht dokumentiert eine erfolgreiche Validierung ohne Fehler und mit Warnungen zu Blickrichtungsübergängen und Transparenz. Der SHA-256 des geprüften Sprites steht unten. Der Bericht garantiert nicht die Akzeptanz durch alle ChatGPT-Clients.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## Entwicklung und Validierung

Führe die folgenden schreibgeschützten Prüfungen mit Python 3 im Repository-Stammverzeichnis aus. Sie prüfen das veröffentlichte PNG, Prüfsumme, Alpha-Pixel, Layout-Metadaten und die Übereinstimmung der sieben Archive mit den extrahierten Kopien. Sie wiederholen weder die historische visuelle Qualitätsprüfung noch testen sie die tatsächliche Installation.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[Architektur](../../ARCHITECTURE.md) · [Änderungsprotokoll](../../CHANGELOG.md) · [Mitwirken](../../CONTRIBUTING.md) · [Barrierefreiheit](../../ACCESSIBILITY.md) · [Sicherheit](../../SECURITY.md) · [Release-Checkliste](../../docs/release-checklist.md)

## Lizenz

Originalsoftware steht unter MIT, Originalgrafiken unter CC BY 4.0, soweit der Urheber zur Lizenzierung berechtigt ist. Details zum Geltungsbereich, zur Namensnennung und zu Ausnahmen für Drittmaterial finden sich in den Lizenzhinweisen. [Lizenz und Namensnennung](../../LICENSING.md).

## Fehlerbehebung

| Problem | Prüfen |
| --- | --- |
| Upload abgelehnt | V2-Unterstützung, Originalabmessungen, PNG-Format und 20-MiB-Grenze. |
| Haustieroption fehlt | Verfügbarkeit von Pets und Work für Konto und Arbeitsbereich. |
| Animation nicht sichtbar | Unterstützten Work-Chat öffnen; in der Desktop-App Haustier wecken und Einstellungen für reduzierte Bewegung prüfen. |
| Falsche Datei | Original-Sprite-Sheet statt GIF oder ZIP herunterladen. |

## Mitwirkende

Erstellt von [ABINADWAN](https://github.com/abinadwan).

Unabhängiges Projekt für ein benutzerdefiniertes Haustier; kein offizielles OpenAI-Produkt.

[Offizieller Haustier-Leitfaden](https://learn.chatgpt.com/docs/pets) · [Problem melden](https://github.com/abinadwan/Foxi-pet/issues)
