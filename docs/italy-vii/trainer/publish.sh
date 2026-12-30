set -eu
export THROUGH="$1"
bash render.sh
python report.py
python check.py
python summary.py
d=../publication/docs/italy-vii
cp *.py *.sh notes.json "$d/trainer/"
cp summary.md "$d/README.md"
cp *.csv "$d/"
for ((i=1;i<=THROUGH;i++)); do
 k=$(printf '%02d' "$i")
 cp "$k.md" "$d"
 cp logs/"$k"{.jsonl,-*.json} "$d/logs"
 cp shots/"$k"-*.png "$d/shots"
done
cp cup-*.md "$d/"
