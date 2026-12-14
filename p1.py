#!/bin/bash
echo "Network Reconnaissance"
echo "Hostname:"
hostname
echo "IP Address:"
hostname -I
echo "Network Details:"
ip addr
echo "Routing Details:"
ip route
ping -c 4 127.0.0.1 – In this line use your machine ip address echo "Reconnaissance Completed"



Vi <file_name>.sh
Chmod +x <file_name>.sh
./<file_name>
