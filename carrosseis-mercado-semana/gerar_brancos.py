"""Carrosséis 1 a 5 no padrão (fundo branco, fonte clássica, assinatura do Lucas quase transparente embaixo).

Uso: python3 gerar_brancos.py  ->  carrossel-1 a carrossel-5 (.html)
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
     h("Notícia do mercado, explicada sem economês.", 26)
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

CAP4 = "Salva esse post e descobre quanto você precisa ganhar pra comprar seu imóvel 🏠 Comenta “SIMULAR” que eu faço a conta da sua renda."
CAP5 = "2026 foi um ano de virada no mercado imobiliário. Qual desses 5 fatos você não sabia? Conta aqui 👇"

for name, title, cap, slides in [
    ("carrossel-1-juros.html", "Juros da Caixa", CAP1, c1),
    ("carrossel-2-selic.html", "Selic em Pausa", CAP2, c2),
    ("carrossel-3-mcmv.html", "Recorde do MCMV", CAP3, c3),
    ("carrossel-4-renda.html", "Renda para Comprar", CAP4, c4),
    ("carrossel-5-retrospectiva.html", "Retrospectiva 2026", CAP5, c5),
]:
    (ROOT / name).write_text(page(title, cap, slides), encoding="utf-8")
    print("ok", name, len(slides), "slides")
