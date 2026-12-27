# Fiktive Fallbeispiele

[Inhalt](README.md) · [Zurück](15-ethics-and-law.md) · [Weiter](17-faq-glossary.md)

[English](../en/16-case-studies.md) · [Deutsch](../de/16-case-studies.md) · [Tetun](../tet/16-case-studies.md)

Diese Übungsfälle sind erfunden, keine Beschreibungen realer Opfer.

## A – Gameserver verliert Verbindung
Spieler mehrerer Netze werden getrennt. Host-CPU normal, Provider-Edge zeigt überlasteten Pfad und Verlust. Der Koordinator eröffnet ein Ticket, bestätigt den Schutz für das Spielprotokoll und teilt Zeitdaten sowie Graphen privat. Nach Providermaßnahmen erholt sich der Dienst. Lehre: Normale CPU schließt Upstream-Überlastung nicht aus.

## B – Webanwendung wird langsam
Anfragen langsam, Fehler steigen, Leitung normal. DB-Pool erschöpft. Ein kürzliches Release hat eine Query verändert. Verantwortliche rollen das Release zurück und prüfen Cache sowie Abhängigkeitsgrenzen. Lehre: Ein serverseitiges Problem kann L7-DDoS ähneln; Alternativhypothese prüfen.

## C – Heimanschluss hat Latenz
Ein Haushalt meldet während des Spielens hohe Latenz. Die WAN-Leitung ist durch ein geplantes Cloud-Backup eines Familiengeräts ausgelastet. Genehmigtes Pausieren stellt den Dienst wieder her. Lehre: Client-, Router- und Provider-Beobachtungen vor Bewertung vergleichen.

## D – Mehrere Symptome
Ein Betrieb bemerkt ein Upstream-Mitigationsevent und erhöhte Loginfehler. Incident-Leitung koordiniert Netzrecovery und beauftragt separat eine Anmeldeanalyse. Logs werden gesichert; Nutzer erhalten sachliche Updates ohne Verdächtigungen. Lehre: Verfügbarkeit und Kontosicherheit parallel prüfen.

Für jeden Fall eine Hypothese, zwei stützende Beobachtungen, eine Alternativursache, den Verantwortlichen und ein Erholungskriterium notieren. Keine Täteridentitäten erfinden.

---

[Inhalt](README.md) · [Zurück](15-ethics-and-law.md) · [Weiter](17-faq-glossary.md)
