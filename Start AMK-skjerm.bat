@echo off
rem Starter AMK Bergen-infoskjermen i fullskjerm (kiosk-modus) i Microsoft Edge.
rem Avslutt med Alt+F4.
rem Start automatisk n†r PC-en starter: legg en kopi av denne filen i mappen  shell:startup
rem (trykk Windows-tasten + R, skriv  shell:startup  og trykk Enter).

start "" msedge --kiosk "https://theodorbringe-collab.github.io/AMK-infoskjerm/" --edge-kiosk-type=fullscreen --no-first-run --autoplay-policy=no-user-gesture-required
