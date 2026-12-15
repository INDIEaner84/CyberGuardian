# PLAY × CyberGuardian — Architekturvorschlag

**Status:** Vorschlag und Repo-gestützte Roadmap, keine bereits implementierte MUSCAL-Integration.
**Stand:** 15.12.2026.
**Geprüfter Code:** CyberGuardian-Checkout, Basis-Commit `010693465aeeb6414ab4f10a2ded0eecff68d2b1` plus die derzeitigen lokalen Änderungen.

Dieses Dokument legt eine vorsichtige Richtung fest. Es behauptet weder Produktionsreife noch eine vorhandene Plugin-API. Es soll bei späteren Implementierungen als gemeinsamer Kontext für Architektur, UX, Sicherheit und Abnahmekriterien dienen.

## 1. Entscheidung in Kürze

1. **CyberGuardian bleibt eine defensive Koordinations- und Bedienebene.** Spezial-Engines werden, wenn sie später integriert werden, separat betrieben und über begrenzte Adapter angesprochen. Keine fremden Projekte blind in den Python-Prozess kopieren.
2. **Keine vollständige Verkehrsinterception im ersten Schritt.** CyberGuardian wird nicht zum transparenten Proxy, TLS-Man-in-the-Middle oder eigenständigen Kernel-Firewall-Ersatz. Firewall-Regeln und privilegierte Änderungen gehören in einen separaten, eng begrenzten Betriebssystem-Adapter mit Vorschau, Zustimmung, Rollback und Audit.
3. **Erst Inventar und Erklärbarkeit, dann Schutzänderungen.** Der Erstlauf beginnt passiv und erklärt, was geprüft wird. Er scannt keine fremden Netze, installiert nichts und ändert keine Systemeinstellungen automatisch.
4. **PLAY ist das vorgeschlagene Interaktionsmodell, nicht eine autonome Berechtigung.** KI darf Absichten interpretieren und Optionen erklären; deterministische, validierte Komponenten führen erlaubte Aktionen aus. Der MUSCAL-Core muss — nach Prüfung seiner tatsächlichen APIs — Autorisierung und Governance behalten.
5. **Keine erfundene Sicherheitsnote.** Unbekannte, veraltete oder nicht geprüfte Evidenz wird als solche angezeigt. Ein Gesamtwert darf nicht fehlende Messungen kaschieren.

## 2. Was dieses Repository tatsächlich enthält

Der aktuelle CyberGuardian-Checkout enthält:

- `server.py`: Python-HTTP-Server, Browser-Dateien und JSON-API; der Server kann lokal oder explizit an ein anderes Interface binden.
- `core/control_plane.py`: JSON-basierter gemeinsamer Zustand, defensive Simulation, VM-Alerts und Audit-Ereignisse.
- `core/tool_catalog.py`: feste Aktionen für das Browser-Cockpit; kein beliebiger Shell-Runner.
- `core/defense_ops.py`: begrenzter Packet-Metadaten-Capture, Capability-Abfrage und Preview-Funktionen.
- `core/offline_import.py`: begrenzter, normalisierter Offline-Import ausgewählter Suricata-EVE-Alerts und Zeek-JSON-Notices.
- `core/detection_replay.py`: vier feste Regeln für bereits gespeicherte Ereignisse; kein Sigma-Parser und keine Live-Detection.
- `core/vm_lab.py`, `lab/`: opt-in QEMU-Gastbrücke und ein kleiner Sensor mit festen Testfolgen.
- `core/network_scanner.py`: ältere aktive ARP-/Nmap-Funktionen. Diese sind nicht gleichbedeutend mit einer freigegebenen Browser-Aktion und dürfen nicht ungefragt beim Erstlauf gestartet werden.
- `core/intrusion_detection.py`: rudimentäre lokale Erkennung von `SYN_SENT`-Verbindungen; kein laufender Netzwerk-IDS/IPS-Collector.

**Nicht vorhanden:** eine systemweite Firewall-Engine, vollständiger Antivirus-/On-Access-Schutz, kontinuierlicher Netzwerk-Collector, produktive IPS-Regeln, ein allgemeines Honeypot-Netzwerk, eine MUSCAL-Plugin-Implementierung oder eine bereits implementierte dynamische Posture Engine.

