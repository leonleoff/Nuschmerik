# Kleines Rumspiel-Projekt für die Numerik-Vorlesung ✨

Ein kleiner Playground (Mini-Framework), um Konzepte aus der Numerik schnell auszuprobieren und visuell zu verstehen.  
Ich generiere zufällige Polynome im Intervall \([a,b]\), indem ich \(n{+}1\) Nullstellen wähle und das Polynom in Linearfaktorform aufbaue – danach wird geplottet. 📈

## Was kann’s?
- Zufällige „schöne“ Polynome im gewünschten Intervall erzeugen und plotten
- Trapezregel implementiert; man sieht Schritt für Schritt, wie die Approximation besser wird
- Jupyter-Notebook zum Mitklicken und Rumspielen

## Nutzung
1. Repo/Ordner öffnen.
2. `trapezoidal_rule.ipynb` im Jupyter-Notebook starten.
3. Parameter (Intervall, Grad, Anzahl Intervalle \(N\) …) anpassen und Zellen ausführen. 🧪

## Beispiele
![Kubisches Polynom, Legende „Poly deg: 3“.](img/randompoly.png)
![Trapezregel: erste, gröbere Zerlegung.](img/quadt1.png)
![Trapezregel: feinere Zerlegung.](img/quadt2.png)
![Trapezregel: sehr feine Zerlegung, Fläche fast vollständig abgedeckt.](img/quadt3.png)

Man sieht schön: Mit größerem \(N\) wird die Quadratur genauer. 🎯

## Roadmap fall ich noch weiter Bock habe
- Weitere Quadraturverfahren (z. B. Simpson, Gauß)
- Interpolation (Lagrange, Splines)
