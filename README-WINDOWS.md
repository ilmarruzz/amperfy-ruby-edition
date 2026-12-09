# Amperfy Ruby Edition — COMPILAZIONE DA WINDOWS

Questa è la procedura **senza Mac fisico**: una macchina macOS 26 con Xcode 26, fornita da GitHub Actions, compilerà l'app e produrrà un `.ipa` *non firmato*. Su Windows userai **Sideloadly**, che firma e installa l'app sull'iPhone con il tuo Apple Account.

## Prima di cominciare

- PC Windows 10/11, iPhone già riconosciuto da Sideloadly, account GitHub gratuito, connessione a Internet.
- Git per Windows e GitHub CLI. Puoi installarli da PowerShell:

  ```powershell
  winget install --id Git.Git -e
  winget install --id GitHub.cli -e
  ```

  Poi **chiudi e riapri PowerShell**.
- Non caricare credenziali Apple, password, URL privati o token del server musicale su GitHub.

## 1. Crea il progetto su GitHub dal PC

Estrai lo ZIP **Amperfy-Ruby-Windows-Kit.zip** con Esplora File. Apri PowerShell nella cartella estratta `Amperfy-Ruby-Windows` (clicca nella barra degli indirizzi di Esplora File, scrivi `powershell` e premi Invio).

Esegui:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Avvia_da_Windows.ps1
```

Lo script apre un accesso GitHub nel browser se non eri già autenticato, crea un **repository pubblico** `amperfy-ruby-edition` e vi carica solamente i file del kit. La compilazione si avvia automaticamente dopo l'upload. GitHub Actions sui repository pubblici è normalmente gratuito, salvo eventuali limiti o modifiche al servizio.

### Alternativa senza Git o GitHub CLI

1. Su github.com crea un repository pubblico vuoto `amperfy-ruby-edition`.
2. Aggiungi tutti i file del kit (script, asset, README), mantenendo le cartelle.
3. Crea esattamente il file `.github/workflows/build-ruby.yml` con il contenuto presente nello ZIP; assicurati che il branch predefinito sia `main`.
4. Apri la scheda **Actions**, seleziona **Compila Amperfy Ruby (IPA Windows)** e scegli **Run workflow**.

## 2. Scarica la build

- Nella pagina del repository: **Actions** → **Compila Amperfy Ruby (IPA Windows)** → apri l'esecuzione più recente.
- **Se appare una spunta verde**: in fondo alla pagina trova **Artifacts**, clicca **Amperfy-Ruby-unsigned** e scarica il file ZIP.
- **Estrai lo ZIP**: all'interno c'è `Amperfy-Ruby-unsigned.ipa`.
- **Se appare una X rossa**: copia l'errore nel log della fase fallita. Non avrai un IPA valido; va corretto il codice o il workflow.

## 3. Installa dall'app Sideloadly su Windows

1. Prima di tutto **non eliminare** la vecchia app Amperfy funzionante. Annota separatamente le impostazioni del server per poter fare il login sulla nuova.
2. Collega l'iPhone sbloccato via USB, apri Sideloadly e scegli `Amperfy-Ruby-unsigned.ipa`.
3. Verifica che il tuo Apple Account e il dispositivo siano selezionati.
4. Per installarla *accanto* alla versione attuale, in **Advanced Options** usa **Custom App ID** (identificativo diverso dall'app vecchia, per esempio `org.ruby.amperfy.personal`) e, se disponibile, un nome visualizzato differente. Altrimenti una installazione con ID uguale potrebbe aggiornare o sostituire quella già presente.
5. Premi **Start**. Accetta eventuali richieste di autorizzazione sviluppatore sull'iPhone.
6. Apri Ruby Edition, configura di nuovo il tuo accesso Subsonic, prova riproduzione, playlist e download.

Con Apple Account gratuito le app installate con Sideloadly normalmente richiedono rinnovo entro 7 giorni; Sideloadly può occuparsene se il PC è configurato per l'auto-refresh.

## Note di sicurezza e limiti

- Il risultato della compilazione **non è stato ancora provato** sui runner GitHub, né installato su un iPhone. Non è garantito che la prima build passi: in caso di errore occorre correggere gli specifici log Xcode.
- Questo pacchetto contiene un *tema applicato al codice ufficiale*, non una riproduzione pixel-perfect dei mockup. Il repository originale Amperfy non viene modificato.
- Sono rimossi, *solo nella copia Ruby compilata*, gli entitlement riservati CarPlay/Siri, che non sono garantiti con un account Apple gratuito. Playback e funzioni base Subsonic non sono alterati dal patch, ma vanno testati.
- Non è necessario caricare l'IPA su GitHub: viene generato come artifact temporaneo della build.
- La nuova app può avere spazio dati separato dall'originale se usi Custom App ID: account, cache e download non vengono trasferiti automaticamente.

## Riferimenti

- [Codice ufficiale Amperfy](https://github.com/BLeeEZ/amperfy)
- [Runner macOS GitHub](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [Sideloadly ufficiale](https://sideloadly.io/)
- [FAQ Sideloadly](https://sideloadly.io/faq.html)
