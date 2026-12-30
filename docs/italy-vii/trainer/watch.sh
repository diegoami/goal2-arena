set -eu
n=7
while true; do
 k=$(awk '/^[0-9]+ /{k=$1}END{print k+0}' run.log)
 if ((k>n)); then
  export THROUGH="$k"
  bash render.sh >>render.log 2>&1
  n=$k
 fi
 if grep -qE '^(END|Traceback)' run.log; then break; fi
 sleep 12
done
