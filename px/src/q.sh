#!/bin/bash
# render queue: runs every name listed in queue.txt once, in order
cd /home/claude/px; touch queue.txt done.txt
while true; do n=$(grep -vxFf done.txt queue.txt | head -1); [ -z "$n" ] && { sleep 5; continue; }; python3 $n.py > logs/$n.log 2>&1; echo $n >> done.txt; done
