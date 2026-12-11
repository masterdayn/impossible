IMPOSSIBLE 0.3 — IMPOSSIBLE SPACES / EXPERIMENT 003

INSTALLAZIONE: estrai tutti i file in una cartella del tuo hosting statico (anche Aruba Linux), apri index.html. Nessun database, nessun npm, nessuna libreria/CDN. La versione HTML autonoma contiene tutti gli script e fogli di stile.

NOVITÀ: otto dimensioni dell'atlante 0.2 e Matter Laboratory conservati. Il pulsante "Entra negli spazi" apre un ambiente a schermo intero con quattro stanze collegate in un ciclo e una quinta nascosta. I portali mostrano il contenuto della destinazione tramite intersezioni analitiche dei raggi con superfici e trasformazione delle coordinate; massimo cinque passaggi ricorsivi per raggio. Le stanze hanno fattori di scala differenti. Il motore usa Canvas 2D come superficie di output per il ray tracing software. Non è un motore di geometria iperbolica generale. Nessuna risorsa grafica esterna.

CONTROLLI: WASD (avanti, sinistra, indietro, destra), frecce avanti/indietro e rotazione sinistra/destra. Trascina orizzontalmente per ruotare. Pulsanti touch equivalenti per avanti, indietro, rotazione. Avvicinati guida al portale anteriore; interagisci manualmente per il portale laterale. Le stanze note sono selezionabili dall'archivio. Escape/Atlante torna al sito. Ipercubo 4D: due rotazioni indipendenti XW/YW, trascinamento e auto-rotazione volontaria. La proiezione usa 16 vertici e 32 spigoli.

PRIVACY: progresso salvato in localStorage se permesso; non inviato a un server. Il renderer dell'atlante originale viene sospeso durante l'esplorazione. Audio originale opt-in. Non richiede chiavi API. 

RIFERIMENTI DI RICERCA (nessun codice incorporato):
https://engine.needle.tools/samples/portal-rendering/
https://github.com/metzlr/portals
https://github.com/dratini0/portalengine
https://github.com/ThibaultBrun/hypercube
https://github.com/Blu5Morpheus/non-euclidean-playground
https://github.com/emollick/ai-portals

TEST: sintassi Node e test browser Chromium headless tramite HTML inline; navigazione originale, passaggio di scala, stanza nascosta/ritorno, ciclo, ipercubo, layout mobile. L'ambiente impedisce navigazione file/HTTP, perciò persistenza attraverso ricarica e deploy HTTP non sono stati verificati. WebGL originale e prestazioni su GPU/telefono fisici da verificare. matter.glsl è il sorgente shader di riferimento della versione 0.2, incluso per documentazione.

004 — SYNTHETIC LIFE
====================
Deploy: estrarre il contenuto ZIP in una cartella web e aprire index.html.
Nessun database, servizio remoto, npm o CDN. Il nuovo renderer usa Canvas 2D.
Aprire «Esplora la vita» dall'atlante. Biosfera: Nutri, Crea, Osserva. Morfogenesi: disegnare nel campo chimico. Pausa/Cinema/Atlante in alto, laboratorio a destra (su mobile tramite pulsante LAB). Salvataggio locale periodico (15 secondi) e in uscita, oppure manuale. Nessuna evoluzione offline. Limiti: 220 cellule, 380 risorse, 40 esemplari. La simulazione non è vita biologica, coscienza o modello Lenia; il campo Gray-Scott e le cellule sono sistemi separati con composizione visiva condivisa. La chimica viene salvata con quantizzazione a quattro decimali. Il salvataggio dipende dalla disponibilità di localStorage e dall'origine del sito.

Struttura nuova:
life/model.js — PRNG, ecosistema, DNA, selezione, Gray-Scott, snapshot
life/render.js — composizione ottica, membrane, scie, mappa chimica
life/controller.js — eventi, ciclo di simulazione, interfaccia e salvataggio
life/life.css — stile e responsive
life/view.html — copia di riferimento del markup integrato in index.html
build.py — genera HTML autonomo nella cartella superiore (Python 3)
tests/model.test.js — test numerici con Node.js (node tests/model.test.js)

Riferimenti concettuali, nessun codice esterno incorporato:
https://karlsims.com/rd.html
https://chakazul.github.io/lenia.html
https://deepmind.google/research/publications/106327/
https://github.com/johannes-kaindl/physarum


