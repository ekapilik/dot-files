#!/usr/bin/env bash

# Export Wayland env to systemd so xdg-desktop-portal-wlr can connect.
systemctl --user import-environment WAYLAND_DISPLAY XDG_CURRENT_DESKTOP SWAYSOCK
dbus-update-activation-environment --systemd WAYLAND_DISPLAY XDG_CURRENT_DESKTOP SWAYSOCK
# Pre-start portal in background so it's ready before waybar needs it.
systemctl --user start xdg-desktop-portal &

swaymsg 'workspace 1; layout splitv'

launch() { pgrep -f "$1" > /dev/null || "$@" & }

launch nm-applet --indicator
launch blueman-applet
launch wezterm
launch firefox
