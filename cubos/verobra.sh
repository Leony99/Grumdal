# fotos: bash verobra.sh raça -> _o_raça.jpg (12 no nível 5) e _n_raça.jpg (níveis 1 a 5 de cada)
ls ../jogo/blocos/$1_torre.blo >/dev/null || exit 1
r=$1; L=(); M=(); for k in $(python -c "import p_$r as p;print(*p.F)"); do L+=("$k=${r}_$k:28:5::22"); for n in 1 2 3 4 5; do M+=("$k $n=${r}_$k:28:$n::22"); done; done
python fotos.py _o_$r.jpg 4 490 440 "${L[@]}" & python fotos.py _n_$r.jpg 10 200 190 "${M[@]}"; wait
