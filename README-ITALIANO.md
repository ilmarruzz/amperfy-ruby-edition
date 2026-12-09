# Amperfy Ruby Edition — kit di personalizzazione

**Versione kit:** 1.0, riferimento al repository ufficiale [BLeeEZ/amperfy](https://github.com/BLeeEZ/amperfy), commit `dd74c681e812caa73802b6092f4b786b1bb38b3c` del 17 novembre 2026.

## Cosa contiene

- Nuova icona **Wave Ruby**, in rosso/bianco su sfondo bordeaux.
- Tema fisso **Ruby scuro** (`#110206`, rosso rubino `#ED0425`), per barra di navigazione, tab, slider, indicatori, tabelle.
- Home con sfondo decorativo a onde e schede arrotondate.
- Libreria con sfondo Ruby.
- Player con gradiente scuro rubino, controlli rossi e mini-player con bordi luminosi.
- Celle playlist e generiche con superficie bordeaux.
- Nessuna modifica alle API, ai server, al motore audio o alle credenziali.

**Avvertenza:** è un *tema di codice* applicato all'app originale, non un clone fedele al pixel dei quattro concept. Il risultato visivo finale dipende dalla versione iOS e dalle funzionalità della build. Il codice non è stato compilato né testato su dispositivo in questa sessione, quindi potrebbero essere necessari aggiustamenti con Xcode.

## Installazione su Mac (MacBook Pro con M4 va bene)

Requisiti: **macOS con Xcode 26**, Git e Python 3; connessione internet. Il progetto originale richiede **Swift 6**.

1. Estrai questo ZIP sul Mac.
2. Apri **Terminale** nella cartella estratta.
3. Lancia:

   ```bash
   zsh ./setup_on_mac.sh
   ```

4. Lo script clona il progetto pubblico da GitHub, seleziona il commit stabile e applica il tema in `~/Projects/amperfy-ruby-edition/`.
5. Xcode aprirà `Amperfy.xcodeproj`. Seleziona il target **Amperfy**, vai in **Signing & Capabilities**, scegli il tuo **Team** Apple e imposta *Automatically manage signing*.
6. Se Xcode segnala permessi mancanti per **CarPlay** / **Siri**, apri `Amperfy/Amperfy.entitlements` e rimuovi le relative entry solo per questa build personale. Per sicurezza, controlla anche le capabilities del target. Questa limitazione è dichiarata nel README ufficiale.
7. Connetti l'iPhone sbloccato via USB, scegli il dispositivo di destinazione in Xcode e premi **Run**. È il modo più semplice per installare senza `.ipa`.
8. Conferma la Modalità sviluppatore sull'iPhone, se richiesto. Per un file IPA firmato e distribuibile serve un archivio/export compatibile col tipo di account Apple. Sideloadly non sostituisce la compilazione.

### Se usi Windows

**Non serve un Mac fisico:** consulta `README-WINDOWS.md` e usa `Avvia_da_Windows.ps1` per compilare tramite GitHub Actions (runner macOS con Xcode 26). Il risultato sarà un `.ipa` unsigned, da installare tramite Sideloadly su Windows dopo la firma con il tuo account Apple. La procedura non è stata ancora eseguita su runner reali.

## Dati e server

Il kit **non include** URL del server, password o token. Per prudenza, annota le impostazioni del server prima di sostituire l'app. Il riuso dei dati dell'app esistente non è garantito se cambi firma, Team o Bundle Identifier. Non disinstallare l'app funzionante finché la nuova build non è stata verificata.

## Risoluzione problemi

- **Uno script segnala pattern mancante:** probabilmente hai clonato un commit diverso da quello per cui è stato preparato. Rimuovi solo il clone *nuovo* `~/Projects/amperfy-ruby-edition/` e usa `setup_on_mac.sh`. Non modificare la versione installata.
- **Errore Xcode / signing:** verifica Team e capabilities CarPlay/Siri. Il codice è concepito per Xcode 26 e non è stato compilato in questa sessione.
- **La vista non è identica al concept:** immagini precedenti erano mockup; qui sono stati cambiati gli stili delle schermate esistenti, preservando i comportamenti originali.
- **Vuoi tornare indietro:** il repository originale [Amperfy](https://github.com/BLeeEZ/amperfy) resta immutato; questa procedura modifica solo il clone locale creato dallo script.

## Licenze

Amperfy è distribuita con **GNU GPL-3.0**. Il codice applicato dallo script è a sua volta soggetto a GPL-3.0-or-later e deve mantenere gli avvisi appropriati. Questo ZIP contiene solo modifiche, asset creati per Ruby Edition e script, non il repository sorgente originale. Consulta [LICENSE upstream](https://github.com/BLeeEZ/amperfy/blob/master/LICENSE).
