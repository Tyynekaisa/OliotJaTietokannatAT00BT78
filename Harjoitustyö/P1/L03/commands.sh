#!/bin/bash

DB_NAME="notes.db" # tietokannan nimi Bash muuttujaan
DB_MODES=".mode table\n.headers ON\n"

# Vaihe 1 - valmistele vaiheet
rm $DB_NAME # poistaa tietokannan edellisen ajon jäljiltä.

# Vaihe 2 - Lisää muistio tietokantaan
cat inputs_2.txt | python main.py > outputs_2.txt
echo -e "${DB_MODES}SELECT * FROM note;" | sqlite3 $DB_NAME
# Vaihe 3 - Listaa muistiot
cat inputs_3.txt | python main.py > outputs_3.txt
# Vaihe 4 - Näytä muistio
cat inputs_4.txt | python main.py > outputs_4.txt
# Vaihe 5 - Muokkaa muistiota
cat inputs_5.txt | python main.py > outputs_5.txt
# Vaihe 6 - Poista muistio
cat inputs_6.txt | python main.py > outputs_6.txt

# Vaihe 7 - Koko Testi
cat inputs_7.txt | python main.py > outputs_7.txt
