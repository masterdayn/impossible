# IMPOSSIBLΞ 1.0.2 — Global Discovery

## GitHub
1. Estrai lo ZIP sorgente in una cartella. Crea un repository GitHub (nome suggerito: `impossible`). Verifica diritti, visibilità e licenza prima di renderlo pubblico.
2. Carica tutti i file, compresa la cartella nascosta `.github`, oppure esegui i comandi Git riportati nel README sostituendo OWNER.
3. In Settings → Pages → Build and deployment → Source seleziona GitHub Actions. Avvia il workflow dalla scheda Actions, oppure invia un commit su main.
4. Il workflow determina l’URL reale di GitHub Pages, genera canonical, hreflang, sitemap e link al repository, valida e pubblica la cartella dist.

## Aruba
Il pacchetto statico è preconfigurato per l’indirizzo **proposto** `https://impossible.danilospadaro.it/` (non verificato). Usalo direttamente soltanto se questo è il dominio effettivo. Estrai e carica tutto il contenuto dello ZIP statico nella document root. Non sostituire soltanto index.html. Se il dominio è diverso, rigenera prima dal pacchetto sorgente:

```sh
python publication/build_site.py --base-url https://DOMINIO-REALE/ --repo-url https://github.com/OWNER/impossible
python publication/test_site.py --base-url https://DOMINIO-REALE/
```

Il parametro repo-url è facoltativo e va omesso finché non esiste un repository. Carica il contenuto della cartella dist. L’esperienza è in experience/, l’atlante inglese alla radice e gli altri in it/, fr/, es/. Scegli un solo dominio canonico in produzione. Se pubblichi anche un mirror, configura redirect o canonical coerenti prima di indicizzarlo.

## Dopo la pubblicazione
- Verifica proprietà e sitemap in Google Search Console e Bing Webmaster Tools.
- Ispeziona le quattro home, le schede e robots.txt. Le regole robots valgono alla radice dell’origine; su un repository GitHub Pages sotto /impossible/ il robots locale non governa il dominio.
- Verifica i nove accessi immersivi, la lingua, Safari e le prestazioni reali.
- Configura l’eventuale dominio personalizzato e DNS; non sono stati modificati da questa release.
- llms.txt è una guida facoltativa, non un requisito Google. OAI-SearchBot è consentito e GPTBot è bloccato per l’addestramento per impostazione prudenziale. Per autorizzare anche GPTBot usa --allow-training al build.

## Licenza
Non è stata scelta automaticamente. Il codice non viene pubblicato né concesso in licenza da questa consegna. Per un progetto open source vero e proprio, valuta MIT o Apache-2.0 dopo la verifica della titolarità e dei riferimenti.
