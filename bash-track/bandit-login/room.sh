#!/usr/bin/env bash
# room.sh: drill. Open a hotel room by its number
if [[ $# -eq 0 ]]; then
    echo "usage: ./room.sh <number>" >&2
    exit 1
fi

room="$1"

if ! [[ $room =~ ^[0-9]+$ ]]; then
    echo "room must be a number" >&2
    exit 1
fi

echo "opening room $room"
