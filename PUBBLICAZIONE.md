# IMPOSSIBLΞ 1.0.3 — Official Global Release

## GitHub
1. Estrai lo ZIP sorgente in una cartella. Crea un repository GitHub (nome suggerito: `impossible`). Verifica diritti, visibilità e licenza prima di renderlo pubblico.
2. Carica tutti i file, compresa la cartella nascosta `.github`, oppure esegui i comandi Git riportati nel README sostituendo OWNER.
3. In Settings → Pages → Build and deployment → Source seleziona GitHub Actions. Avvia il workflow dalla scheda Actions, oppure invia un commit su main.
4. Il workflow compila e valida il sito ufficiale e la demo. La demo conserva la navigazione locale ma punta con canonical e hreflang alle pagine ufficiali e non genera una seconda sitemap.

## Aruba
L’indirizzo ufficiale scelto è **https://www.danilospadaro.it/impossible/**. Estrai e carica tutto il contenuto della build nella cartella `impossible/` dell’hosting. Non sostituire soltanto index.html. Per generare la build dal repository aggiornato:

```sh
python publication/build_site.py --base-url https://www.danilospadaro.it/impossible/ --repo-url https://github.com/masterdayn/impossible
python publication/test_site.py --base-url https://www.danilospadaro.it/impossible/
```

Su Windows puoi usare `py` al posto di `python`. Il repository è già pubblico. Carica il contenuto della cartella dist. L’esperienza è in experience/, l’atlante inglese alla radice e gli altri in it/, fr/, es/. Scegli un solo dominio canonico in produzione. Se pubblichi anche un mirror, configura redirect o canonical coerenti prima di indicizzarlo.

## Dopo la pubblicazione
- Verifica la proprietà ufficiale e invia https://www.danilospadaro.it/impossible/sitemap.xml in Google Search Console e Bing Webmaster Tools. Non inviare una sitemap della demo.
- Ispeziona le quattro home, le schede e robots.txt. Le regole robots valgono alla radice dell’origine; su un repository GitHub Pages sotto /impossible/ il robots locale non governa il dominio.
- Verifica i nove accessi immersivi, la lingua, Safari e le prestazioni reali.
- Configura l’eventuale dominio personalizzato e DNS; non sono stati modificati da questa release.
- llms.txt è una guida facoltativa, non un requisito Google. OAI-SearchBot è consentito e GPTBot è bloccato per l’addestramento per impostazione prudenziale. Per autorizzare anche GPTBot usa --allow-training al build.

## Licenza
Non è stata scelta automaticamente. Il codice è pubblico su GitHub, ma non è stata concessa una licenza di riutilizzo. Per un progetto open source vero e proprio, valuta MIT o Apache-2.0 dopo la verifica della titolarità e dei riferimenti.
