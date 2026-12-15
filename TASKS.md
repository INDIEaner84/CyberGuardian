# CyberGuardian – priorisierter Aufgabenkatalog

Stand: 15.12.2026. Im Repository gab es zuvor keinen separaten Aufgabenkatalog; zum Zeitpunkt der Aufnahme waren keine offenen GitHub-Issues vorhanden. Dieser Katalog beschreibt **nachprüfbare Arbeiten**, nicht automatisch gestartete Security-Tools. Status: ✅ umgesetzt · ◐ teilweise · ⏳ offen · ⛔ externe Voraussetzung.

| ID | Priorität | Status | Aufgabe und Abnahmekriterium |
| --- | --- | --- | --- |
| CG-01 | P0 | ✅ | VM-Tests nur per Opt-in und festem Ziel: `core/vm_lab.py`, `lab/`; Gastmeldungen sind von simulierten Honeypot-Signalen getrennt. Integrationstest ohne echten QEMU-Boot in `tests/test_vm_lab.py`. |
| CG-02 | P0 | ✅ | VM-Test-POST erfordert Same-Origin und einen gesonderten Operator-Schlüssel (32–128 Zeichen); ohne gültigen Schlüssel kein Request an den Gast. Kein Schlüssel im Control Plane oder Tool-Run. HTTP-Test in `tests/test_server_vm_lab.py`. |
| CG-03 | P1 | ✅ | VM-Sensor im Tool Atlas mit **nur lesbarer Statusaktion**; keine Szenarien im Atlas startbar. `tests/test_tool_catalog.py`. |
| CG-04 | P1 | ✅ | Lokaler Evidenz-Finder und CSV-Export im VM-Lab; simulierte und beobachtete Ereignisse sind unterscheidbar. Kein externer OSINT-Aufruf. |
| CG-13 | P1 | ✅ | Standardbibliotheks-/HTTP-Tests und JavaScript-Syntaxprüfung laufen in `.github/workflows/tests.yml` ohne externe Security-API oder Gast-Image; `.github/workflows/audit-deps.yml` führt read-only `pip-audit` auf PRs, Main-Pushes und wöchentlich aus. GitHub Actions sind auf Commit-SHAs fixiert; die KI-basierten Schreib-Workflows wurden entfernt, damit untrusted PR-Inhalte nicht mit Secrets oder write-scoped Tokens verarbeitet werden. |
| CG-14 | P0 | ⛔ | Rechteinhaber legt eine Top-Level-Lizenz für CyberGuardian fest. Bis dahin keine Übernahme/Weiterverteilung von CyberGuardian-Quellcode in MUSCAL; Drittanbieter-Lizenzen pfad- und distributionsgenau prüfen. |
| CG-15 | P0 | ⛔ | MUSCAL-Repository/SDK zugänglich machen und reale Plugin-, Admission-, Isolation-, EventStore- und Receipt-Verträge prüfen. Bis dahin keine Plugin-Manifestfelder oder MUSCAL-Adapter erfinden. |
| CG-16 | P1 | ⏳ | Guided first-run-Discovery nur passiv starten, Scope und Datennutzung pro Check erklären, unbekannte Checks sichtbar lassen und keine Systemänderungen ausführen. Abnahme mit synthetischen Beispielen und Zustimmungstests. |
| CG-17 | P1 | ⏳ | Deterministisches, versioniertes Evidenz-/Posturemodell spezifizieren und testen, bevor Sicherheitswerte in der UI auftauchen. `unknown`/`stale` nicht als Erfolg werten; Dimensionen und Performancekosten getrennt darstellen. |
| CG-18 | P2 | ⏳ | Open-Source-Integrationen schrittweise als optionale, read-only Adapter evaluieren: bestehende Suricata-/Zeek-Importe zuerst, danach ggf. ClamAV/osquery. Keine automatische Installation, beliebigen Kommandos, Firewall-Mutationen oder Quellcodekopien. |
| CG-19 | P2 | ⏳ | PLAY als progressive, zugängliche Intent-Interaktion prototypisieren: Erklärung und Preview vor Konsequenzen; kritische Aktionen benötigen explizite Freigabe, Rücknahmeweg und Audit. |
| CG-05 | P0 | ⛔ | Echten QEMU-Boot und cloud-init auf einem Linux-Host mit geprüftem Cloud-Image validieren: Sensor erreichbar, Baseline 0 Alerts, Discovery 1, Retries 1, VM-Neustart und Offline-Zustand prüfen. In der Entwicklungsumgebung fehlen QEMU und Gast-Image; Unit-/HTTP-Tests ersetzen diesen Nachweis **nicht**. |
| CG-06 | P0 | ◐ | Alle `/api/*`-Routen (außer `/api/auth`) können mit einem Operator-Bearer-Schlüssel geschützt werden; ein optionaler, getrennter Viewer-Schlüssel erlaubt nur GET (403 vor Body-Lesen bei Schreibzugriffen). `/api/session` meldet die Rolle ohne Geheimnis. Viewer-GETs sammeln keine Gast-Alerts; UI kennzeichnet Lesezugang. Schreibzugriffe prüfen Origin, nicht-lokale Bindung ohne Operator-Schlüssel scheitert außer mit expliziter Demo-Ausnahme. **Noch offen:** vollständige Benutzer-/Datenrechte, Secret-Rotation, TLS/Reverse Proxy und produktiver Mehrbenutzerbetrieb. VM-Szenario-Operator-Schlüssel aus CG-02 bleibt separat. |
| CG-07 | P1 | ✅ | Offline-Klassifizierung vorhandener VM-Alerts und simulierter Honeypot-Logs mit vier festen Gleichheitsregeln, maximal 100 Zeilen je Quelle, getrennten Quellenlabels und Audit-Zähler. Keine frei definierbaren Muster, Pfade, Kommandos, neuen Incidents oder Live-Alerts. `tests/test_detection_replay.py`, `tests/test_api_auth.py`. **Kein Sigma-Parser.** |
| CG-08 | P1 | ✅ | Alert-Workflow für Gast-Signale: Quittierung, begrenzte Notizen, Run-ID im lokalen CSV-Export und Audit ohne Notizinhalt. Sensordaten bleiben unverändert, keine automatische Blockierung. `tests/test_api_auth.py`. |
| CG-09 | P2 | ✅ | Optionaler Offline-Import von Suricata-EVE-Alerts und Zeek-JSON-Notices: maximal 48 KiB/100 Zeilen/50 Alerts pro Datei, nur ausgewählte Metadaten, 200 lokal gespeicherte Einträge, Dubletten-Abgleich und **unverifiziert/nicht live** als Quellenlabel. Keine Sensor-Installation, kein Dateipfad an den Server, keine Rohlog-Persistenz. Fixtures/Tests in `tests/fixtures/`, `tests/test_offline_import.py`, `tests/test_api_auth.py`. Kein TSV oder produktiver Collector. |
| CG-10 | P2 | ⏳ | Offline-Artefaktprüfung (YARA/osquery/ClamAV) nur mit expliziter lokaler Pfad-Allowlist, begrenzter Laufzeit und dokumentierter Berechtigung. |
| CG-11 | P2 | ⏳ | Optionaler PCAP-Import und Metrik-Export, jeweils mit Datenschutz-/Retention-Konzept; keine Payloads in den Browser-Audit-Trail. |
| CG-12 | P2 | ⏳ | Maltego/Graph-Workflow erst nach Auswahl von Lizenz, Datenquellen und Datenschutzumfang; derzeit nur lokaler CSV-Export, **keine** installierte Maltego-Integration. |