Im Checkout liegt kein MUSCAL-Repository, SDK, Plugin-Manifest oder EventStore-Vertrag vor. Die im Nutzertext genannten MUSCAL-Architekturbegriffe können deshalb hier nicht als verifizierte Schnittstellen behandelt werden. Vor einer Adapterimplementierung müssen das tatsächliche MUSCAL-Repository, dessen aktuelle Branch-/Commit-Situation, Plugin-API und Sicherheits-Gates geprüft werden. Diese Spezifikation erfindet absichtlich keine Manifestfelder oder API-Namen.

Außerdem ist im CyberGuardian-Repository derzeit keine Top-Level-`LICENSE` vorhanden. Daraus lässt sich keine Erlaubnis ableiten, CyberGuardian-Code in ein anderes Produkt zu kopieren oder weiterzuverteilen. Vor Source-Code-Reuse muss der Rechteinhaber die Lizenz des Projekts klären. Für die unten gelisteten Drittprojekte gelten deren jeweilige Lizenzen und Pfad-/Distributionsbedingungen; die Tabelle ist keine Rechtsberatung.

## 3. Open-Source-Vergleich und Integrationsentscheidung

Die Funktionen und Lizenzhinweise wurden am 15.12.2026 anhand der jeweils verlinkten öffentlichen GitHub-Repositories, Projektbeschreibungen und License-Dateien geprüft. Die Commit-Links machen den geprüften Snapshot nachvollziehbar. Eine Laufzeit-, Performance- oder Sicherheitsabnahme dieser Tools fand nicht statt.

