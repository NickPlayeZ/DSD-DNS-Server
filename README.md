DSD DNS Server [![Build Status](https://github.com/NickPlayeZ/DSD-DNS-Server/actions/workflows/main.yml/badge.svg)](https://github.com/NickPlayeZ/DSD-DNS-Server/actions/workflows/main.yml)
===

This DNS Server will run locally on your computer and allow your DS to connect to Dual Screen Duels servers, even if your ISP blocks connections to our DNS Server.

## Setup

First, make sure that your DS is connected to the same network as this computer.

**If you use Pi-hole, please see [Setting up Pi-hole](#Setting-up-Pi-hole)**

# Running on Windows:

Run the .exe provided [on the releases page](https://github.com/NickPlayeZ/DSD-DNS-Server/releases). If your antivirus notifies you about the .exe file, allow it and run it. If it doesn't work, you should also allow communication for this this .exe in your firewall settings.

# Running on Linux/macOS:

You will need to install Python 3 and run these commands in the Terminal.

> pip install dnslib requests

To run it, simply type in:

> sudo python3 DSD-DNS-Server.py

Replace `python3` with the name/path to your Python binary if necessary

# How to use it?

By default, the server downloads the DNS records from this repository when it starts.

The server window displays your PC's local IP address as the Primary DNS.

If your Wii is connected to the same network as your PC, it will be able to connect to the server on your PC.

<p align="center">
  <img src="https://i.imgur.com/oageZQ3.jpg">
<i>My local IP Address, yours will be different.</i>
</p>


# Compiling on Windows

From the project directory on Windows, run these commands:

```powershell
python -m pip install -r requirements.txt pyinstaller
python -m PyInstaller DSD-DNS-Server.spec
```

The executable is built at `dist/dsd-dns-server.exe`.

# Setting up Pi-hole

### Pi-hole v5

On the Pi-hole server, append the DSD DNS records and reload the DNS service:

```bash
curl -fsSL https://raw.githubusercontent.com/NickPlayeZ/DSD-DNS-Server/master/dns_zones-hosts.txt >> /etc/pihole/custom.list
pihole restartdns
```

Run the commands once from a shell with permission to write to `/etc/pihole/custom.list`. If you already imported an older list, remove any old records for the same hostnames first.

### Pi-hole v6

Open the [DSD hosts list](https://raw.githubusercontent.com/NickPlayeZ/DSD-DNS-Server/master/dns_zones-hosts.txt) and add each hostname and its IP address under **Local DNS Records** in the Pi-hole web interface.

# Need more help?
You can talk to us over on the [Dual Screen Duels Discord server](https://discord.gg/Nyb5JWpMAT), where people can try and help you out!
