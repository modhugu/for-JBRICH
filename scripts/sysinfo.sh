#!/bin/bash

# System Information Script
# This script displays current user, date, and disk usage information

echo "=== System Information ==="
echo ""

# Current user
echo "Current User:"
whoami
echo ""

# Current date and time
echo "Current Date and Time:"
date
echo ""

# Disk usage
echo "Disk Usage:"
df -h
echo ""

echo "=== End of System Information ==="
