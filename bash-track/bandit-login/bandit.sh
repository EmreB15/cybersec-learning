#!/usr/bin/env bash
HOST="bandit.labs.overthewire.org"
PORT="2220"
PASS_FILE="$HOME/.bandit_passwords"

if [[ $# -eq 0 ]]; then
    echo "usage: ./bandit.sh <level>" >&2
    exit 1
fi

level="$1"

if ! [[ $level =~ ^[0-9]+$ ]]; then
    echo "level must be a number" >&2
    exit 1
fi

password=$(grep "^$level " "$PASS_FILE" | tail -n 1 | cut -d' ' -f2)

if [[ ${#password} -eq 0 ]]; then
    echo "no saved password for bandit$level" >&2
    exit 1
fi

SSHPASS="$password" sshpass -e ssh bandit$level@$HOST -p $PORT
