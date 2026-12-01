"""Gera os 3 carrosséis (HTML com moldura de Instagram) da Reis Imóveis.

Uso: python3 gerar.py   -> cria carrossel-1-juros.html, carrossel-2-selic.html, carrossel-3-mcmv.html
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
LOGO = base64.b64encode((ROOT.parent / "green-village-video/assets/leao.png").read_bytes()).decode()
LOGO_URI = f"data:image/png;base64,{LOGO}"

HANDLE = "reis_imoveisofc"
BRAND = "Reis Imóveis"

# Paleta derivada do verde da marca (mesma do vídeo Green Village)
PRIMARY = "#1B6B45"
LIGHT = "#5FB36F"
DARKB = "#0F3D28"
GOLD = "#D9B45A"
LIGHT_BG = "#F6EFE2"
LIGHT_BORDER = "#E6DCC8"
DARK_BG = "#0D2219"
MUTED = "#7A776F"
GRAD = f"linear-gradient(165deg,{DARKB} 0%,{PRIMARY} 55%,#3E9A5E 100%)"


# ---------- componentes ----------
def progress(i, total, light):
    pct = (i + 1) / total * 100
    track = "rgba(0,0,0,0.08)" if light else "rgba(255,255,255,0.12)"
    fill = PRIMARY if light else "#fff"
    lab = "rgba(0,0,0,0.3)" if light else "rgba(255,255,255,0.4)"
    return (f'<div style="position:absolute;bottom:0;left:0;right:0;padding:16px 28px 20px;z-index:10;display:flex;align-items:center;gap:10px;">'
            f'<div style="flex:1;height:3px;background:{track};border-radius:2px;overflow:hidden;"><div style="height:100%;width:{pct}%;background:{fill};border-radius:2px;"></div></div>'
            f'<span class="sans" style="font-size:11px;color:{lab};font-weight:500;">{i+1}/{total}</span></div>')


def arrow(light):
    bg = "rgba(0,0,0,0.06)" if light else "rgba(255,255,255,0.08)"
    st = "rgba(0,0,0,0.25)" if light else "rgba(255,255,255,0.35)"
    return (f'<div style="position:absolute;right:0;top:0;bottom:0;width:48px;z-index:9;display:flex;align-items:center;justify-content:center;background:linear-gradient(to right,transparent,{bg});">'
            f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none"><path d="M9 6l6 6-6 6" stroke="{st}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def tag(text, kind):
    color = {"light": PRIMARY, "dark": GOLD, "grad": "rgba(255,255,255,0.65)"}[kind]
    return f'<span class="sans" style="display:inline-block;font-size:10px;font-weight:600;letter-spacing:2px;color:{color};margin-bottom:14px;">{text}</span>'


def lockup(dark_text=True):
    c = DARK_BG if dark_text else "#fff"
    return (f'<div style="display:flex;align-items:center;gap:10px;">'
            f'<img src="{LOGO_URI}" style="width:40px;height:40px;border-radius:50%;border:2px solid {GOLD};">'
            f'<div><div class="sans" style="font-size:13px;font-weight:600;letter-spacing:0.5px;color:{c};">{BRAND}</div>'
            f'<div class="sans" style="font-size:10.5px;color:{c};opacity:.55;">Mogi das Cruzes · Alto Tietê</div></div></div>')


def h(text, color, size=30):
    return f'<h2 class="serif" style="font-size:{size}px;font-weight:600;letter-spacing:-0.4px;line-height:1.12;color:{color};margin:0 0 14px;">{text}</h2>'


def p(text, color, size=14, mb=0):
    return f'<p class="sans" style="font-size:{size}px;line-height:1.52;color:{color};margin:0 0 {mb}px;">{text}</p>'


def row(icon, title, desc, light=True):
    border = LIGHT_BORDER if light else "rgba(255,255,255,0.08)"
    tc = DARK_BG if light else "#fff"
    dc = MUTED if light else "rgba(255,255,255,0.55)"
    ic = PRIMARY if light else GOLD
    return (f'<div style="display:flex;align-items:flex-start;gap:14px;padding:10px 0;border-bottom:1px solid {border};">'
            f'<span class="sans" style="color:{ic};font-size:15px;width:18px;text-align:center;font-weight:700;">{icon}</span>'
            f'<div><div class="sans" style="font-size:14px;font-weight:600;color:{tc};">{title}</div>'
            f'<div class="sans" style="font-size:12px;line-height:1.45;color:{dc};">{desc}</div></div></div>')


def step(n, title, desc):
    return (f'<div style="display:flex;align-items:flex-start;gap:16px;padding:12px 0;border-bottom:1px solid {LIGHT_BORDER};">'
            f'<span class="serif" style="font-size:26px;font-weight:300;color:{PRIMARY};min-width:34px;line-height:1;">{n:02d}</span>'
            f'<div><div class="sans" style="font-size:14px;font-weight:600;color:{DARK_BG};">{title}</div>'
            f'<div class="sans" style="font-size:12px;line-height:1.45;color:{MUTED};">{desc}</div></div></div>')


def big(text, color, size=88):
    return f'<div class="num" style="font-size:{size}px;line-height:.9;color:{color};letter-spacing:1px;">{text}</div>'


def box(label, text):
    return (f'<div style="padding:14px 16px;background:rgba(0,0,0,0.18);border-radius:12px;border:1px solid rgba(255,255,255,0.1);margin-top:16px;">'
            f'<p class="sans" style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:rgba(255,255,255,0.55);margin:0 0 6px;">{label}</p>'
            f'<p class="serif" style="font-size:15px;color:#fff;font-style:italic;line-height:1.4;margin:0;">{text}</p></div>')


def source(text, light):
    c = "rgba(0,0,0,0.38)" if light else "rgba(255,255,255,0.38)"
    return f'<p class="sans" style="font-size:9.5px;color:{c};margin:12px 0 0;">Fonte: {text}</p>'


def cta_slide(headline, sub, button):
    return ("grad", "center",
            f'<div style="text-align:center;display:flex;flex-direction:column;align-items:center;">'
            f'<img src="{LOGO_URI}" style="width:72px;height:72px;border-radius:50%;border:3px solid {GOLD};margin-bottom:18px;">'
            + h(headline, "#fff", 28)
            + p(sub, "rgba(255,255,255,0.78)", 13.5, 22)
            + f'<div class="sans" style="display:inline-flex;align-items:center;gap:8px;padding:12px 26px;background:{LIGHT_BG};color:{DARKB};font-weight:600;font-size:14px;border-radius:28px;">{button}</div>'
            f'<p class="sans" style="font-size:12px;color:rgba(255,255,255,0.6);margin:16px 0 0;">@{HANDLE}</p></div>')


# ---------- página ----------
def page(title, caption, slides):
    total = len(slides)
    parts = []
    for i, (kind, align, body) in enumerate(slides):
        light = kind == "light"
        bg = {"light": LIGHT_BG, "dark": DARK_BG, "grad": GRAD}[kind]
        jc = "center" if align == "center" else "flex-end"
        pad = "0 40px 56px 36px" if align != "center" else "0 40px 40px 36px"
        parts.append(
            f'<div class="slide" style="background:{bg};">'
            f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:{jc};padding:{pad};z-index:2;">{body}</div>'
            + progress(i, total, light) + ("" if i == total - 1 else arrow(light)) + '</div>')
    dots = "".join(f'<span class="dot{" on" if i == 0 else ""}"></span>' for i in range(total))
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Lora:ital,wght@0,500;0,600;0,700;1,500&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;padding:24px 12px;background:#e9e6df;display:flex;justify-content:center;font-family:Poppins,sans-serif}}
.serif{{font-family:Lora,serif}} .sans{{font-family:Poppins,sans-serif}} .num{{font-family:'Bebas Neue',sans-serif}}
.ig-frame{{width:420px;background:#fff;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.12);overflow:hidden}}
.ig-header{{display:flex;align-items:center;gap:10px;padding:10px 12px}}
.ig-header img{{width:32px;height:32px;border-radius:50%;border:2px solid {GOLD}}}
.ig-header b{{font-size:13px}} .ig-header small{{display:block;font-size:11px;color:#888}}
.carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;touch-action:pan-y}}
.carousel-track{{display:flex;height:100%;transition:transform .35s ease}}
.slide{{width:420px;min-width:420px;height:525px;position:relative;overflow:hidden}}
.ig-dots{{display:flex;justify-content:center;gap:4px;padding:10px 0 2px}}
.dot{{width:6px;height:6px;border-radius:50%;background:#cfcfcf}} .dot.on{{background:#3897f0}}
.ig-actions{{display:flex;gap:14px;padding:8px 12px}} .ig-actions svg{{width:24px;height:24px}}
.ig-caption{{padding:0 12px 14px;font-size:13px;line-height:1.45}} .ig-caption small{{display:block;color:#999;font-size:10px;margin-top:6px;letter-spacing:.3px}}
</style></head><body>
<div class="ig-frame">
  <div class="ig-header"><img src="{LOGO_URI}"><div><b>{HANDLE}</b><small>Mogi das Cruzes, SP</small></div></div>
  <div class="carousel-viewport"><div class="carousel-track">{''.join(parts)}</div></div>
  <div class="ig-dots">{dots}</div>
  <div class="ig-actions">
    <svg viewBox="0 0 24 24" fill="none" stroke="#222" stroke-width="2"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="#222" stroke-width="2"><path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.4A8.5 8.5 0 1 1 21 12z"/></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="#222" stroke-width="2"><path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="#222" stroke-width="2" style="margin-left:auto"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
  </div>
  <div class="ig-caption"><b>{HANDLE}</b> {caption}<small>HÁ 2 HORAS</small></div>
</div>
<script>
const track=document.querySelector('.carousel-track'),vp=document.querySelector('.carousel-viewport'),dots=[...document.querySelectorAll('.dot')];
let idx=0,startX=0,dx=0,drag=false;const N=dots.length;
function go(i){{idx=Math.max(0,Math.min(N-1,i));track.style.transition='transform .35s ease';track.style.transform='translateX('+(-idx*420)+'px)';dots.forEach((d,k)=>d.classList.toggle('on',k===idx));}}
vp.addEventListener('pointerdown',e=>{{drag=true;startX=e.clientX;dx=0;track.style.transition='none';vp.setPointerCapture(e.pointerId);}});
vp.addEventListener('pointermove',e=>{{if(!drag)return;dx=e.clientX-startX;track.style.transform='translateX('+(-idx*420+dx)+'px)';}});
vp.addEventListener('pointerup',()=>{{drag=false;go(Math.abs(dx)>60?idx+(dx<0?1:-1):idx);}});
document.addEventListener('keydown',e=>{{if(e.key==='ArrowRight')go(idx+1);if(e.key==='ArrowLeft')go(idx-1);}});
</script></body></html>"""