0.4.1 — LIFE ENTRY FIX
Sostituire index.html sul server con quello di questa versione. È autonomo e contiene CSS e JS incorporati, così evita file mancanti o versioni miste. Gli altri file sono sorgenti per sviluppo; per ricompilare usare python3 build.py. L'apertura della biosfera mostra un messaggio, ripristina l'atlante in caso di errore e consente di riprovare. Dati locali precedenti mantenuti con la stessa chiave. Renderer Canvas con limite pixel e atlante fallback limitato a circa 30 fps.

0.5 — THE LIVING WEB / CHRONOS
===============================
Entrare tramite «Esplora Chronos». Horizon: distorsione radiale artistica e disco procedurale; Chaos: integrazione numerica del sistema di Lorenz; Fold: tunnel geometrico ricorsivo. Puntatore: parallasse e panoramica stereo. Anomalia: impulso luminoso. Cinema: nasconde i pannelli, mantiene i controlli di uscita. Il laboratorio mostra estratti delle formule e permette di regolare i parametri, non esegue codice arbitrario. Le impostazioni non applicabili sono disabilitate. DNA del giorno: seme deterministico UTC su richiesta, oppure Muta DNA. Il tempo negativo inverte il moto visivo, non l'evoluzione biologica. Audio sintetico opzionale, disattivato in uscita e in background. Salvataggio locale delle impostazioni (non del tempo), export PNG e JSON. Nessun servizio remoto. Renderer CPU Canvas 2D con risoluzione adattiva e limite indicativo di 30 fps. Il contatore FPS è una stima del budget di disegno, non una misurazione del display. Non è un modello relativistico né un nuovo renderer WebGPU.

Sorgenti: chronos/model.js, chronos/render.js, chronos/controller.js, chronos/style.css, chronos/view.html (copia di riferimento del markup integrato). Compilazione: python3 build.py. Deploy: caricare il solo index.html autonomo oppure estrarre l'intero ZIP. Test Node: node tests/model.test.js; node tests/chronos.test.js. Verifiche Chromium tramite set_content, desktop e mobile: apertura, modalità, parametri, pausa, esportazioni, ritorno agli spazi e alla biosfera, stato nella sessione. Navigazione reale HTTP/HTTPS bloccata dalla sandbox: persistenza dopo ricarica e prestazioni su dispositivi fisici da verificare. WebGL precedente non verificato in questa sessione.
Riferimenti: https://science.nasa.gov/svs/black-hole-with-accretion-disk-visualization/ ; https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode

0.6 — THE IMPOSSIBLE JOURNEY
Nuovo ingresso cinematografico: 5 atti, nuvola procedurale con fino a 5600 particelle, morphing, interazione puntatore/touch, pausa, auto, navigazione con frecce e accesso diretto ai moduli precedenti. Il seme locale produce una firma riproducibile, non è un identificatore sicuro o biometrico. Canvas 2D con proiezione matematica 3D. Nessun CDN. Il renderer dell'atlante viene sospeso durante il viaggio. Modalità riduzione animazioni rispettata. Distribuzione: caricare index.html autonomo; i sorgenti sono inclusi per manutenzione. Rigenerare con python build.py. Test numerici: node tests/journey.test.js, node tests/model.test.js, node tests/chronos.test.js. Browser test su Chromium via iniezione HTML (navigazione esterna bloccata nell'ambiente); persistenza e prestazioni su hosting reale da verificare.

IMPOSSIBLE 0.7 — REALITY HACKER
================================
Nuovo modulo reality/ con model.js (interprete deterministico), render.js (WebGL 2 e Canvas 2D), controller.js, style.css e view.html. Ingresso REALITY dal viaggio oppure REALITY HACKER dall'atlante. Quattro famiglie di realtà: Digital Dream, Mirror Universe, Infinite Descent, Alien Garden. Il testo è interpretato attraverso parole chiave e hash, non mediante un modello linguistico. Le parole sconosciute cambiano il seme, non creano oggetti arbitrari. Parametri: profondità, energia; Cinema nasconde i pannelli, Pausa ferma il tempo, Collasso frammenta la scena precedente e muta il seme. Export PNG del canvas e JSON della configurazione. Il salvataggio locale richiede che localStorage sia disponibile; non viene inviato nulla a servizi esterni.
Installazione: index.html contiene tutto e può essere caricato direttamente su hosting statico. I file sorgente sono inclusi per modifiche; eseguire python build.py per rigenerare index.html. Non occorre Python sul server. Test numerici: node tests/reality.test.js e gli altri file .test.js. Test UI: Chromium con HTML caricato direttamente nella pagina, Canvas 2D verificato su desktop e mobile simulato. WebGL non accessibile in questo ambiente; shader implementato ma compilazione/rendering su GPU reale e persistenza su hosting non verificati. Non è un simulatore fisico o un generatore text-to-image AI.

