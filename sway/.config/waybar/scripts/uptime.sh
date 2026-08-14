#!/bin/sh
hours=$(($(cut -d. -f1 /proc/uptime) / 3600))
echo "${hours}h"
uptime -p | sed 's/^up //'
