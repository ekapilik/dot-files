#!/usr/bin/env bash
input=$(cat)

pct=$(jq -r '.context_window.used_percentage // 0' <<< "$input")
pct_int=${pct%.*}
[ -z "$pct_int" ] && pct_int=0
model=$(jq -r '.model.display_name // "?"' <<< "$input")
dir=$(jq -r '.workspace.current_dir // .cwd // ""' <<< "$input")
dir_name=$(basename "$dir" 2>/dev/null)

bar_width=20
filled=$(( pct_int * bar_width / 100 ))
[ "$filled" -gt "$bar_width" ] && filled=$bar_width
[ "$filled" -lt 0 ] && filled=0
empty=$(( bar_width - filled ))

bar="["
for ((i = 0; i < filled; i++)); do bar+="#"; done
for ((i = 0; i < empty; i++)); do bar+="-"; done
bar+="]"

if [ "$pct_int" -ge 80 ]; then
  color="\033[31m" # red
elif [ "$pct_int" -ge 50 ]; then
  color="\033[33m" # yellow
else
  color="\033[32m" # green
fi
reset="\033[0m"

printf "${color}%s %d%%${reset} ctx | %s | %s" "$bar" "$pct_int" "$model" "$dir_name"
