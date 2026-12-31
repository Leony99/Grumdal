#!/bin/bash
# Monta a VPS do zero (Ubuntu). Rode de dentro desta pasta: sudo ./montar.sh
set -e; cd "$(dirname "$0")"
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends caddy nodejs
id grumdal >/dev/null 2>&1 || useradd --system --home /srv/grumdal --shell /usr/sbin/nologin grumdal
install -d -o grumdal -g grumdal -m 755 /srv/grumdal
install -m 755 atualizar.py /usr/local/bin/grumdal-atualizar
install -m 644 grumdal.service grumdal.timer grumdal-salas.service /etc/systemd/system/
install -m 644 Caddyfile /etc/caddy/Caddyfile
# só as portas do site; a 80 serve para o certificado e para levar ao https
for p in 80 443; do iptables -C INPUT -p tcp -m state --state NEW -m tcp --dport $p -j ACCEPT 2>/dev/null || iptables -I INPUT "$(iptables -L INPUT --line-numbers | awk '/REJECT/{print $1; exit}')" -p tcp -m state --state NEW -m tcp --dport $p -j ACCEPT; done
netfilter-persistent save >/dev/null 2>&1
systemctl daemon-reload; systemctl enable --now grumdal.timer grumdal-salas.service; systemctl restart caddy
