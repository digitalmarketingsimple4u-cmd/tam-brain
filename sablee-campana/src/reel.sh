#!/usr/bin/env bash
# Arma un borrador del Reel (1080x1920, ~20 s) a partir de los 6 cuadros de piezas/reel/.
# Uso: bash src/reel.sh   (requiere ffmpeg). Salida: piezas/reel/Reel_lanzamiento_borrador.mp4
set -e
cd "$(dirname "$0")/../piezas/reel"
D=(3 3.5 3.5 3.5 3.5 4)   # duración de cada cuadro en segundos (total 21 s)
ARGS=(); FILT=""; i=0
for f in R1_gancho R2_formato R3_detalle R4_chocolate R5_precio R6_cta; do
  ARGS+=(-loop 1 -t "${D[$i]}" -i "$f.png")
  FILT+="[$i:v]format=yuv420p,setsar=1,fade=t=in:st=0:d=0.3,fade=t=out:st=$(echo "${D[$i]}-0.3"|bc):d=0.3[v$i];"
  i=$((i+1))
done
ffmpeg -y "${ARGS[@]}" -filter_complex "${FILT}[v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0[v]" -map "[v]" -r 30 -c:v libx264 -pix_fmt yuv420p Reel_lanzamiento_borrador.mp4
