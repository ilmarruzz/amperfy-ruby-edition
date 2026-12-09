#!/bin/zsh
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REF="dd74c681e812caa73802b6092f4b786b1bb38b3c"
DEST="$HOME/Projects/amperfy-ruby-edition"
command -v git >/dev/null || { echo "Installa i Git command line tools con: xcode-select --install"; exit 1; }
command -v python3 >/dev/null || { echo "Python 3 mancante"; exit 1; }
mkdir -p "$(dirname "$DEST")"
if [ -e "$DEST" ]; then
 echo "La cartella $DEST esiste già. Non sovrascrivo il progetto.";
 echo "Per riapplicare il tema: python3 '$SCRIPT_DIR/apply_ruby.py' '$DEST'";
 exit 1
fi
git clone https://github.com/BLeeEZ/amperfy.git "$DEST"
git -C "$DEST" checkout "$REF"
python3 "$SCRIPT_DIR/apply_ruby.py" "$DEST"
echo ""
echo "PROGETTO PRONTO: $DEST/Amperfy.xcodeproj"
echo "Aprilo in Xcode 26, configura il tuo Apple Team e premi Run." 
open "$DEST/Amperfy.xcodeproj"
