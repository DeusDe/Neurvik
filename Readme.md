# Python lernen mit einem eigenen Coding-Agenten

Ich entwickle in Python einen eigenen Coding-Agenten für das Terminal. Als Vorbild dient mir Claude Code. Dabei möchte ich verstehen, wie ein Sprachmodell Werkzeuge auswählt, Ergebnisse verarbeitet und mehrstufige Aufgaben löst. Für den Modellzugriff nutze ich meinen privaten LiteLLM-Proxy.

Der Lernerfolg hat Vorrang vor Entwicklungsgeschwindigkeit und Funktionsumfang.

## 1. Nutzung von KI

Ich schreibe den gesamten Code selbst, einschließlich der Tests. Das gilt auch für Fehlerbehebungen und Refactorings. KI-basierte Codevervollständigung bleibt deaktiviert.

KI darf mich als Mentor und Reviewer unterstützen. Sie darf

- Konzepte erklären und auf passende Dokumentation verweisen,
- Architektur, Projektstruktur und mögliche Erweiterungen mit mir besprechen,
- Issues formulieren und strukturieren,
- meinen Code prüfen und Verbesserungspotenzial erklären,
- bei der Fehlersuche mit gezielten Fragen und Hinweisen helfen,
- Dokumentation erstellen und überarbeiten.

Die KI darf weder Code generieren oder ändern noch vollständige Implementierungslösungen vorgeben. Diese Grenze gilt auch für Antworten im Chat.

## 2. KI-Unterstützung dokumentieren

Für jede zusammenhängende Fragestellung mit KI-Unterstützung lege ich ein eigenes Issue mit dem Label `KI` an. Darin halte ich die Frage, die erhaltene Unterstützung und meine Erkenntnisse fest. Zugehörige Entwicklungsissues und das KI-Issue verlinke ich gegenseitig.

Solange es keinen Issue-Tracker gibt, speichere ich die Issues als Markdown-Dateien im Ordner [issues](issues/). Das Anlegen und Pflegen eines KI-Issues gehört zur jeweiligen Unterstützung und erfordert kein weiteres Issue.

## 3. Eigenständiges Lernen

Ich analysiere Probleme zuerst selbst und nutze bevorzugt die offizielle Dokumentation. Ich möchte meinen Code erklären und begründen können, warum ich eine Bibliothek einsetze und wie sie funktioniert. Neue Erkenntnisse und offene Fragen halte ich im [Lerntagebuch](LEARNING.md) fest.

## 4. Entwicklung und Qualität

Für jede größere Funktion erstelle ich ein Issue mit überprüfbaren Akzeptanzkriterien. Ich entwickle in kleinen Schritten und teste jede neue Funktion selbst. Bei wichtigen Architekturentscheidungen dokumentiere ich die Alternativen und meine Gründe für die gewählte Lösung.

## 5. Lernziele

- Python-Sprachkonzepte, Typisierung und asynchrone Programmierung
- Softwarearchitektur und Entwurfsmuster
- API-Kommunikation und Tool Calling
- Kontextverwaltung und Koordination von KI-Agenten
- MCP und die Anbindung externer Werkzeuge
- Tests, Qualitätssicherung und Berechtigungen

## 6. Rolle der KI

Die KI hilft mir, den nächsten Lösungsschritt selbst zu finden. Bei einem Fehler kann sie beispielsweise fragen, welche Eingabe den Fehler auslöst und wie ich meine Vermutung überprüfen könnte. Die konkreten Arbeitsregeln stehen in [AGENTS.md](AGENTS.md).
