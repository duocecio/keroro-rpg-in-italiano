# Strumenti

Ricreano la ROM italiana a partire da quella giapponese.

```
pip install ndspy pillow
```

1. Metti la ROM giapponese in questa cartella con il nome `jp.nds`.
2. Esegui `python3 ins.py`: crea `it.nds` e segnala le frasi troppo lunghe.
3. Crea la patch: `xdelta3 -e -9 -S djw -f -B 134217728 -s jp.nds it.nds patch.xdelta`

Per correggere un dialogo, modifica i file in `it/`. I file sono letti in ordine alfabetico e l'ultimo vince.

| File | Contenuto |
|---|---|
| `it/` | dialoghi: `posizione\|testo` oppure `numero\|testo` (il numero rimanda a `lotti.json`) |
| `rec2/` | oggetti, armi, tecniche: `numero\|nome\|descrizione` |
| `ovl_it.txt`, `scelte.txt`, `nomi.txt` | menu, scelte, nomi dei personaggi |
| `nemici.txt`, `mosse.txt`, `mappe.txt` | nemici, le loro mosse, luoghi |
| `carte.txt`, `carte_msg.txt`, `guida_it.txt`, `tut_it.txt` | carte, guida, tutorial |
| `residui.py` | cerca il giapponese rimasto nei dialoghi |
| `emu.py` | prove automatiche con py-desmume |

Nei testi `/` va a capo.