IMPOSSIBLE 0.8 — THE DREAM MACHINE
===================================
Aprire DREAM dal viaggio o DREAM MACHINE dall'atlante. Quattro sculture matematiche (Tidal, Temple, Bloom, Echo) si fondono in un ciclo di 72 secondi di tempo simulato. Il tempo è controllabile da timeline, pausa, velocità e cambio atto; il puntatore cambia la prospettiva. Ogni nuovo sogno genera un seme numerico. La composizione è un reticolo 3D proiettato su Canvas 2D (66 x 86 campioni desktop, 44 x 62 mobile), non un video prerenderizzato. Audio originale sintetizzato con Web Audio, attivabile solo su richiesta; le scale cambiano con l'atto. Il museo conserva fino a 30 configurazioni (seme, tempo, velocità e intensità) nel browser; non conserva video o immagini. Replay ripristina la configurazione, non l'intera interazione del puntatore o la sequenza sonora. Cinema nasconde i pannelli mantenendo uscita e controlli. PNG esporta il canvas, non l'interfaccia. MediaRecorder registra canvas e audio sintetico se attivo all'inizio, massimo 60 secondi, formato secondo browser (WebM o MP4). Nessun accesso a webcam o microfono. In background la simulazione si mette in pausa, l'audio si spegne e la registrazione termina. Supporto registrazione variabile per browser.
Sorgenti: dream/model.js (matematica), render.js (scena), audio.js (sintesi), controller.js (navigazione, museo, export), style.css e view.html. Build: python3 build.py. Deploy: caricare index.html autonomo; nessun CDN, API o server necessario. Test numerici: node tests/dream.test.js e gli altri quattro test. Test browser Chromium tramite set_content: apertura dal viaggio/atlante, cambio atto, museo (sessione), replay, PNG, video con tracce VP9 e Opus verificate via ffprobe, audio on/off, mobile, ritorno e apertura Reality Hacker e Synthetic Life. Nessun errore JS rilevato nei flussi testati. La sandbox blocca navigazione HTTP locale: persistenza dopo ricarica reale non verificata. Qualità acustica percepita, Safari/iOS, GPU degli shader preesistenti e prestazioni su hosting reale da verificare. Nessuna dipendenza esterna aggiunta.

0.9 — THE INFINITE EXHIBITION / IMPOSSIBLE SDK 0.1
See SDK.md for modular API, deployment, tests, inspirations, controls and limitations. Six original SDK modules in sdk/, four main galleries plus one unlockable fractal gallery. Previous experiences retained. Use standalone index.html for hosting.

1.0 — EXPERIMENTAL PHYSICS / SDK 0.2
Distribuzione: caricare index.html (autonomo) sul server statico Aruba; conservare gli altri file come sorgenti. Pulsante PHYSICS nel viaggio e nell'atlante. Tre esperimenti: HYPERSPACE, FLUID, FIELD. Trascinare sul canvas, variare Energia, utilizzare Pausa/Cinema/Rigenera e PNG. Esc chiude il laboratorio. La simulazione viene sospesa quando il documento non è visibile. Nessun servizio remoto.
Build: python3 build.py. Test: for f in tests/*.test.js; do node "$f"; done
Verifica: sette suite Node superate. Chromium tramite set_content (file:// bloccato dall'ambiente): ingressi, 3 fenomeni, mouse, slider, pausa, cinema, export PNG, ritorno all'atlante, riapertura di Synthetic Life; mobile simulato 390×844, nessun errore JS rilevato. Non verificato su Aruba, Safari fisico o GPU reale. I tre nuovi motori usano Canvas/CPU. Il modello fluidodinamico è approssimato; FIELD è classico, non quantistico. Photon, Architect e Neural restano in roadmap.

1.0.1 — INTERNATIONAL EDITION
Italiano / English / Français / Español. Browser language by default (Italian fallback), manual selection stored locally, optional ?lang=en/fr/es/it. All nine main experiences have a selector; the UI is localized without restarting the current scene. Artistic brand names, formulas, some technical diagnostics, source documentation and user-generated content can remain in their original language. Reality Hacker is keyword-based, not a translation or AI model. The same phrase in different languages may produce a different seed. No API/CDN required. Deployment: upload the standalone index.html from the ZIP. To edit translations: i18n/catalog.tsv, then python i18n/build_catalog.py and python build.py. Browser checks were run with injected HTML in Chromium; real-origin reload, Safari and hosting are not verified.
