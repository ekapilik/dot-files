#!/usr/bin/env bash
# Left external | laptop | right external; externals' bottom edge at laptop's vertical midpoint. Externals pinned by serial
# because DP port numbering doesn't match physical order.
out_by_serial() { swaymsg -t get_outputs | jq -r --arg s "$1" 'first(.[] | select(.serial == $s) | .name)'; }
CENTER=$(swaymsg -t get_outputs | jq -r 'first(.[] | select(.name | startswith("eDP")) | .name)')
VAN_LEFT=$(out_by_serial GT8XFD4)
VAN_RIGHT=$(out_by_serial HT8XFD4)

if [[ -n $VAN_LEFT && -n $VAN_RIGHT ]]; then
    LEFT=$VAN_LEFT RIGHT=$VAN_RIGHT EXT_MODE="2560x1440 scale 1"
else
    LEFT=$(out_by_serial 2TWJ934) RIGHT=$(out_by_serial 3L58LJ4) EXT_MODE="3840x2160 scale 1.5"
fi

# Both sites' externals are 2560x1440 logical; laptop is 1920x1200, so 1440 - 1200/2 = 840
swaymsg "output $LEFT resolution $EXT_MODE position 0 0"
swaymsg "output $CENTER resolution 3840x2400 scale 2 position 2560 840"
swaymsg "output $RIGHT resolution $EXT_MODE position 4480 0"
swaymsg "workspace 1 output $LEFT"
swaymsg "workspace 2 output $CENTER"
swaymsg "workspace 3 output $RIGHT"
