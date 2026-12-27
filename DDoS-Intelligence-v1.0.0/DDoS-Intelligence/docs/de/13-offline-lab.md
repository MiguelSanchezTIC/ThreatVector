# Offline-Labor zur Telemetrieanalyse

[Inhalt](README.md) · [Zurück](12-incident-response.md) · [Weiter](14-templates.md)

[English](../en/13-offline-lab.md) · [Deutsch](../de/13-offline-lab.md) · [Tetun](../tet/13-offline-lab.md)

Die Übung erzeugt **keinen Netzwerkverkehr**. Sie analysiert die synthetische Reihe in [examples/telemetry.csv](../../examples/telemetry.csv). Das Beispiel stellt einen fiktiven Dienst mit 1-Gbit/s-Anbindung dar. Die Zahlen sind erfunden, keine Angriffsprofile oder Messdaten.

## Ausführen
Im Repository-Hauptverzeichnis mit Python ab Version 3.10:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

Das Werkzeug prüft Zeitstempel, Einheiten, nichtnegative Werte und Prozentgrenzen. Es berechnet Leitungsauslastung und markiert mehrere unabhängige Symptome. Die Kennzeichnungen Netz- oder Anwendungsdruck beweisen keinen Angriff.

## Untersuchen
1. Frühe Zeilen mit der Baseline vergleichen: Welche Signale ändern sich zuerst?
2. Intervalle mit nahezu voller Leitung und höherem Verlust finden. Warum wäre die Host-Firewall hier zu spät?
3. Anwendungsdruck bei relativ normaler Leitung finden. Welche Origin-Metriken fehlen?
4. Wiederherstellung finden. Welche Belege braucht man vor Incident-Abschluss?

## Erwartete Interpretation
Die fiktive Reihe enthält Normalbetrieb, Netzdruck, Anwendungsdruck und Erholung. Vergleichbare Symptome können bei einem legitimen Ereignis oder Ausfall auftreten. Das Werkzeug dient der manuellen Triage, niemals automatisierten Sperrentscheidungen. Beispielschwellen vor Einsatz echter Daten durch genehmigte standortspezifische Werte ersetzen; Ausgaben vor Weitergabe anonymisieren.

---

[Inhalt](README.md) · [Zurück](12-incident-response.md) · [Weiter](14-templates.md)
