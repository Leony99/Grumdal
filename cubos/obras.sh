# gera as construções de uma ou mais raças, duas de cada vez: bash obras.sh humano orc
python -c "import p_$1" || exit 1
for r in "$@"; do (python p_$r.py sede garimpo lar loja quartel arcano > obra_$r.a.log 2>&1 & python p_$r.py arsenal colosso altarh torre $(python -c "import p_$r as p;print(*list(p.F)[10:])") > obra_$r.b.log 2>&1 & wait); done
grep -h -A3 "Error\|File \"C.*p_" obra_*.log | grep -v "^--" | tail -20; cat obra_*.log | grep -c " tri "
