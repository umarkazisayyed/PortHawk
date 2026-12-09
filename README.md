# PortHawk

A port scanner I wrote in Python. It checks which TCP ports are open on a machine and reads the banner from each one, so you can see what software is running and which version.

I first wrote it as a simple script that checked 13 ports one after another. That was slow, so I changed it to use one thread per port. Scanning ports 1 to 1024 now takes under 3 seconds on my lab network.

## Running it

```
python3 porthawk.py
```

Type the target IP, then pick 1 for a quick scan of common ports or 2 to scan ports 1 to 1024. Results are printed and saved to `PortHawk_Report.txt` along with the scan time. It only uses the standard library, so there is nothing to install.

## Example

```
Port 21 is OPEN (FTP) - Banner: 220 (vsFTPd 2.3.4)
Port 22 is OPEN (SSH) - Banner: SSH-2.0-OpenSSH_4.7p1
```

## Testing

I tested it against Metasploitable 2 on a VirtualBox host-only network, scanning from Kali. It found 12 open ports, the same ones Nmap showed. The banners were enough to spot old versions like vsFTPd 2.3.4 and OpenSSH 4.7p1.

I only tested it on this one target, so I can't say how it behaves on other systems.

## Limits

It only does TCP. It starts one thread per port, so it isn't suited to big port ranges, and it only saves the first line of each banner. Next I'd like to add UDP scanning, CVE matching for banners, JSON export and a thread pool.

Only scan machines you own or have permission to test.
