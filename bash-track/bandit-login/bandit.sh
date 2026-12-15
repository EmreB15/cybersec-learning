#!/usr/bin/env bash
HOST="bandit.labs.overthewire.org"
PORT="2220"
PASS_FILE="$HOME/.bandit_passwords"

if [[ $# -eq 0 ]]; then
    echo "usage: ./bandit.sh <level>" >&2
    exit 1
fi

mode=login
level="$1"

if [[ "$level" == "save" ]]; then
    mode=save
    level="$2"
fi

if ! [[ $level =~ ^[0-9]+$ ]]; then
    echo "level must be a number" >&2
    exit 1
fi

if [[ "$mode" == "save" ]]; then
    read -rsp "Password for bandit$level: " password
    echo >&2
    if [[ ${#password} -eq 0 ]]; then
        echo "password can't be empty" >&2
        exit 1
    fi
    tmp=$(mktemp "$PASS_FILE.XXXXXX")
    grep -v "^$level " "$PASS_FILE" > "$tmp"
    echo "$level $password" >> "$tmp"
    mv "$tmp" "$PASS_FILE"
    chmod 600 "$PASS_FILE"
    echo "saved bandit$level"
    exit 0
fi



password=$(grep "^$level " "$PASS_FILE" | tail -n 1 | cut -d' ' -f2)

if [[ ${#password} -eq 0 ]]; then
    echo "no saved password for bandit$level" >&2
    exit 1
fi

SSHPASS="$password" sshpass -e ssh bandit$level@$HOST -p $PORT
