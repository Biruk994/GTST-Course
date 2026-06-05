#!/bin/bash
# Task 5: Simple NSE Script Runner
# Usage: ./5_simple.sh <IP> <script> [port]

IP=$1
SCRIPT=$2
PORT=$3

if [ -z "$IP" ] || [ -z "$SCRIPT" ]; then
    echo "Usage: $0 <IP> <nse-script> [port]"
    echo ""
    echo "Examples:"
    echo "  $0 192.168.1.1 http-title 80"
    echo "  $0 192.168.1.1 ssh-hostkey 22"
    echo "  $0 192.168.1.1 ftp-anon 21"
    echo "  $0 192.168.1.1 vuln"
    exit 1
fi

echo "================================"
echo "  Target : $IP"
echo "  Script : $SCRIPT"
echo "  Port   : ${PORT:-default}"
echo "================================"
echo ""

if [ -n "$PORT" ]; then
    nmap --script=$SCRIPT -p $PORT $IP
else
    nmap --script=$SCRIPT $IP
fi