W = "#fff"
W7 = "rgba(255,255,255,0.72)"
D7 = "#4B5A51"

# ======================= CARROSSEL 1 — JUROS =======================
c1 = [
    ("light", "center",
     lockup() + '<div style="height:34px"></div>'
     + tag("MERCADO IMOBILIÁRIO · NOV/2026", "light")
     + h("A Caixa pode subir os juros do financiamento.", DARK_BG, 34)
     + p("Bradesco, Itaú e Santander já subiram. Arraste e veja o que muda no bolso de quem vai comprar imóvel.", D7)),

    ("dark", "end",
     tag("O QUE ACONTECEU", "dark")
     + h("A Caixa confirmou que está estudando a alta.", W)
     + row("◆", "13 de novembro", "A vice-presidente de Habitação, Inês Magalhães, confirmou o estudo no balanço do 3º trimestre.", False)
     + row("◆", "Sem data e sem percentual", "Ainda não há anúncio oficial. Por enquanto, as taxas seguem as mesmas.", False)
     + row("◆", "Por que importa", "A Caixa responde por cerca de 70% do financiamento habitacional do país.", False)
     + source("InfoImóveis, TV Sim Brasil (13/11/2026)", False)),

    ("grad", "end",
     tag("POR QUE ISSO ESTÁ ACONTECENDO", "grad")
     + big("R$ 60,8 BI", W, 72)
     + p("saíram da poupança em 2026 (saques líquidos até outubro). Só em outubro foram R$ 7,6 bi.", W7, 14, 4)
     + box("Traduzindo", "Menos dinheiro na poupança = banco precisa buscar recurso mais caro no mercado. E esse custo chega na sua parcela.")
     + source("Abecip / Banco Central", False)),

    ("light", "end",
     tag("NA PRÁTICA, QUANTO PESA?", "light")
     + h("+1 ponto nos juros em um financiamento de R$ 320 mil:", DARK_BG, 25)
     + f'<div style="display:flex;gap:10px;margin:6px 0 4px;">'
       f'<div style="flex:1;background:#fff;border:1px solid {LIGHT_BORDER};border-radius:12px;padding:14px;">'
       f'<div class="sans" style="font-size:11px;color:{MUTED};">10,26% a.a.</div>{big("R$ 3.504", DARK_BG, 38)}<div class="sans" style="font-size:11px;color:{MUTED};">1ª parcela</div></div>'
       f'<div style="flex:1;background:{DARK_BG};border-radius:12px;padding:14px;">'
       f'<div class="sans" style="font-size:11px;color:{GOLD};">11,26% a.a.</div>{big("R$ 3.747", W, 38)}<div class="sans" style="font-size:11px;color:rgba(255,255,255,.55);">1ª parcela</div></div></div>'
     + row("+", "≈ R$ 243 a mais por mês", "logo na primeira parcela")
     + row("+", "≈ R$ 44 mil a mais em juros", "somando os 30 anos de contrato")
     + source("simulação ilustrativa Reis Imóveis — SAC, 360 meses, sem TR, seguros e taxas", True)),

    ("dark", "end",
     tag("QUEM É AFETADO", "dark")
     + h("Nem todo mundo vai sentir igual.", W)
     + row("!", "Financiamento SBPE (poupança)", "É a linha em discussão — a mais usada para imóveis fora do Minha Casa Minha Vida.", False)
     + row("✓", "Minha Casa Minha Vida", "Usa recursos do FGTS e tem taxas próprias, definidas pelo programa.", False)
     + row("✓", "Quem já assinou", "Contrato com taxa fixa não muda: a alta vale para novos financiamentos.", False)),

    ("light", "end",
     tag("O QUE FAZER AGORA", "light")
     + h("Vai comprar nos próximos meses?", DARK_BG, 28)
     + step(1, "Simule agora", "A taxa vale a partir da assinatura do contrato. Saber seu número hoje evita surpresa.")
     + step(2, "Organize entrada e FGTS", "Quanto maior a entrada, menor o valor financiado — e menos juros no total.")
     + step(3, "Compare o CET, não só a taxa", "Custo Efetivo Total inclui seguros e tarifas. É ele que mostra o preço real.")),

    cta_slide("Notícia do mercado, explicada sem economês.",
              "Toda semana eu trago o que mudou no mercado imobiliário e o que isso significa pra quem quer comprar em Mogi e no Alto Tietê.",
              "Siga para não perder a próxima"),
]

