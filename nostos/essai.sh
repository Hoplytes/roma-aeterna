# essai.sh i j [recadrage] : photographie une tuile de jour
python3 cuire.py ${M:-jour} $1 $(($1+1)) $2 $(($2+1)) >/dev/null && python3 voir.py ${M:-jour} $1 $(($1+1)) $2 $3 $4 $5 $6