| Projekt | Schwerpunkt | Stand in CyberGuardian | Sinnvoller Integrationsweg | Lizenzhinweis / Entscheidung |
| --- | --- | --- | --- | --- |
| [Suricata](https://github.com/OISF/suricata/tree/d361418b8431c16de0a30e3e0d5cb73c2b3b241e) | Netzwerk-IDS/IPS und Netzwerk-Monitoring | EVE-Alert-Import ist vorhanden; kein Sensor oder IPS-Betrieb | Zuerst read-only EVE-JSON-Ereignisse importieren. Engine als separat installierten Dienst behandeln; keine Regeländerung oder Blocking aus dem Plugin. | Repository-Metadaten: GPL-2.0. Distribution, Regeln und Abhängigkeiten gesondert prüfen. |
| [Zeek](https://github.com/zeek/zeek/tree/ea2a55cc17678e636a4b05340df807d55c0326be) | Netzwerk-Protokollanalyse und strukturierte Logs | Begrenzter JSON-Notice-Import; kein Zeek-Collector, kein TSV-Import | Erst JSON-Notice-Import stabilisieren; später whitelisted, datensparsame Event-Adapter statt beliebiger Log- oder Dateipfade. | `COPYING` enthält BSD-3-Clause-artige Bedingungen; GitHub-Metadaten melden `NOASSERTION`. Einzelne Bestandteile prüfen. |
| [CrowdSec](https://github.com/crowdsecurity/crowdsec/tree/8a7a177463d6e2a4505eed6e83a624c68319edd7) | Verhaltensbasierte Erkennung und optionale Remediation/Bouncer | Keine Integration | Zunächst höchstens Entscheidungen/Signale lesend anzeigen. Bouncer und IP-Blockaden erst später, mit ausdrücklicher Zustimmung, begrenzter Policy und getesteter Rücknahme. | Repository-Metadaten: MIT. Bouncer, Datenquellen und weitere Komponenten separat prüfen. |
| [ClamAV](https://github.com/Cisco-Talos/clamav/tree/9420b871c9b9d5cad0ffb50b784a522618a7ccaa) | Datei-/Malware-Scanning | Keine Integration; kein vollständiger Antivirus | Später explizite lokale Scan-Aufträge mit Nutzer-ausgewähltem Pfad, Größen-/Zeitlimit und Ergebnis-Metadaten. Nicht als Echtzeit- oder vollständigen Endpoint-Schutz bewerben. | Repository-Metadaten: GPL-2.0. Distribution und Signaturdatenbank getrennt berücksichtigen. |
| [OpenCanary](https://github.com/thinkst/opencanary/tree/dedc8e37305d0bc412edbdd9e2bcbd79788a080f) | Modulare Netzwerk-Decoys/Honeypot-Dienste | Browser-Honeypots sind simuliert; VM-Lab ist ein kleiner fester HTTP-Sensor | Nur isoliert in dedizierter VM/Netzwerkzone. Nie standardmäßig auf dem Host oder mit produktiven Zugangsdaten starten. | Repository-Metadaten: BSD-3-Clause. Betriebs- und Expositionsrisiko bleibt unabhängig von der Lizenz hoch. |
| [osquery](https://github.com/osquery/osquery/tree/37ceb5501a0e103a6eb87dcf3f944342a36654c0) | Strukturierte Endpoint-Inventur und Monitoring | Keine Integration; begrenzter `/proc`-Snapshot im Tool Catalog | Read-only, versionierter Query-Katalog; Ergebnisse minimieren und sensible Tabellen/Spalten ausschließen. Kein Browser-geliefertes SQL. | Upstream-`LICENSE` bietet Apache-2.0 oder GPL-2.0. Abhängigkeiten und konkrete Distribution prüfen. |
| [Lynis](https://github.com/CISOfy/lynis/tree/a9527dc768f447bce71205fa3f2b0f78492844c0) | Audit und Hardening-Hinweise für Unix-artige Systeme | Keine Integration | Optionaler, explizit gestarteter Audit-Report; Empfehlungen anzeigen, nicht automatisch anwenden. | Repository-Metadaten: GPL-3.0. Keine Übernahme von Code ohne Lizenz-/Distributionsprüfung. |
| [Wazuh](https://github.com/wazuh/wazuh/tree/ae0694da1ecec63074c5c9c4ba4c60ee3fdbb549) | Größere Endpoint-/SIEM-/XDR-Plattform | Keine Integration; erhebliche funktionale Überschneidung | Zunächst Architektur- und Datenmodell-Referenz. Später nur dann Adapter, wenn vorhandene Wazuh-Installation konkret verlangt wird; keine parallele Agentenplattform aufbauen. | Upstream-`LICENSE` ist komponentenabhängig: Engine AGPL-3.0-or-later, bestimmte Shared Libraries dual lizenziert, übrige Teile mit eigenen Bedingungen. Pfadgenaue Prüfung erforderlich. |

### Empfohlene Reihenfolge

- **Welle 0 — Fakten und Grenzen:** vorhandene Offline-Parser, Tool-Aktionen und Tests dokumentieren; Lizenz des CyberGuardian-Projekts klären.
- **Welle 1 — Daten zuerst:** Suricata-EVE/Zeek-JSON als passive, nicht verifizierte Events weiterentwickeln. Bereits vorhandene Parser nutzen, keine Engine installieren oder starten.
- **Welle 2 — lokale Bestandsaufnahme:** feste, read-only Checks mit Scope, Datenminimierung, Laufzeitgrenze und Evidenz-Provenienz ergänzen.
- **Welle 3 — optionale Worker:** ClamAV-Scan und osquery nur als separat installierte, explizit freigegebene lokale Worker mit allowlisteten Aktionen evaluieren.
- **Welle 4 — aktive Schutzdienste:** CrowdSec-Bouncer, Suricata-IPS, Betriebssystem-Firewall-Aktionen und OpenCanary nur nach Threat Model, Privilege-Design, Rollback und Plattformtest.
- **Wazuh:** kein v1-Ziel; zuerst klären, ob ein vorhandenes Wazuh-System CyberGuardian ergänzen soll oder ob dadurch nur ein zweites SIEM/Agentensystem entsteht.

**Kein „Extract and copy“ fremder Implementierungen.** Übernommen werden sollen zunächst Datenformate, etablierte Schnittstellen, Bedienmuster und Integrationswissen. Wenn eine Komponente benötigt wird, wird sie möglichst als separat installierter Prozess/Service genutzt. Prozessgrenzen allein lösen Lizenzpflichten nicht automatisch; Distribution, Linkage, geänderte Dateien und Bundling müssen fachkundig geprüft werden.

## 4. Plugin-Grenze für eine spätere MUSCAL-Integration

Dies ist ein konzeptioneller Vertrag — **keine Behauptung über eine vorhandene MUSCAL-API**:

- MUSCAL-Core bleibt die Quelle für Plugin-Aufnahme, Identität, Policy, Autorisierung, Nutzerzustimmung und Audit/Receipt.
- CyberGuardian-Adapter formuliert Beobachtungen und Vorschläge; er erhält keine pauschale Shell-, Root-, Firewall- oder Raw-Socket-Berechtigung.
- Externe Security-Engines laufen als getrennte Dienste/Prozesse. Ein privilegierter Helfer wäre ein eigenes, eng begrenztes und separat geprüftes Produkt — kein versteckter Modus des Plugins.
- Jede Aktion hat vorab bekannte Capability, Scope, Input-Schema, Timeout, Ressourcenlimit, erwartete Seiteneffekte und Ergebnis-/Fehlerformat.
- Mutationen benötigen eine verständliche Vorschau mit Ziel, Begründung, Auswirkung und Rücknahmeweg; Freigabe ist pro Änderung oder klar umrissener, widerrufbarer Policy erforderlich.
- Audit-Datensätze enthalten Actor/Rolle, Capability, Input-Referenz (keine Geheimnisse), Entscheidung, Ergebnis, Zeitpunkt und Version. Secrets, vollständige Paketpayloads und private Dateiinhalte gehören nicht in den Audit-Trail.
- Plugin-Unload/Stop verhindert neue Jobs; bereits gestartete Worker werden kontrolliert beendet. Ein Emergency Stop verhindert weitere Mutationen, ohne Beweise stillschweigend zu löschen.
- Ein Manifest, Signaturformat, Capability-Tier oder Receipt-Schema wird erst implementiert, wenn es im MUSCAL-Repository tatsächlich nachgelesen und gegen Admission-/Isolationstests geprüft wurde.

## 5. PLAY — Intent-first, mit sichtbarer Kontrolle

**PLAY** wird vorgeschlagen als **Progressive Layered Agency**: Fähigkeiten bleiben verfügbar, aber die Oberfläche zeigt im jeweiligen Kontext zuerst die nächste verständliche Absicht und gibt technische Tiefe schrittweise frei.

Leitsatz: **PLAY — Less Configuration. More Intention.**
Deutsch: **Weniger konfigurieren. Mehr bewirken.**

PLAY bedeutet nicht „KI darf eigenständig alles tun“. Es bedeutet:

1. Nutzer beschreibt Ziel oder wählt eine verständliche Absicht.
2. System prüft Kontext und Berechtigung deterministisch.
3. System zeigt Vorschlag, Grund, Datenbasis, Risiko und erwartete Wirkung.
4. Nutzer bestätigt, ändert oder verwirft den Vorschlag.
5. Begrenzte Aktion läuft; Ergebnis und Abweichung werden sichtbar.
6. Rücknahme/Follow-up ist verfügbar; Details bleiben bei Bedarf aufklappbar.

### Progressive Oberflächenebenen

- **Ebene 1 — Orientierung:** ein wichtiges Thema, verständliche Sprache, aktueller Status und nächster sicherer Schritt.
- **Ebene 2 — Erklärung:** warum es relevant ist, was geprüft wurde, was unbekannt ist und was sich ändern würde.
- **Ebene 3 — Evidenz:** konkrete Quelle, Zeitpunkt, Umfang, Regel/Check und Ergebnis.
- **Ebene 4 — Expertenansicht:** Rohdetails, technische Parameter und manuelle Kontrolle.

Keine Ebene darf zentrale Risiken oder Zustimmung verstecken. „Weniger Oberfläche“ ist nicht „weniger Information verfügbar“.

### Universeller Aktionsknopf

Der Knopf ist ein **kontextueller Einstieg**, kein versteckter Makro- oder Admin-Schalter:

| Interaktion | Vorschlag |
| --- | --- |
| Einmal tippen/klicken | Nächsten sicheren Schritt anzeigen oder eine bereits freigegebene, reversible Aktion starten. |
| Gedrückt halten | Erklärung, Vorschau und verfügbare Alternativen öffnen — keine Mutation auslösen. |
| Doppeltippen | Nur harmlose Navigation/Ansicht, nie Schutz abschalten, blockieren oder löschen. |
| Zurück/Abbrechen | Vorschau verlassen oder laufenden Auftrag kontrolliert stoppen, sofern sicher möglich. |

Alle Gesten brauchen sichtbare Beschriftungen, Tastatur-/Screenreader-Alternativen und eine Fehlbedienungs-Strategie. Kritische Aktionen benötigen eine explizite, verständliche Bestätigung; keine zeitkritische Geste darf diese umgehen.

### Zwei Beispiele

**CyberGuardian:** „Zwei lokale Dienste sind erreichbar. Einer ist nicht in der freigegebenen Baseline. Ich habe noch nichts geändert. Möchtest du zuerst sehen, welcher Dienst das ist?“ Danach: Evidenz und mögliche Konsequenzen anzeigen; eine Firewall-Änderung erst nach klarer Vorschau, Zustimmung und Rollback-Plan.

**Mastering Studio:** „Die Stimme wirkt im Refrain weniger präsent. Ich kann eine sanfte Bearbeitung vorschlagen, ohne die Dynamik stark zu reduzieren.“ Erst Vorschau A/B; Original bleibt unverändert und die Bearbeitung ist reversibel.

PLAY eignet sich für CyberGuardian, MUSCAL Assistant, Laya und Mastering Studio als wiederverwendbare Interaktionsprinzipien. Produktübergreifende UI-/SDK-Komponenten sollten erst entstehen, nachdem die jeweilige Repository-Architektur geprüft wurde.

## 6. Erstlauf und System-Discovery

Der Erstlauf ist kein „Full system scan“ und führt keine Änderungen aus. Er ist ein geführter, **passiver** Check auf dem Gerät, auf dem CyberGuardian läuft. Jeder Check muss Scope und Datennutzung vor Start erklären.

| Bereich | Passive Erstprüfung | Grenze / Folgefreigabe |
| --- | --- | --- |
| Betriebssystem | Plattform, Version und Zeitpunkt erfassen | Patch-/CVE-Aussage nur mit verlässlicher Datenquelle und Aktualitätsanzeige |
| Netzwerk | lokale Interfaces, Adressen und DNS-Konfiguration | kein fremdes Netz scannen; keine Pakete aktiv senden |
| Listener/Dienste | lokaler Snapshot | Prozess-/Socket-Zugriff kann privilegiert sein; Rechte/Blindstellen als Evidenz anzeigen |
| Prozesse/Autostart | begrenzte lokale Metadaten | keine Prozessbeendigung, keine pauschale „verdächtig“-Einstufung nur per Name |
| Benutzer/Rechte | nur freigegebene lokale Kontometadaten | keine Passwörter/Tokens auslesen |
| Firewall | vorhandener Zustand lesend ermitteln | keine Regeln ändern; Betriebssystem-Adapter und Rollback später separat |
| Antivirus/Dateien | installierte Scanner und Status, falls zuverlässig abrufbar | keine Dateien ohne Zustimmung öffnen/scannen/quarantänisieren |
| Browser/VPN | nur verfügbare, klar definierte Statusquellen | keine Browserprofile/Secrets sammeln; keine VPN-Tunnel ändern |
| Backup/Recovery | lokale Inventur von Backup-Status | kein Restore ohne eigenen, bestätigten Recovery-Test |

Phasen: **A. passive Übersicht → B. einzeln freigegebene lokale Tests → C. Simulation in isolierter VM → D. explizite Änderung mit Preview und Rollback.** Ein Standard-Erstlauf bleibt in A. Hinweise sind Handlungsvorschläge, keine automatischen Abhilfen.

## 7. Evidenzbasierte Security-Posture

Die Posture Engine ist in diesem Repository **noch nicht implementiert**. Der erste Schritt ist ein versioniertes Datenmodell und eine Test-Suite, keine willkürliche Zahl.

### Dimensionen und Richtung

- Schutz-/Präventionsabdeckung: höher = besser.
- Detection-Abdeckung: höher = besser.
- Wiederherstellbarkeit: höher = besser.
- Angriffsfläche/Exposition: höher = schlechter.
- Performance-/Betriebskosten: höher = schlechter.
- Evidenzqualität: höher = aktueller, vollständiger und belastbarer — nicht automatisch „System sicher“.

Dimensionen getrennt darstellen. Einen Gesamtwert nur dann ergänzen, wenn Gewichtung, Normalisierung, Datenabdeckung und Fehlermargen veröffentlicht und validiert sind. Für den Anfang ist eine verständliche Kategorie samt Evidenzstatus besser als „8,7/10“.

Jeder Check liefert mindestens: `check_id`, `status` (`pass`, `finding`, `unknown`, `stale`, `not_applicable`, `error`), `scope`, Quelle/Toolversion, Zeitstempel, Ablaufzeit, Beobachtung, Regelversion, Konfidenz/Qualität und Referenz auf Nutzerfreigabe, falls relevant. Keine Rohpayloads oder Secrets im Score.

Berechnung muss deterministisch, versioniert und unit-getestet sein. Abhängige Checks werden nach einer Zustandsänderung erneut bewertet. `unknown` und veraltete Evidenz dürfen nicht als Erfolg zählen; fehlende Werte dürfen nicht zu einem erfundenen Durchschnitt führen. Jede Änderung zeigt alte/neue Dimensionen und die konkrete Ursache. Performancekosten und Sicherheitsgewinn bleiben getrennte Trade-offs.

**Abnahmekriterien:** identische Evidenz + gleiche Regelversion ergibt identischen Output; fehlende und stale Evidenz bleiben sichtbar; Testfälle belegen erwartete Änderungen; keine automatische Mutation; jede Zahl lässt sich auf Checks und Zeitraum zurückführen.

## 8. Sicherheitsgrenzen für Firewall, Antivirus und Honeypots

- **Firewall:** CyberGuardian darf nicht behaupten, allen Internetverkehr abzufangen. Systemweite Filterung braucht OS-spezifische privilegierte APIs und kann Konnektivität unterbrechen. Erst lesende Ermittlung; spätere Mutationen als enge, freigegebene Aktionen mit automatischem Ablauf, Console-/Out-of-band-Rettungsweg und Rollback.
- **TLS/HTTPS:** keine pauschale TLS-Interception. Verschlüsselter Payload ist ohne explizite, datenschutzrechtlich und technisch geprüfte TLS-Terminierung nicht sichtbar; Zertifikatsinstallation/MITM ist keine unauffällige Standardoption.
- **Antivirus:** ein optionaler ClamAV-Aufruf ist Datei-Scanning, nicht vollständiger Echtzeit-Endpoint-Schutz. Signaturen, Aktualität, false positives, Quarantäne und erforderliche Rechte müssen ausgewiesen sein.
- **Honeypots:** nur dedizierte VM/Segmentierung, keine echten Zugangsdaten, keine produktiven Mounts, ausgehende Verbindungen gesperrt oder streng begrenzt. CyberGuardian hat derzeit Simulation und ein enges QEMU-Sensorszenario, kein frei exponierbares Honeynet.
- **Netzwerk-Tools:** jede aktive Prüfung bekommt Ziel-Allowlist und Nutzerfreigabe. Keine automatischen Scans fremder Netze oder Internetziele.

## 9. Roadmap und Abnahme

1. Lizenz und Rechte des CyberGuardian-Repositories klären; Lizenz der Adapter/Distribution dokumentieren.
2. MUSCAL-Repository sichtbar machen und Plugin-/Governance-/Sandbox-Verträge anhand echter Quellen prüfen. Kein Plugin-Code vor dieser Prüfung.
3. Komponenten-Matrix pro Betriebssystem ergänzen: Paketquelle, Version, Dienstkonto, Netzwerkzugriff, Datenumfang, Update, Deinstallation und Recovery.
4. Discovery als Prototyp mit synthetischen Daten und erklärbaren Evidenzkarten entwerfen; zunächst kein Live-Scan.
5. Evidenzschema und einfache Posture-Regeln mit Tests definieren, bevor Scores in der UI erscheinen.
6. Erst dann read-only Adapter für vorhandene Suricata-/Zeek-Ausgaben evaluieren. Externe Dienste bleiben opt-in und separat installiert.
7. Später aktive Aktionen jeweils mit Missbrauchs-/Fehlerszenario, privilegierter Grenze, Abbruch, Rollback, Audit und Plattformtest abnehmen.

Nicht behauptet oder hier ausgeführt: echte QEMU-Abnahme, echte Antivirus-Scan-Integration, Firewall-Mutation, Installieren von Engines, MUSCAL-SDK-Kompatibilität oder produktive Score-Kalibrierung.
