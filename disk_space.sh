#!/bin/bash

echo "disk space details are:"

df -h | awk 'NR==1 || $1 ~ /dev\/sda2|sharedfolder_vm/'
