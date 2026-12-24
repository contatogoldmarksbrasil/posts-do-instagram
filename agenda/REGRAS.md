# Posts de segunda — regras curtas (ler só este arquivo)

Calendário do dono (24/12/2026): posts SOMENTE às segundas. Gold Marks: 3 (8h, 12h, 18h). Âncora: 1 (12h).
Exceção: 31/12, 1 post por marca agradecendo os clientes pelo ano e pela confiança. Fuso: America/Sao_Paulo.

## Economia de contexto (obrigatório)
As execuções de 21/12 e 24/12 falharam por contexto cheio. Por isso:
- NÃO abrir o canvas/Artifact, NÃO ler a skill, NÃO chamar get_data, list_assets nem get_connectors.
- NÃO ler históricos inteiros. Usar os comandos `cut` abaixo.
- Limitar toda saída de comando com `| tail -5`. Ver imagens reduzidas (até 700 px), no máximo 3 vezes.

## Arte
- 1080x1350, HTML `.dc.html` igual aos modelos `assets/exemplos/goldmarks.dc.html` e `assets/exemplos/ancora.dc.html` (ler só o da marca).
- Logos em `assets/logos/`; no HTML usar `/_blob/<id>` e renderizar com
  `node scripts/render_artboard.js "$PWD/assets/logos" "$PWD/<arquivo>.dc.html" posts/<marca>/AAAA-MM-DD-HHMM.jpg | tail -3`
  (fotos novas: copiar para a mesma pasta com nome `<32 caracteres hexadecimais>.jpg`).
- Logo sempre. Nada cortado, nada encostando, sem grandes vazios, sem rodapé em letra miúda.
- Formato/composição diferente dos posts anteriores.

## Gold Marks (Instagram 17841443614716739)
- Preto, dourado #D9B35A e branco; Montserrat; logo 17341927e264d95fbf3356cf07293019 (sobre preto).
- SEM telefone, @ ou site. Chamada: "Fale com um de nossos especialistas".
- Tema educativo sobre registro de marca, nunca repetido. Usados: `cut -d'|' -f3 historico/goldmarks.md | cut -c1-90`
- Formatos usados: `cut -d'|' -f4 historico/goldmarks.md | cut -c1-80`
- Prazo, taxa ou regra só com confirmação na web (gov.br/inpi); sem confirmação, não citar.
- Legenda: gancho, conteúdo útil, chamada final, 8 a 12 hashtags.

## Âncora (Instagram 17841418898934768)
- #032B41, #0CA69D, #19D3C5 e branco; Poppins; logo f44212615fe0b0ee07709cbe2583a391 (fundo escuro).
- Rodízio fixo: carro → moto → apartamento → casa → carta de crédito → carro. Ver o último que não foi data festiva:
  `cut -d'|' -f2,3,4 historico/ancora.md | cut -c1-120 | tail -6`
- Veículo: modelo popular no Brasil NUNCA usado (`cut -d'|' -f4 historico/ancora.md | cut -c1-80`), foto real nova, inteiro em três-quartos,
  recortado com `scripts/recortar.py` (pip install -q "rembg[cpu]"), apoiado no chão com sombra, nome do modelo e selo MODELO, placa coberta.
  Fonte: https://en.wikipedia.org/api/rest_v1/page/summary/<Modelo> → originalimage; conferir licença livre.
- Imóvel: foto real nova; alternar por dentro e por fora.
- Carta coerente com o preço atual (pesquisar). Parcela = carta × 1,18 ÷ prazo, arredondada para cima.
- Arte: título com destaque, parcela grande, selos, botão "Simule agora".
- Legenda: gancho, benefícios (sem juros, tem taxa de administração), valores, direct/WhatsApp e no fim:
  "Valores ilustrativos, sujeitos às condições do grupo e à aprovação. Consórcio não é financiamento: contemplação por sorteio ou lance." + 8 a 12 hashtags.

## Posts prontos
`agenda/AAAA-MM-DD-HHMM-<marca>.json` traz account, image_url, caption, alt_text e a linha de historico
(trocar `{link}` pelo permalink ou media id). Depois de publicar, apagar o json e registrar a linha.
Se a linha do dia e horário já está no histórico, o post já saiu: não publicar de novo.
