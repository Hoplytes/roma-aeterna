cd /home/claude/rome; while ! grep -q FINI /tmp/rome.log; do sleep 3; done; python3 cuire.py nuit,sol,id 40 64 0 1 && python3 proc.py && echo PIECES
