set -eu
export CLOSED=$2
bash publish.sh "$1" >pub.log 2>&1 || { tail -12 pub.log; exit 1; }
cd ../publication/docs/italy-vii
python trainer/validate.py
tail -3 README.md
head -8 "cup-$2.md"
git add .
git diff --cached --stat|tail -1
