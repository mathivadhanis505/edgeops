# EdgeOps Hardware Baseline

## Development Machine

- Environment: Windows 11 with WSL2 Ubuntu
- Linux username: mathi
- Architecture: x86_64
- Available RAM at inspection: 6.0 GiB

## Deployment Machine

- Device: Arduino UNO Q (4 GB variant)
- Hostname: ekko
- Operating System: Debian GNU/Linux 13 (Trixie)
- Architecture: aarch64
- Available RAM at inspection: 3.1 GiB
- Root partition available: 3.9 GiB
- Home partition available: 17 GiB
- Network interface: wlan0
- LAN IPv4 address at inspection: 192.168.1.33

## Remote Access

- Protocol: SSH
- Username: arduino
- Port: 22
- Authentication: SSH key-based
- SSH alias: edgeops-board

## Network Experiment

- Server: Python HTTP server
- Port: 8000
- Binding address: 0.0.0.0
- Client: WSL Ubuntu using curl
- Result: Successfully accessed the UNO Q HTTP server from the laptop.
- Additional test: Verified that attempting to reuse an occupied port causes an address-in-use error.

## Notes

IP addresses and available resource measurements may change over time. Values above represent the initial inspection.
