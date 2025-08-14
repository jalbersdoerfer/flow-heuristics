# Flow-Heuristics

Optimierungsansatz zur Verteilung von Fluss auf parallele Kanten mit volumenabhängigen Durchflusszeiten.  
Implementierung und Analyse im Rahmen meiner Bachelorarbeit in Mathematik an der Universität Passau.


## Projektbeschreibung

Dieses Projekt untersucht ein spezielles Optimierungsproblem aus der Fluss- und Netzwerktheorie:

> **Ziel:** Gegeben ist ein Netzwerk mit parallelen Kanten, deren Durchflusszeiten linear vom aktuellen Volumen abhängen. Der Fluss soll so verteilt werden, dass bis zu einem festen Zeithorizont **maximal viel Fluss am Zielknoten** ankommt.

In meiner [Bachelorarbeit](bachelorthesis.pdf) werden drei Ansätze betrachtet:

1. **Exakte Lösung**  
   Für den Fall, dass die Flussaufteilung zu Beginn festgelegt und nicht mehr geändert wird, kann das Problem als "mixed-integer nonlinear program" (MINLP) formuliert werden. Dadurch kann mit dem  **BARON-Solver** eine exakte Lösung ermittelt werden.

2. **Heuristik 1 – Statische Aufteilung**  
   Eine Heuristik zur einmaligen Anfangsaufteilung des Flusses.

3. **Heuristik 2 – Dynamische Routenwahl (Hauptteil der Implementierung)**  
   Der Fluss wird zu bestimmten Zeitpunkten auf die **aktuell schnellste Kante** umgeleitet.  
   Ziel ist es, die Effizienz dieser Strategie im Vergleich zur exakten Lösung und der statischen Heuristik zu analysieren.

Die Implementierung dient sowohl der **praktischen Umsetzung** als auch der **experimentellen Untersuchung** des Algorithmusverhaltens. Die vollständige Bachelorarbeit befindet sich im Hauptverzeichnis.


## Technologien und Methoden

- **Programmiersprache:** Python  
- **Optimierung:** Mixed-Integer Nonlinear Programming (MINLP)  
- **Solver:** BARON
- **Algorithmenentwicklung:** Eigene Heuristiken in Python  

