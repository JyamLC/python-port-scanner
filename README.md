# Python Port Scanner

A simple TCP port scanner written in Python using the built-in 'socket' module.
This was built as I wanted to learn how tools such as Nmap find open services on a host.

## What it does
- Verifies each port in a range on a target host
- Reports only the ports that are open
- Uses a 1-second timeout so closed/filtered ports don't hang the scan.

## How it functions
For every port, the script opens a TCP socket and calls 'connect_ex()'. 
If there's a return value of '0' it means the connection worked, so the port is open. 
Any other value besides '0', means its closed. The socket is closed after every check.

## How to run
```
python port_scanner.py
```
To test it, start a local web server in another terminal:
```
Example: python -m http.server 8000
```
The scanner should report port 8000 as open. 

## Example output
<img width="941" height="56" alt="Screenshot_2026-12-20_08-13-20" src="https://github.com/user-attachments/assets/02c63e51-9ee5-46d4-9103-2ed99c8ad837" />

## What I learned
- How TCP connections and port function
- Why tiemouts are crucial when scanning
- Loops, conditionals and f-strings in Python

## Next steps
- [X] Take the target and port range as input
  <img width="941" height="208" alt="Screenshot_2026-12-20_09-18-47" src="https://github.com/user-attachments/assets/9f8f763e-61cb-455e-b6d7-f97fd0b3c537" />
- [X] Speed it up with threading
- [X] Grab services banners

## Disclaimer
Only scan the systems you own or have permission to test.
