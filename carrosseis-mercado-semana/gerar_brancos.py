"""Carrosséis 1 a 5 no padrão (fundo branco, fonte clássica, assinatura do Lucas quase transparente embaixo).

Uso: python3 gerar_brancos.py  ->  carrossel-1 a carrossel-11 (.html)
Depois: node exportar.js (já inclui esses dois)
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
SIG = "data:image/png;base64," + base64.b64encode((ROOT / "assets/assinatura.png").read_bytes()).decode()
HANDLE = "reis_imoveisofc"

INK = "#111111"      # texto principal
BODY = "#111111"     # texto corrido
MUTED = "#444444"    # rodapés
GOLD = "#111111"     # destaques (tudo preto)
LINE = "#ECE7DD"     # divisórias
SIG_OPACITY = 0.45


def progress(i, total):
    pct = (i + 1) / total * 100
    return (f'<div style="position:absolute;bottom:0;left:0;right:0;padding:12px 28px 16px;z-index:10;display:flex;align-items:center;gap:10px;">'
            f'<div style="flex:1;height:3px;background:rgba(0,0,0,0.07);border-radius:2px;overflow:hidden;"><div style="height:100%;width:{pct}%;background:{GOLD};border-radius:2px;"></div></div>'
            f'<span class="sans" style="font-size:11px;color:rgba(0,0,0,0.3);font-weight:500;">{i+1}/{total}</span></div>')


def arrow():
    return ('<div style="position:absolute;right:0;top:0;bottom:0;width:44px;z-index:9;display:flex;align-items:center;justify-content:center;background:linear-gradient(to right,transparent,rgba(0,0,0,0.04));">'
            '<svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M9 6l6 6-6 6" stroke="rgba(0,0,0,0.25)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def signature():
    return (f'<img src="{SIG}" style="position:absolute;left:50%;transform:translateX(-50%);bottom:30px;width:250px;'
            f'opacity:{SIG_OPACITY};z-index:1;pointer-events:none;">')


def tag(t):
    return f'<span class="sans" style="display:inline-block;font-size:10px;font-weight:600;letter-spacing:2.2px;color:{GOLD};margin-bottom:12px;">{t}</span>'


def h(t, size=27):
    return f'<h2 class="serif" style="font-size:{size}px;font-weight:700;letter-spacing:-0.4px;line-height:1.18;color:{INK};margin:0 0 12px;">{t}</h2>'


def p(t, size=13.5, mb=0, color=BODY):
    return f'<p class="sans" style="font-size:{size}px;line-height:1.55;color:{color};margin:0 0 {mb}px;">{t}</p>'


def big(t, size=58, color=GOLD):
    return f'<div class="serif" style="font-size:{size}px;font-weight:700;line-height:1;color:{color};letter-spacing:-1px;margin-bottom:6px;white-space:nowrap;">{t}</div>'


def sub(t):
    return f'<div class="sans" style="font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:{MUTED};margin-bottom:14px;">{t}</div>'


def row(icon, title, desc=""):
    d = f'<div class="sans" style="font-size:12px;line-height:1.45;color:{MUTED};">{desc}</div>' if desc else ""
    return (f'<div style="display:flex;align-items:flex-start;gap:12px;padding:8px 0;border-bottom:1px solid {LINE};">'
            f'<span class="serif" style="color:{GOLD};font-size:15px;min-width:18px;text-align:center;font-weight:700;">{icon}</span>'
            f'<div><div class="sans" style="font-size:13.5px;font-weight:600;color:{INK};">{title}</div>{d}</div></div>')


def step(n, title, desc):
    return (f'<div style="display:flex;align-items:flex-start;gap:14px;padding:9px 0;border-bottom:1px solid {LINE};">'
            f'<span class="serif" style="font-size:24px;color:{GOLD};min-width:32px;line-height:1;">{n:02d}</span>'
            f'<div><div class="sans" style="font-size:13.5px;font-weight:600;color:{INK};">{title}</div>'
            f'<div class="sans" style="font-size:12px;line-height:1.45;color:{MUTED};">{desc}</div></div></div>')


def note(t):
    return (f'<div style="margin-top:12px;padding:10px 12px;border-left:3px solid {GOLD};background:#F4F4F4;border-radius:0 8px 8px 0;">'
            f'<p class="sans" style="font-size:12px;line-height:1.45;color:{BODY};margin:0;">{t}</p></div>')


def source(t):
    return f'<p class="sans" style="font-size:9.5px;color:{MUTED};margin:10px 0 0;">{t}</p>'


def button(t):
    return (f'<div class="sans" style="display:inline-block;margin-top:16px;padding:11px 26px;background:{INK};color:#fff;'
            f'font-weight:600;font-size:13.5px;border-radius:28px;border:2px solid {GOLD};">{t}</div>')


# ---------- versão básica: sem seta, sem barra, sem linhas e caixas ----------
SIG_OPACITY = 0.7


def progress(i, total):
    return ""


def arrow():
    return ""


def tag(t):
    return f'<div class="sans" style="font-size:11px;letter-spacing:1px;color:{MUTED};margin-bottom:10px;">{t}</div>'


def row(icon, title, desc=""):
    d = f' <span style="color:{MUTED};">({desc})</span>' if desc else ""
    return f'<p class="sans" style="font-size:14px;line-height:1.5;color:{INK};margin:0 0 6px;">{title}{d}</p>'


def step(n, title, desc):
    return (f'<p class="sans" style="font-size:14px;line-height:1.5;color:{INK};margin:0 0 10px;">'
            f'<b>{n}. {title}</b><br><span style="color:{MUTED};font-size:13px;">{desc}</span></p>')


def note(t):
    return f'<p class="sans" style="font-size:12.5px;line-height:1.5;color:{MUTED};margin:12px 0 0;">{t}</p>'


def button(t):
    return f'<p class="sans" style="font-size:15px;font-weight:700;color:{INK};margin:16px 0 0;">{t}</p>'


def page(title, caption, slides):
    total = len(slides)
    parts = []
    for i, (align, body) in enumerate(slides):
        ta = "center" if align == "center" else "left"
        ai = "center" if align == "center" else "stretch"
        parts.append(
            '<div class="slide" style="background:#FFFFFF;">'
            + signature()
            + f'<div style="position:absolute;top:0;left:0;right:0;bottom:112px;display:flex;flex-direction:column;justify-content:center;align-items:{ai};text-align:{ta};padding:0 44px 0 36px;z-index:2;">{body}</div>'
            + progress(i, total) + ("" if i == total - 1 else arrow()) + '</div>')
    dots = "".join(f'<span class="dot{" on" if i == 0 else ""}"></span>' for i in range(total))
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Work+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;padding:24px 12px;background:#e9e6df;display:flex;justify-content:center;font-family:'Libre Baskerville',serif}}
.serif{{font-family:'Libre Baskerville',serif}} .sans{{font-family:'Libre Baskerville',serif}}
.ig-frame{{width:420px;background:#fff;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.12);overflow:hidden}}
.ig-header{{padding:12px;font-size:13px;font-weight:600}} .ig-header small{{display:block;font-weight:400;font-size:11px;color:#888}}
.carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;touch-action:pan-y}}
.carousel-track{{display:flex;height:100%;transition:transform .35s ease}}
.slide{{width:420px;min-width:420px;height:525px;position:relative;overflow:hidden}}
.ig-dots{{display:flex;justify-content:center;gap:4px;padding:10px 0}}
.dot{{width:6px;height:6px;border-radius:50%;background:#cfcfcf}} .dot.on{{background:#3897f0}}
.ig-actions{{display:none}}
.ig-caption{{padding:0 12px 14px;font-size:13px;line-height:1.45}}
</style></head><body>
<div class="ig-frame">
  <div class="ig-header">{HANDLE}<small>Mogi das Cruzes, SP</small></div>
  <div class="carousel-viewport"><div class="carousel-track">{''.join(parts)}</div></div>
  <div class="ig-dots">{dots}</div>
  <div class="ig-actions"></div>
  <div class="ig-caption"><b>{HANDLE}</b> {caption}</div>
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


def faixa(valor, renda, entrada, parcela, extra=""):
    return ("left",
            tag(f"IMÓVEL DE {valor}")
            + sub("renda familiar necessária")
            + big(f'{renda}<span style="font-size:22px;letter-spacing:0;"> /mês</span>', 52)
            + '<div style="height:8px"></div>'
            + row("•", f"Entrada: {entrada}", "20% do valor do imóvel")
            + row("•", f"1ª parcela: cerca de {parcela}", "30 anos, tabela SAC")
            + extra)


# ===================== CARROSSEL 4 — RENDA =====================
c4 = [
    ("left",
     tag("SIMULAÇÃO 2026")
     + h("Quanto você precisa ganhar para comprar um imóvel de R$&nbsp;300, 500 ou 800 mil?", 28)
     + p("Arrasta e descobre em qual faixa você está 👉", 14)),

    ("left",
     tag("ANTES DOS NÚMEROS")
     + h("A regra dos 30%")
     + big("30%", 64)
     + p("Em geral, o banco só aprova o financiamento se a parcela couber em até 30% da renda bruta da família.", 14, 8)
     + p("Ou seja: quem decide o valor do seu imóvel é a sua renda, não só a entrada.", 14, 0, INK)),

    ("left",
     tag("COMO FIZ A CONTA")
     + h("As premissas")
     + row("1", "Entrada de 20%")
     + row("2", "Financiamento em 30 anos", "360 meses, tabela SAC")
     + row("3", "Juros de 10,26% ao ano", "taxa “a partir de” da Caixa")
     + note("Simulação ilustrativa. Não inclui TR, seguros e taxas — a parcela real pode ser um pouco maior.")),

    faixa("R$&nbsp;300 MIL", "R$&nbsp;8.800", "R$&nbsp;60&nbsp;mil", "R$&nbsp;2.630",
          note("<b>Dica:</b> aqui você pode se encaixar no Minha Casa Minha Vida (Faixa 3: renda até R$&nbsp;9.600, imóvel até R$&nbsp;400&nbsp;mil), com juros menores. Aí a renda exigida cai.")),

    faixa("R$&nbsp;500 MIL", "R$&nbsp;14.600", "R$&nbsp;100&nbsp;mil", "R$&nbsp;4.380"),

    faixa("R$&nbsp;800 MIL", "R$&nbsp;23.400", "R$&nbsp;160&nbsp;mil", "R$&nbsp;7.010"),

    ("left",
     tag("COMO CHEGAR LÁ")
     + h("A renda não fecha? Tem saída.")
     + step(1, "Compor renda", "Some a renda do cônjuge ou de um familiar.")
     + step(2, "Dar uma entrada maior", "Use FGTS e economias para financiar menos.")
     + step(3, "Esticar o prazo ou usar o MCMV", "Até R$&nbsp;600&nbsp;mil, as condições do programa podem baixar a parcela.")),

    ("center",
     h("Quer saber o valor exato pra sua renda?", 26)
     + p("Me chama no direct que eu faço a simulação com você. Apartamentos, casas e terrenos em Mogi das Cruzes e no Alto Tietê.", 13.5)
     + button(f"Siga @{HANDLE}")),
]

# ===================== CARROSSEL 5 — RETROSPECTIVA =====================
c5 = [
    ("left",
     tag("RETROSPECTIVA 2026")
     + h("5 fatos que mudaram o mercado imobiliário este ano", 30)
     + p("O 4º afeta direto quem vai comprar em 2027 👉", 14)),

    ("left",
     tag("FATO 1 · A CLASSE MÉDIA ENTROU NO MCMV")
     + big("R$&nbsp;600&nbsp;mil", 50)
     + p("Em março foi criada a Faixa 4: famílias com renda de até R$&nbsp;13&nbsp;mil por mês podem comprar imóvel de até R$&nbsp;600&nbsp;mil com as condições do programa.", 13.5, 8)
     + p("A Faixa 3 também subiu, para imóveis de até R$&nbsp;400&nbsp;mil.", 13.5, 0, INK)
     + source("Fonte: Ministério das Cidades / Conselho Curador do FGTS")),

    ("left",
     tag("FATO 2 · O MCMV BATEU RECORDE")
     + big("58,6%", 60)
     + p("dos lançamentos residenciais do país no 3º trimestre foram do Minha Casa Minha Vida — o maior patamar da história do programa.", 13.5, 8)
     + p("E desde abril o Banco do Brasil também opera o programa: não é mais só a Caixa.", 13.5, 0, INK)
     + source("Fonte: CBIC")),

    ("left",
     tag("FATO 3 · A SELIC PAROU DE CAIR")
     + big("13,75%", 60)
     + p("Em 4 de novembro, o Copom manteve a Selic e interrompeu uma sequência de 5 cortes seguidos. O motivo: expectativa de inflação em alta.", 13.5, 8)
     + p("Próxima decisão: 9 de dezembro.", 13.5, 0, INK)
     + source("Fonte: Banco Central")),

    ("left",
     tag("FATO 4 · A POUPANÇA SECOU")
     + big("R$&nbsp;60,8&nbsp;bi", 50)
     + p("saíram da poupança até outubro — e ela é a principal fonte do financiamento imobiliário.", 13.5, 8)
     + p("Resultado: Bradesco, Itaú e Santander subiram os juros, e a Caixa confirmou em novembro que estuda subir também.", 13.5, 0, INK)
     + source("Fonte: Abecip / Banco Central / Caixa")),

    ("left",
     tag("FATO 5 · MESMO ASSIM, O CRÉDITO CRESCEU")
     + big("R$&nbsp;15,1&nbsp;bi", 50)
     + p("em financiamentos com recursos da poupança só em outubro — alta de 11,1% sobre setembro.", 13.5, 8)
     + p("Ou seja: mesmo com juros altos, muita gente continua comprando.", 13.5, 0, INK)
     + source("Fonte: Abecip")),

    ("center",
     h("2027 vai começar diferente. Você vai estar preparado?", 25)
     + p("Siga o perfil: no próximo post eu mostro o que esperar do mercado em 2027 e o que fazer para comprar seu imóvel em Mogi das Cruzes e no Alto Tietê.", 13.5)
     + button(f"Siga @{HANDLE}")),
]

# ===================== CARROSSEL 1 — JUROS DA CAIXA =====================
c1 = [
    ("left",
     tag("MERCADO IMOBILIÁRIO · NOV/2026")
     + h("A Caixa pode subir os juros do financiamento.", 30)
     + p("Bradesco, Itaú e Santander já subiram. Arrasta e veja o que muda no bolso de quem vai comprar imóvel 👉", 14)),

    ("left",
     tag("O QUE ACONTECEU")
     + h("A Caixa confirmou que está estudando a alta.")
     + row("", "<b>13 de novembro:</b> a vice-presidente de Habitação, Inês Magalhães, confirmou o estudo no balanço do 3º trimestre.")
     + row("", "<b>Sem data e sem percentual:</b> ainda não há anúncio oficial. Por enquanto, as taxas seguem as mesmas.")
     + row("", "<b>Por que importa:</b> a Caixa responde por cerca de 70% do financiamento habitacional do país.")
     + source("Fonte: InfoImóveis, TV Sim Brasil (13/11/2026)")),

    ("left",
     tag("POR QUE ISSO ESTÁ ACONTECENDO")
     + big("R$&nbsp;60,8&nbsp;bi", 52)
     + p("saíram da poupança em 2026 (saques líquidos até outubro). Só em outubro foram R$&nbsp;7,6&nbsp;bi.", 14, 10)
     + p("<b>Traduzindo:</b> menos dinheiro na poupança = banco precisa buscar recurso mais caro no mercado. E esse custo chega na sua parcela.", 14)
     + source("Fonte: Abecip / Banco Central")),

    ("left",
     tag("NA PRÁTICA, QUANTO PESA?")
     + h("+1 ponto nos juros num financiamento de R$&nbsp;320&nbsp;mil", 24)
     + row("", "<b>Com 10,26% ao ano:</b> 1ª parcela de R$&nbsp;3.504")
     + row("", "<b>Com 11,26% ao ano:</b> 1ª parcela de R$&nbsp;3.747")
     + '<div style="height:8px"></div>'
     + big("+ R$&nbsp;243", 46)
     + p("por mês logo na primeira parcela, e cerca de <b>R$&nbsp;44&nbsp;mil a mais em juros</b> nos 30 anos.", 14)
     + note("Simulação ilustrativa: SAC, 360 meses, sem TR, seguros e taxas.")),

    ("left",
     tag("QUEM É AFETADO")
     + h("Nem todo mundo vai sentir igual.")
     + row("", "<b>Financiamento SBPE (poupança):</b> é a linha em discussão, a mais usada para imóveis fora do Minha Casa Minha Vida.")
     + row("", "<b>Minha Casa Minha Vida:</b> usa recursos do FGTS e tem taxas próprias, definidas pelo programa.")
     + row("", "<b>Quem já assinou:</b> contrato com taxa fixa não muda. A alta vale para novos financiamentos.")),

    ("left",
     tag("O QUE FAZER AGORA")
     + h("Vai comprar nos próximos meses?")
     + step(1, "Simule agora", "A taxa vale a partir da assinatura do contrato. Saber seu número hoje evita surpresa.")
     + step(2, "Organize entrada e FGTS", "Quanto maior a entrada, menos juros no total.")
     + step(3, "Compare o CET, não só a taxa", "O Custo Efetivo Total inclui seguros e tarifas. É ele que mostra o preço real.")),

    ("center",
     h("O mercado imobiliário explicado de um jeito fácil.", 26)
     + p("Toda semana eu trago o que mudou no mercado imobiliário e o que isso significa pra quem quer comprar em Mogi das Cruzes e no Alto Tietê.", 13.5)
     + button(f"Siga @{HANDLE}")),
]

# ===================== CARROSSEL 2 — SELIC =====================
c2 = [
    ("left",
     tag("COPOM · DECISÃO DE NOVEMBRO")
     + big("13,75%", 72)
     + h("A Selic parou de cair. E agora, compro ou espero?", 27)
     + p("Arrasta pra entender o que isso muda no seu financiamento 👉", 14)),

    ("left",
     tag("O QUE ACONTECEU")
     + h("O Banco Central pisou no freio.")
     + row("", "<b>4 de novembro:</b> o Copom manteve a Selic em 13,75% ao ano.")
     + row("", "<b>Fim de uma sequência:</b> interrompeu o ciclo de cortes que vinha de cinco reuniões seguidas.")
     + row("", "<b>O motivo:</b> a expectativa de inflação subiu, para 5,2% em 2026 e 4,8% em 2027 (Boletim Focus).")
     + source("Fonte: Seu Dinheiro / Banco Central")),

    ("left",
     tag("COMO A SELIC CHEGA NA SUA PARCELA")
     + h("Um efeito dominó em 3 passos")
     + step(1, "Selic alta", "O dinheiro fica mais caro para todo mundo, inclusive para os bancos.")
     + step(2, "A poupança perde dinheiro", "As pessoas tiram dinheiro da poupança, que é a fonte do crédito imobiliário.")
     + step(3, "O financiamento encarece", "Com menos recurso barato, os bancos sobem as taxas. É o que já está acontecendo.")),

    ("left",
     tag("ANOTE NA AGENDA")
     + big("9 de dezembro", 44)
     + p("Última reunião do Copom em 2026. O mercado projeta a Selic entre 13,50% e 13,75% no fim do ano, ou seja, pouca chance de alívio rápido.", 14, 10)
     + p("<b>Leitura:</b> os juros do financiamento não devem cair de forma relevante nas próximas semanas.", 14)),

    ("left",
     tag("MITO × REALIDADE")
     + h("“Vou esperar os juros caírem pra comprar.”", 25)
     + row("", "<b>1. Enquanto espera, você paga aluguel.</b> Dinheiro que não vira patrimônio.")
     + row("", "<b>2. Quando os juros caem, a procura sobe.</b> E com mais gente comprando, o preço dos imóveis tende a subir junto.")
     + row("", "<b>3. Dá pra renegociar depois.</b> Se as taxas caírem, a portabilidade leva o financiamento para outro banco com juros menores.")),

    ("center",
     h("Quer saber o momento certo pra você?", 26)
     + p("Cada caso é um caso. Siga o perfil e me chama no direct: eu te ajudo a fazer as contas antes de decidir.", 13.5)
     + button(f"Siga @{HANDLE}")),
]

# ===================== CARROSSEL 3 — MCMV =====================
c3 = [
    ("left",
     tag("RECORDE · 3º TRIMESTRE 2026")
     + big("58,6%", 76)
     + h("dos lançamentos residenciais do país são Minha Casa Minha Vida.", 25)
     + p("O maior patamar da história do programa. Veja por que isso pode ser a sua porta de entrada 👉", 14)),

    ("left",
     tag("O QUE ISSO SIGNIFICA")
     + h("As construtoras estão apostando em você.")
     + p("Mais da metade dos novos imóveis do Brasil já nasce dentro das regras do MCMV. Mais oferta = mais opções de planta, bairro e preço.", 14, 10)
     + p("<b>2.024 moradias</b> começaram a ser construídas em 12 cidades só entre 1º e 16 de novembro.", 14)
     + source("Fonte: CBIC / levantamento divulgado em 23/11/2026")),

    ("left",
     tag("AS FAIXAS DE 2026")
     + h("Em qual faixa você está?")
     + row("", "<b>Faixa 1:</b> renda até R$&nbsp;3.200")
     + row("", "<b>Faixa 2:</b> renda até R$&nbsp;5.000")
     + row("", "<b>Faixa 3:</b> renda até R$&nbsp;9.600, imóvel até R$&nbsp;400&nbsp;mil")
     + row("", "<b>Faixa 4:</b> renda até R$&nbsp;13.000, imóvel até R$&nbsp;600&nbsp;mil")
     + note("Renda bruta familiar mensal.")
     + source("Fonte: Ministério das Cidades (Portaria MCID nº 333/2026) / Conselho Curador do FGTS")),

    ("left",
     tag("A GRANDE MUDANÇA")
     + h("A classe média entrou no programa.")
     + big("R$&nbsp;600&nbsp;mil", 52)
     + p("é o teto do imóvel na Faixa 4, para famílias com renda de até R$&nbsp;13&nbsp;mil por mês.", 14, 10)
     + p("<b>Na prática:</b> apartamentos e casas que antes ficavam de fora agora podem ter as condições do programa.", 14)),

    ("left",
     tag("MAIS CONCORRÊNCIA")
     + h("Não é mais só a Caixa.")
     + row("", "<b>O Banco do Brasil também opera:</b> desde abril de 2026, o MCMV pode ser contratado no BB.")
     + row("", "<b>Por que isso é bom:</b> com dois bancos disputando cliente, vale comparar condições e atendimento antes de fechar.")
     + row("", "<b>Fora do alvo da alta:</b> o MCMV usa FGTS, não é a linha que a Caixa estuda encarecer.")),

    ("left",
     tag("CHECKLIST ANTES DE COMEÇAR")
     + h("3 coisas pra ver hoje")
     + step(1, "Some a renda bruta da família", "É ela que define sua faixa e o valor máximo do imóvel.")
     + step(2, "Confira se você se enquadra", "Em geral, quem já tem imóvel residencial no nome não pode participar.")
     + step(3, "Separe os documentos", "RG, CPF, comprovantes de renda e de residência, extrato do FGTS.")),

    ("center",
     h("Procurando imóvel em Mogi das Cruzes?", 26)
     + p("Apartamentos, casas e terrenos de até R$&nbsp;1&nbsp;milhão no Alto Tietê. Siga o perfil e me chama no direct pra simular o seu.", 13.5)
     + button(f"Siga @{HANDLE}")),
]

CAP1 = "A Caixa estuda subir os juros do financiamento imobiliário. Salva esse post e manda pra quem está pensando em comprar 🏠"
CAP2 = "Selic travada em 13,75%. Compro agora ou espero? Arrasta até o final 👉"
CAP3 = "Minha Casa Minha Vida bateu recorde: 58,6% dos lançamentos do país. Você se encaixa em alguma faixa? 👇"

def cta(t, txt):
    return ("center", h(t, 26) + p(txt, 13.5) + button(f"Siga @{HANDLE}"))


# ===================== CARROSSEL 6 — O QUE ESPERAR DE 2027 =====================
c6 = [
    ("left",
     tag("MERCADO IMOBILIÁRIO · PREVISÕES")
     + h("O que esperar do mercado imobiliário em 2027", 30)
     + p("Juros, crédito e Minha Casa Minha Vida: o que muda pra quem quer comprar 👉", 14)),

    ("left",
     tag("1 · JUROS")
     + big("12,75%", 64)
     + p("é a Selic que o mercado projeta para o fim de 2027. Hoje ela está em 13,75%.", 14, 10)
     + p("<b>Leitura:</b> a expectativa é de queda, mas lenta. O financiamento não deve ficar barato de uma hora pra outra.", 14)
     + source("Fonte: Boletim Focus / Banco Central (novembro de 2026)")),

    ("left",
     tag("2 · CRÉDITO")
     + big("R$ 411 bi", 56)
     + p("é quanto o crédito imobiliário deve fechar em 2026, alta de cerca de 25% sobre 2025.", 14, 10)
     + p("Para 2027, a Abecip ainda não tem projeção, e o setor fala em <b>mais cautela</b>.", 14)
     + source("Fonte: Abecip")),

    ("left",
     tag("3 · DE ONDE VEM O DINHEIRO")
     + h("O financiamento está mudando de fonte.")
     + p("A poupança, que sempre bancou o crédito imobiliário, está perdendo dinheiro. Os bancos passam a usar mais títulos como LCI, LIG e CRI.", 14, 10)
     + p("<b>Na prática:</b> as taxas ficam mais ligadas aos juros do mercado. Quando a Selic cai, o financiamento tende a cair junto, e vice-versa.", 14)),

    ("left",
     tag("4 · MINHA CASA MINHA VIDA")
     + h("O programa segue como a porta de entrada.")
     + p("Com a Faixa 4, famílias com renda de até R$&nbsp;13&nbsp;mil podem comprar imóvel de até R$&nbsp;600&nbsp;mil.", 14, 10)
     + p("Como o MCMV usa recursos do FGTS, ele depende menos da poupança. É a linha que tende a sentir menos a alta de juros.", 14)),

    ("left",
     tag("O QUE FAZER")
     + h("Vai comprar em 2027?")
     + step(1, "Organize a entrada agora", "Quanto mais você junta, menos depende dos juros.")
     + step(2, "Veja se você se encaixa no MCMV", "Pode ser a condição mais vantajosa do ano.")
     + step(3, "Não fique esperando o juro ideal", "Se as taxas caírem depois, dá pra levar o financiamento para outro banco (portabilidade).")),

    cta("Quer se preparar para comprar em 2027?",
        "Siga o perfil e me chama no direct. Eu te ajudo a montar o plano para o seu imóvel em Mogi das Cruzes e no Alto Tietê."),
]

# ===================== CARROSSEL 7 — 5 ERROS =====================
c7 = [
    ("left",
     tag("FINANCIAMENTO IMOBILIÁRIO")
     + h("5 erros que fazem o banco negar seu financiamento", 30)
     + p("O 3º é o mais comum, e quase ninguém percebe 👉", 14)),

    ("left",
     tag("ERRO 1")
     + h("Nome sujo ou score baixo")
     + p("Dívida atrasada, protesto ou nome negativado costumam travar a aprovação logo na análise de crédito.", 14, 10)
     + p("<b>Faça antes:</b> consulte seu CPF e negocie as pendências antes de procurar o imóvel.", 14)),

    ("left",
     tag("ERRO 2")
     + h("Parcela acima de 30% da renda")
     + p("Em geral, o banco só aprova se a parcela couber em até 30% da renda bruta da família.", 14, 10)
     + p("<b>Faça antes:</b> simule e escolha um imóvel que caiba nessa conta, ou componha renda com mais alguém.", 14)),

    ("left",
     tag("ERRO 3")
     + h("Renda que você não consegue comprovar")
     + p("Quem é autônomo ou recebe parte por fora muitas vezes ganha o suficiente, mas não consegue provar no papel.", 14, 10)
     + p("<b>Faça antes:</b> organize extratos, declaração de imposto de renda e pró-labore. O banco só considera o que está comprovado.", 14)),

    ("left",
     tag("ERRO 4")
     + h("Renda já comprometida com outras dívidas")
     + p("Parcela de carro, empréstimo e cartão entram na conta. Se boa parte da renda já está presa, sobra pouco para o imóvel.", 14, 10)
     + p("<b>Faça antes:</b> quite ou reduza as dívidas menores antes de pedir o financiamento.", 14)),

    ("left",
     tag("ERRO 5")
     + h("Imóvel com documentação irregular")
     + p("Não é só você que passa pela análise: o imóvel também. Matrícula com pendência, construção não averbada ou falta de habite-se podem barrar o crédito.", 14, 10)
     + p("<b>Faça antes:</b> peça a matrícula atualizada antes de fechar negócio.", 14)),

    cta("Quer saber se seu financiamento seria aprovado?",
        "Me chama no direct que eu te ajudo a fazer a análise antes de você ir ao banco. Siga o perfil para mais dicas."),
]

# ===================== CARROSSEL 8 — ALUGUEL x FINANCIAMENTO =====================
c8 = [
    ("left",
     tag("COMPARAÇÃO")
     + h("Aluguel ou financiamento: a conta que ninguém te mostra", 30)
     + p("Fiz as contas com um imóvel de R$&nbsp;400&nbsp;mil 👉", 14)),

    ("left",
     tag("O CENÁRIO")
     + h("Mesmo imóvel, duas escolhas")
     + row("", "<b>Imóvel:</b> R$&nbsp;400&nbsp;mil")
     + row("", "<b>Alugando:</b> cerca de 0,45% do valor por mês")
     + row("", "<b>Comprando:</b> entrada de R$&nbsp;80&nbsp;mil e financiamento de R$&nbsp;320&nbsp;mil em 30 anos (SAC, 10,26% ao ano)")
     + note("Simulação ilustrativa, sem TR, seguros, taxas e condomínio.")),

    ("left",
     tag("OPÇÃO A · ALUGAR")
     + big("R$&nbsp;1.800", 56)
     + p("por mês de aluguel, e sobe todo ano com o reajuste.", 14, 10)
     + p("Em 30 anos, são <b>mais de R$&nbsp;648&nbsp;mil</b> pagos, sem contar os reajustes.", 14, 10)
     + p("<b>No fim:</b> o imóvel continua sendo de outra pessoa.", 14)),

    ("left",
     tag("OPÇÃO B · FINANCIAR")
     + big("R$&nbsp;3.504", 56)
     + p("é a 1ª parcela. Na tabela SAC, ela cai todo mês:", 14, 8)
     + row("", "<b>Ano 11:</b> cerca de R$&nbsp;2.630")
     + row("", "<b>Ano 21:</b> cerca de R$&nbsp;1.760")
     + p("<b>No fim:</b> o imóvel é seu.", 14)),

    ("left",
     tag("O VEREDITO")
     + h("Depende do seu momento.")
     + p("No começo, o aluguel pesa menos no bolso. Mas a parcela do financiamento cai com o tempo, enquanto o aluguel só sobe.", 14, 10)
     + step(1, "Comprar faz sentido se…", "você vai ficar no imóvel 5 anos ou mais, tem a entrada e a parcela cabe em 30% da renda.")
     + step(2, "Alugar faz sentido se…", "você pode mudar de cidade em breve ou ainda está juntando a entrada.")),

    cta("Quer fazer essa conta com os seus números?",
        "Me chama no direct que eu simulo com o seu aluguel e a sua renda. Siga o perfil para mais comparações como essa."),
]

# ===================== CARROSSEL 9 — FGTS =====================
c9 = [
    ("left",
     tag("FGTS NA COMPRA DO IMÓVEL")
     + h("4 jeitos de usar o FGTS para comprar seu imóvel", 30)
     + p("O 2º e o 3º quase ninguém usa 👉", 14)),

    ("left",
     tag("JEITO 1")
     + h("Dar de entrada")
     + p("O uso mais conhecido: o saldo do FGTS entra como parte da entrada, ou até como o pagamento total do imóvel.", 14, 10)
     + p("<b>Vantagem:</b> você financia menos e paga menos juros.", 14)),

    ("left",
     tag("JEITO 2")
     + h("Amortizar o saldo devedor")
     + p("Já financiou? Dá pra usar o FGTS para abater parte da dívida, em geral a cada 2 anos.", 14, 10)
     + p("<b>Vantagem:</b> você escolhe reduzir o valor da parcela ou o prazo do financiamento.", 14)),

    ("left",
     tag("JEITO 3")
     + h("Pagar parte das parcelas")
     + p("O FGTS pode cobrir até 80% do valor de 12 parcelas seguidas.", 14, 10)
     + p("<b>Vantagem:</b> alivia o orçamento durante um ano inteiro.", 14)),

    ("left",
     tag("JEITO 4")
     + h("Quitar o financiamento")
     + p("Se o saldo do FGTS for suficiente, ele pode liquidar de vez o que falta pagar.", 14, 10)
     + p("<b>Vantagem:</b> acabou a parcela.", 14)),

    ("left",
     tag("REGRAS PRINCIPAIS")
     + h("Quem pode usar")
     + row("", "Pelo menos 3 anos de trabalho com carteira assinada, somando todos os empregos")
     + row("", "Não ter outro imóvel na cidade onde mora ou trabalha")
     + row("", "Não ter outro financiamento ativo no Sistema Financeiro da Habitação")
     + row("", "O imóvel precisa ser residencial e para sua moradia")
     + note("As regras completas estão no site da Caixa.")),

    cta("Quer saber quanto do seu FGTS dá pra usar?",
        "Me chama no direct que eu te ajudo a encaixar o FGTS na compra do seu imóvel em Mogi das Cruzes. Siga o perfil."),
]

# ===================== CARROSSEL 10 — TERRENO x APARTAMENTO =====================
c10 = [
    ("left",
     tag("COMPARAÇÃO")
     + h("Terreno ou apartamento: o que vale mais a pena em Mogi?", 30)
     + p("Prós, contras e o veredito no final 👉", 14)),

    ("left",
     tag("TERRENO · PRÓS")
     + h("Liberdade pra construir do seu jeito")
     + row("", "Você define a planta e o tamanho da casa")
     + row("", "Sem taxa de condomínio (fora de loteamento fechado)")
     + row("", "Dá pra construir aos poucos, conforme o orçamento")
     + row("", "Pode valorizar junto com o crescimento do bairro")),

    ("left",
     tag("TERRENO · CONTRAS")
     + h("Exige tempo e planejamento")
     + row("", "Você só mora depois que a obra termina")
     + row("", "A obra tem custos extras: projeto, aprovação, materiais e mão de obra")
     + row("", "Precisa de mais atenção com a documentação e com a construção")),

    ("left",
     tag("APARTAMENTO · PRÓS")
     + h("Pronto para morar")
     + row("", "Você muda assim que pega as chaves")
     + row("", "Segurança e, em muitos casos, área de lazer")
     + row("", "Financiamento mais simples e pode entrar no Minha Casa Minha Vida")),

    ("left",
     tag("APARTAMENTO · CONTRAS")
     + h("Menos liberdade")
     + row("", "Condomínio todo mês")
     + row("", "Menos espaço, normalmente sem quintal")
     + row("", "Regras do condomínio para reforma, pets e barulho")),

    ("left",
     tag("O VEREDITO")
     + h("Depende do seu plano.")
     + step(1, "Escolha o apartamento se…", "é sua primeira compra, você quer morar logo ou usar o MCMV.")
     + step(2, "Escolha o terreno se…", "você tem tempo, quer a casa do seu jeito ou pensa em investir.")),

    cta("Terreno ou apartamento em Mogi das Cruzes?",
        "Eu trabalho com os dois. Me chama no direct que eu te mostro as opções que cabem no seu bolso. Siga o perfil."),
]

# ===================== CARROSSEL 11 — DOCUMENTOS =====================
c11 = [
    ("left",
     tag("ANTES DE COMPRAR")
     + h("Peça estes documentos antes de fechar negócio (ou pode perder dinheiro)", 28)
     + p("Salva esse post para usar na hora da compra 👉", 14)),

    ("left",
     tag("DOCUMENTO 1")
     + h("Matrícula atualizada do imóvel")
     + p("Tirada no Cartório de Registro de Imóveis. Mostra quem é o dono de verdade e se há penhora, hipoteca ou outra pendência.", 14, 10)
     + p("<b>Atenção:</b> peça uma recente, de no máximo 30 dias.", 14)),

    ("left",
     tag("DOCUMENTO 2")
     + h("Certidões do vendedor")
     + p("Certidões de ações cíveis, trabalhistas, federais e de protesto em nome de quem está vendendo.", 14, 10)
     + p("<b>Por quê:</b> se o vendedor tiver dívidas grandes, a venda pode ser questionada na Justiça depois.", 14)),

    ("left",
     tag("DOCUMENTO 3")
     + h("IPTU em dia")
     + p("Peça a certidão negativa de débitos de IPTU na prefeitura.", 14, 10)
     + p("<b>Por quê:</b> dívida de IPTU acompanha o imóvel. Se ficar atrasada, quem compra pode acabar pagando.", 14)),

    ("left",
     tag("DOCUMENTO 4")
     + h("Condomínio quitado")
     + p("Se for apartamento ou condomínio, peça a declaração de quitação assinada pelo síndico ou pela administradora.", 14, 10)
     + p("<b>Por quê:</b> a dívida de condomínio também passa para o novo dono.", 14)),

    ("left",
     tag("DOCUMENTO 5")
     + h("Habite-se ou loteamento regular")
     + p("<b>Casa:</b> a construção precisa estar averbada na matrícula, com habite-se.", 14, 8)
     + p("<b>Terreno:</b> confira se o loteamento está registrado e aprovado pela prefeitura.", 14, 10)
     + p("Sem isso, o banco pode nem financiar.", 14)),

    ("left",
     tag("NÃO ESQUEÇA")
     + h("Separe dinheiro para os custos da compra")
     + p("Além do valor do imóvel, você paga o ITBI (imposto municipal), a escritura e o registro em cartório.", 14, 10)
     + p("<b>Em geral:</b> reserve de 3% a 5% do valor do imóvel para essas despesas.", 14)),

    cta("Quer comprar com segurança?",
        "Na Reis Imóveis a gente confere toda a documentação antes de você assinar. Me chama no direct e siga o perfil."),
]

CAP6 = "O que esperar do mercado imobiliário em 2027? Juros, crédito e MCMV num só post. Salva pra consultar depois 📌"
CAP7 = "Financiamento negado? Na maioria das vezes é um desses 5 erros. Manda pra quem está querendo comprar 🏠"
CAP8 = "Aluguel ou financiamento? Fiz a conta com um imóvel de R$ 400 mil. E você, prefere qual? Comenta 👇"
CAP9 = "Seu FGTS pode fazer muito mais do que dar entrada. Salva esse post e confere os 4 jeitos 💰"
CAP10 = "Terreno ou apartamento em Mogi das Cruzes? Comenta qual você escolheria 👇"
CAP11 = "Antes de assinar, peça esses documentos. Salva esse post pra usar na hora da compra 📄"

CAP4 = "Salva esse post e descobre quanto você precisa ganhar pra comprar seu imóvel 🏠 Comenta “SIMULAR” que eu faço a conta da sua renda."
CAP5 = "2026 foi um ano de virada no mercado imobiliário. Qual desses 5 fatos você não sabia? Conta aqui 👇"

for name, title, cap, slides in [
    ("carrossel-1-juros.html", "Juros da Caixa", CAP1, c1),
    ("carrossel-2-selic.html", "Selic em Pausa", CAP2, c2),
    ("carrossel-3-mcmv.html", "Recorde do MCMV", CAP3, c3),
    ("carrossel-4-renda.html", "Renda para Comprar", CAP4, c4),
    ("carrossel-5-retrospectiva.html", "Retrospectiva 2026", CAP5, c5),
    ("carrossel-6-2027.html", "Mercado em 2027", CAP6, c6),
    ("carrossel-7-erros.html", "Erros no Financiamento", CAP7, c7),
    ("carrossel-8-aluguel.html", "Aluguel ou Financiamento", CAP8, c8),
    ("carrossel-9-fgts.html", "FGTS na Compra", CAP9, c9),
    ("carrossel-10-terreno-apto.html", "Terreno ou Apartamento", CAP10, c10),
    ("carrossel-11-documentos.html", "Documentos da Compra", CAP11, c11),
]:
    (ROOT / name).write_text(page(title, cap, slides), encoding="utf-8")
    print("ok", name, len(slides), "slides")
