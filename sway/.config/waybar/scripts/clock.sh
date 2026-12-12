#!/bin/sh
now=$(date +'%Y-%m-%d %H:%M')
tt=""
for z in "Vancouver:America/Vancouver" "Boston:America/New_York" "London:Europe/London"; do
    tt="$tt${tt:+\\n}$(printf '%-10s' "${z%%:*}") $(TZ=${z#*:} date +'%a %H:%M')"
done
printf '{"text":"%s","tooltip":"%s"}\n' "$now" "$tt"