## Nächste Reihenfolge

1. **CG-14** Lizenz- und Rechteentscheidung einholen, bevor Quellcode kopiert oder verteilt wird.
2. **CG-15** MUSCAL-Repository/API verifizieren; die CyberGuardian-Architekturskizze ist bis dahin kein Plugin-Vertrag.
3. **CG-05** auf einem geeigneten Host manuell abnehmen; beobachtete Ergebnisse und Gast-Image-Version dokumentieren.
4. **CG-16/17/19** als erklärbaren, passiven Erstlauf und evidenzbasierten Prototyp entwerfen; keine erfundenen Scores oder automatische Schutzänderungen.
5. **CG-06** für Remote-/Mehrbenutzerbetrieb fertigstellen (vollständige Rollen-/Datenrechte, TLS, Rotation); der Viewer-Zugang ist kein vollständiges Mehrbenutzer-Rollenmodell.
6. Danach **CG-10/11/18** nur mit explizitem lokalen Datenumfang, Lizenz-/Datenschutzprüfung und separaten optionalen Prozessen planen; keine automatischen Installationen oder Firewall-Änderungen.

## Abschluss-/Ledger-Handoff (15.12.2026)

Die offenen Punkte **CG-05, CG-06 und CG-14 bis CG-19** sind hier als Folgearbeit festgehalten. Im CyberGuardian-Checkout gibt es kein Enterprise-Ledger-Register, Update-Skript oder Sitzungsprotokoll. Die verbundene Drive-Suche fand kein Ledger-Dokument für `arena/b2ecfcfa-cyberguardian`; vorhandene Ledger-Artefakte gehören zu anderen MUSCAL-Sitzungen und wurden nicht verändert. Daher ist ein zentraler Ledger-Eintrag **nicht erfolgt**; vor einem solchen Eintrag muss das zuständige Register/Protokoll für diese Session verfügbar gemacht werden. Der MUSCAL-Plugin-Vertrag und echte QEMU-Abnahme bleiben externe Voraussetzungen.

Testbefehl: `python3 -m unittest discover -s tests -v`. Die VM-Provisionierung selbst benötigt lokal bereitgestellte Systemwerkzeuge; Details in der [README](README.md#optionales-qemu-vm-lab-echte-gast-beobachtung).
