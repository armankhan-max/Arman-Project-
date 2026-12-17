#!/bin/bash
cd "$(dirname "$0")"
for job in "story_integral scene_integral hi" "story_integral scene_integral en" "story_matrix scene_matrix hi" "story_matrix scene_matrix en"; do
  s=$(date +%s); python3 render.py $job 2>&1 | grep -v -i warn; echo "[$job] $(( $(date +%s)-s ))s"
done
