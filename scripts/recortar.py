#!/usr/bin/env python3
"""Recorta um veículo (carro ou moto) do fundo da foto e salva PNG transparente.

Uso: python3 scripts/recortar.py <foto_entrada> <saida.png>
Requer: pip install "rembg[cpu]" (o modelo birefnet-general é baixado na 1ª vez; recorte UMA imagem por vez (usa bastante memória)).
Depois de recortar, SEMPRE abra o PNG sobre um fundo colorido e confira:
pedaços de outros carros/pessoas, partes do veículo apagadas, placa (cubra com retângulo claro).
"""
import sys
from PIL import Image
from rembg import remove, new_session

entrada, saida = sys.argv[1], sys.argv[2]
img = Image.open(entrada).convert("RGB")
out = remove(img, session=new_session("birefnet-general"))
alpha = out.getchannel("A")
bbox = alpha.point(lambda v: 255 if v > 40 else 0).getbbox()
out = out.crop(bbox)
out.save(saida)
prev = Image.new("RGBA", out.size, (20, 60, 90, 255))
prev.alpha_composite(out)
prev.convert("RGB").save(saida.rsplit(".", 1)[0] + "_conferir.jpg", quality=85)
print(f"recorte salvo em {saida} ({out.size[0]}x{out.size[1]}); confira {saida.rsplit('.', 1)[0]}_conferir.jpg")