# ======================= CARROSSEL 2 — SELIC =======================
c2 = [
    ("light", "center",
     lockup() + '<div style="height:30px"></div>'
     + tag("COPOM · DECISÃO DE NOVEMBRO", "light")
     + big("13,75%", PRIMARY, 104)
     + h("A Selic parou de cair. E agora, compro ou espero?", DARK_BG, 28)
     + p("Arraste pra entender o que isso muda no seu financiamento.", D7)),

    ("dark", "end",
     tag("O QUE ACONTECEU", "dark")
     + h("O Banco Central pisou no freio.", W)
     + row("◆", "4 de novembro", "O Copom manteve a Selic em 13,75% ao ano.", False)
     + row("◆", "Fim de uma sequência", "Interrompeu o ciclo de cortes que vinha de cinco reuniões seguidas.", False)
     + row("◆", "O motivo", "Expectativa de inflação subiu: 5,2% em 2026 e 4,8% em 2027 (Boletim Focus).", False)
     + source("Seu Dinheiro / Banco Central", False)),

    ("light", "end",
     tag("COMO A SELIC CHEGA NA SUA PARCELA", "light")
     + h("Um efeito dominó em 3 passos", DARK_BG, 28)
     + step(1, "Selic alta", "O dinheiro fica mais caro para todo mundo, inclusive para os bancos.")
     + step(2, "Poupança perde para outros investimentos", "As pessoas tiram dinheiro da poupança — que é a fonte do crédito imobiliário.")
     + step(3, "Financiamento encarece", "Com menos recurso barato, os bancos sobem as taxas. É o que já está acontecendo.")),

    ("grad", "center",
     tag("ANOTE NA AGENDA", "grad")
     + big("9 DE DEZ.", W, 84)
     + p("Última reunião do Copom em 2026. O mercado projeta Selic entre 13,50% e 13,75% no fim do ano — ou seja, pouca chance de alívio rápido.", W7, 14)
     + box("Leitura", "Juros de financiamento não devem cair de forma relevante nas próximas semanas.")),

    ("dark", "end",
     tag("MITO × REALIDADE", "dark")
     + h("“Vou esperar os juros caírem pra comprar.”", W, 27)
     + row("1", "Enquanto espera, você paga aluguel", "Dinheiro que não vira patrimônio.", False)
     + row("2", "Quando os juros caem, a procura sobe", "E com mais gente comprando, o preço dos imóveis tende a subir junto.", False)
     + row("3", "Dá pra renegociar depois", "Se as taxas caírem, a portabilidade permite levar o financiamento para outro banco com juros menores.", False)),

    cta_slide("Quer saber o momento certo pra você?",
              "Cada caso é um caso. Siga o perfil e me chama no direct: eu te ajudo a fazer as contas antes de decidir.",
              "Seguir @reis_imoveisofc"),
]

