#!/usr/bin/env bash
# Pindah domain EXRES ke exresproperty.com di Caddy (VPS Pilarmas).
# Tahap 1: tambah exresproperty.com + www (alamat lama tetap jalan).
# Tahap 2: jika https://exresproperty.com sudah hidup, alamat lama dialihkan 301 ke domain baru.
# Bila validasi gagal, Caddyfile otomatis dikembalikan ke cadangan.
set -u
CF=/etc/caddy/Caddyfile
BAK=/etc/caddy/Caddyfile.bak-$(date +%Y%m%d-%H%M%S)
cp "$CF" "$BAK" && echo "Cadangan: $BAK"

rollback(){ echo "!! GAGAL: $1 — mengembalikan cadangan"; cp "$BAK" "$CF"; systemctl reload caddy; exit 1; }

if ! grep -qE '^[[:space:]]*exresproperty\.com[[:space:]]*\{' "$CF"; then
cat >> "$CF" <<'EOF'

exresproperty.com {
	root * /var/www/exresproperty
	encode gzip
	@git path /.git/*
	respond @git 404
	file_server
}

www.exresproperty.com {
	redir https://exresproperty.com{uri} permanent
}
EOF
fi
caddy validate --config "$CF" >/dev/null 2>&1 || rollback "validasi tahap 1"
systemctl reload caddy || rollback "reload tahap 1"
echo "Tahap 1 OK. Menunggu sertifikat HTTPS exresproperty.com ..."

OK=0
for i in $(seq 1 18); do
  if curl -fsS -o /dev/null --max-time 10 https://exresproperty.com/robots.txt; then OK=1; break; fi
  sleep 10
done
if [ "$OK" != 1 ]; then
  echo "HTTPS exresproperty.com belum hidup (DNS mungkin belum menyebar). Alamat lama TIDAK diubah."
  echo "Coba jalankan ulang skrip ini 15-30 menit lagi."; exit 0
fi
echo "https://exresproperty.com hidup."

python3 - "$CF" <<'PY' || rollback "ubah blok alamat lama"
import sys,re
p=sys.argv[1]; s=open(p).read()
m=re.search(r'(?m)^[ \t]*exresproperty\.pilarmas\.online[ \t]*\{', s)
if not m:
    s+="\nexresproperty.pilarmas.online {\n\tredir https://exresproperty.com{uri} permanent\n}\n"
else:
    i=m.end(); d=1
    while d and i<len(s):
        d+= {'{':1,'}':-1}.get(s[i],0); i+=1
    if d: sys.exit("kurung kurawal tidak seimbang")
    s=s[:m.start()]+"exresproperty.pilarmas.online {\n\tredir https://exresproperty.com{uri} permanent\n}"+s[i:]
open(p,'w').write(s)
PY
caddy validate --config "$CF" >/dev/null 2>&1 || rollback "validasi tahap 2"
systemctl reload caddy || rollback "reload tahap 2"
sleep 3
echo "--- Hasil ---"
curl -sI https://exresproperty.pilarmas.online/kawasan/ | grep -iE '^(HTTP|location)'
curl -sI https://exresproperty.com/ | grep -iE '^HTTP'
curl -sI https://www.exresproperty.com/ | grep -iE '^(HTTP|location)'
cd /var/www/exresproperty && git pull -q && git log --oneline -1
echo "SELESAI"