# ======================= CARROSSEL 3 — MCMV =======================
c3 = [
    ("light", "center",
     lockup() + '<div style="height:30px"></div>'
     + tag("RECORDE · 3º TRIMESTRE 2026", "light")
     + big("58,6%", PRIMARY, 110)
     + h("dos lançamentos residenciais do país são Minha Casa Minha Vida.", DARK_BG, 25)
     + p("O maior patamar da história do programa. Veja por que isso pode ser a sua porta de entrada.", D7)),

    ("dark", "end",
     tag("O QUE ISSO SIGNIFICA", "dark")
     + h("As construtoras estão apostando em você.", W)
     + p("Mais da metade dos novos imóveis do Brasil já nasce dentro das regras do MCMV. Mais oferta = mais opções de planta, bairro e preço.", W7, 14, 10)
     + row("◆", "2.024 moradias", "começaram a ser construídas em 12 cidades só entre 1º e 16 de novembro.", False)
     + source("CBIC / levantamento divulgado em 23/11/2026", False)),

    ("light", "end",
     tag("AS FAIXAS DE 2026", "light")
     + h("Em qual faixa você está?", DARK_BG, 28)
     + row("1", "Faixa 1 — até R$ 3.200", "renda bruta familiar mensal")
     + row("2", "Faixa 2 — até R$ 5.000", "renda bruta familiar mensal")
     + row("3", "Faixa 3 — até R$ 9.600", "imóvel de até R$ 400 mil")
     + row("4", "Faixa 4 — até R$ 13.000", "imóvel de até R$ 600 mil")
     + source("Ministério das Cidades — Portaria MCID nº 333/2026; Conselho Curador do FGTS", True)),

    ("grad", "end",
     tag("A GRANDE MUDANÇA", "grad")
     + h("A classe média entrou no programa.", W, 30)
     + big("R$ 600 MIL", W, 70)
     + p("é o teto do imóvel na Faixa 4, para famílias com renda de até R$ 13 mil por mês.", W7, 14)
     + box("Na prática", "Apartamentos e casas que antes ficavam fora agora podem ter as condições do programa.")),

    ("dark", "end",
     tag("MAIS CONCORRÊNCIA", "dark")
     + h("Não é mais só Caixa.", W)
     + row("◆", "Banco do Brasil também opera", "Desde abril de 2026, o MCMV pode ser contratado no BB.", False)
     + row("◆", "Por que isso é bom", "Com dois bancos disputando cliente, vale comparar condições e atendimento antes de fechar.", False)
     + row("◆", "Fora do alvo da alta", "O MCMV usa FGTS — não é a linha que a Caixa estuda encarecer.", False)),

    ("light", "end",
     tag("CHECKLIST ANTES DE COMEÇAR", "light")
     + h("3 coisas pra ver hoje", DARK_BG, 28)
     + step(1, "Some a renda bruta da família", "É ela que define sua faixa e o valor máximo do imóvel.")
     + step(2, "Confira se você se enquadra", "Em geral, quem já tem imóvel residencial no nome não pode participar.")
     + step(3, "Separe os documentos", "RG, CPF, comprovantes de renda e de residência, extrato do FGTS.")),

    cta_slide("Procurando imóvel em Mogi das Cruzes?",
              "Apartamentos, casas e terrenos de até R$ 1 milhão no Alto Tietê. Siga o perfil e me chama no direct pra simular o seu.",
              "Seguir e chamar no direct"),
]

CAP1 = "A Caixa estuda subir os juros do financiamento imobiliário. Salva esse post e manda pra quem está pensando em comprar 🏠"
CAP2 = "Selic travada em 13,75%. Compro agora ou espero? Arrasta até o final 👉"
CAP3 = "Minha Casa Minha Vida bateu recorde: 58,6% dos lançamentos do país. Você se encaixa em alguma faixa? 👇"

for name, title, cap, slides in [
    ("carrossel-1-juros.html", "Juros da Caixa", CAP1, c1),
    ("carrossel-2-selic.html", "Selic em Pausa", CAP2, c2),
    ("carrossel-3-mcmv.html", "Recorde do MCMV", CAP3, c3),
]:
    (ROOT / name).write_text(page(title, cap, slides), encoding="utf-8")
    print("ok", name, len(slides), "slides")
