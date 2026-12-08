"""Gera as páginas do site NoxIA a partir de partes compartilhadas."""
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent

LUA = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 2.8a9.3 9.3 0 1 0 6.7 15.8A7.6 7.6 0 0 1 14.5 2.8z" fill="#FFD54A"/></svg>'
WPP = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.6.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
SETA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def icone(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

ICONES = {
  'balao': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
  'agenda': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18"/>',
  'sino': '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
  'volta': '<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/>',
  'escudo': '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
  'voz': '<path d="M4 6h16M4 12h10M4 18h7"/>',
}

def head(titulo, desc, url):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://noxia.com.br/{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://noxia.com.br/{url}">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#160C2B">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="https://noxia.com.br/assets/og-noxia.jpg?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="NoxIA Gestão: sistema de gestão com IA">
<meta property="og:site_name" content="NoxIA">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://noxia.com.br/assets/og-noxia.jpg?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Unbounded:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<!-- Google tag (gtag.js): cole aqui o código do Google Ads/Analytics quando tiver -->
</head>
<body data-pagina="{url or 'inicio'}">
'''

def nav(sub, atual, links):
    itens = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if t == atual else ""}>{t}</a>' for t, h in links)
    return f'''<div class="wrap"><nav class="nav" aria-label="Principal">
<a class="marca" href="/"><img class="marca-icone" src="/assets/logo/noxia-lua-icone.png" alt="" width="44" height="44"><span><span class="marca-nome">Nox<span>IA</span></span><span class="marca-sub">{sub}</span></span></a>
<div class="menu">{itens}<a class="so-celular" href="https://painel.noxia.com.br">Área do cliente</a></div>
<div class="nav-acoes"><a class="link" href="https://painel.noxia.com.br">Área do cliente</a><a class="btn btn-amarelo" href="#" data-wpp="Olá! Vim pelo site da NoxIA e quero saber mais.">Falar no WhatsApp</a></div>
<button class="menu-botao" aria-label="Abrir menu" aria-expanded="false"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</nav></div>'''

CEU = '''<div class="ceu" aria-hidden="true"><img class="lua-img" src="/assets/logo/noxia-lua.webp" alt="">
<i class="estrela" style="left:7%;top:30%"></i><i class="estrela" style="left:22%;top:14%"></i><i class="estrela" style="left:41%;top:62%"></i>
<i class="estrela" style="left:55%;top:22%;background:#FFD54A"></i><i class="estrela" style="left:33%;top:82%"></i><i class="estrela" style="left:63%;top:78%"></i></div>'''

BALAO = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>'

RODAPE = f'''<footer class="rodape"><div class="wrap">
<div><span class="marca-nome">Nox<span style="color:#FFD54A">IA</span></span><p style="margin-top:6px">NoxIA é uma marca da GM Ventures LTDA · CNPJ 68.642.773/0001-05</p><p>© <span data-ano>2026</span> · Brasília/DF</p></div>
<div class="links"><a href="/">NoxIA Gestão</a><a href="/odonto">NoxIA Odonto</a><a href="/clinicas">Clínicas</a><a href="/secretaria">Outros negócios</a><a href="/agentes">Outros serviços</a><a href="/privacidade">Privacidade</a><a href="#" data-wpp="Olá! Vim pelo site da NoxIA.">Contato</a><a class="link-insta" href="https://www.instagram.com/n0x_ia/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>@n0x_ia</a></div>
</div></footer>
<a class="wpp-flutuante" href="#" data-wpp="Olá! Vim pelo site da NoxIA." aria-label="Falar no WhatsApp">{WPP}<span>Fale com a gente</span></a>
<script src="/assets/site.js"></script>
</body>
</html>
'''

WPP_FAIXA = f'''<div class="wpp-faixa"><div><h3>Tire suas dúvidas agora no WhatsApp</h3><p>Fale com a nossa equipe: mostramos o sistema, montamos o plano certo para você.</p></div><a class="btn btn-wpp" href="#" data-wpp="Olá! Vi os planos no site da NoxIA e quero tirar umas dúvidas.">{WPP} Chamar no WhatsApp</a></div>'''

def planos_html(planos, prefixo_btn):
    out = []
    rodape = '' if 'agentes' in prefixo_btn else WPP_FAIXA
    for p in planos:
        cls = 'plano plano-destaque' if p.get('destaque') else 'plano'
        btn = 'btn btn-amarelo' if p.get('destaque') else 'btn btn-roxo'
        etiqueta = f'<span class="etiqueta">{p.get("etiqueta", "Recomendado")}</span>' if p.get('destaque') else ''
        itens = ''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in p['itens'])
        out.append(f'''<article class="{cls}">{etiqueta}<h3 class="nome">{p['nome']}</h3><p class="para">{p['para']}</p>
<div>{p['preco']}</div><ul>{itens}</ul>
<a class="{btn}" href="#" data-wpp="Olá! Tenho interesse no plano {p['nome']}{prefixo_btn}.">{WPP} {p['botao']}</a></article>''')
    return '<div class="planos">' + ''.join(out) + '</div>' + rodape

def faq_html(faq):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q, r in faq) + '</div>'

def cta_mascote(titulo, texto, botao, balao='Oi! Posso ajudar?'):
    return f'''<section class="wrap cta-mascote" style="padding-top:60px;padding-bottom:100px">
<div class="faixa faixa-noite">
<div class="cta-texto"><h2>{titulo}</h2><p>{texto}</p>{botao}</div>
<div class="mascote" aria-hidden="true">
<img class="mascote-img" src="/assets/logo/noxia-mascote.webp" alt="" width="710" height="780" loading="lazy">
<div class="mascote-camada"><i class="luz-ia"></i><i class="luz-lua"></i><i class="olho olho-e"></i><i class="olho olho-d"></i></div>
<span class="balao">{balao}</span>
</div>
</div>
</section>'''

LINKS_GERAIS = [('NoxIA Gestão', '/#gestao'), ('Odonto', '/odonto'), ('Clínicas', '/clinicas'), ('Outros negócios', '/secretaria'), ('Outros serviços', '/agentes')]


def telas_html(telas, alt_ctx):
    _i = ''.join(f'<input type="radio" name="tela" id="tela-{k}" class="sr"{" checked" if n == 0 else ""}>' for n, (k, *_r) in enumerate(telas))
    _l = ''.join(f'<label for="tela-{k}">{nome}</label>' for k, nome, *_r in telas)
    _p = ''.join(f"""<div class="tela-painel tela-{k}"><div class="tela-texto"><h3>{titulo}</h3><ul class="lista-check">{''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in itens)}</ul></div>
<figure class="tela-janela"><div class="janela-barra"><i></i><i></i><i></i><span>painel.noxia.com.br</span></div><img src="/assets/painel/{k}.webp" alt="Tela {nome} da NoxIA Gestão{alt_ctx}, com dados de demonstração" loading="lazy" width="1440" height="900"></figure></div>""" for k, nome, titulo, itens in telas)
    TELAS_USADAS.update(k for k, *_r in telas)
    return f'<div class="telas">{_i}<div class="telas-abas" role="tablist" aria-label="Telas do sistema">{_l}</div><div class="telas-paineis">{_p}</div></div>'

TELAS_USADAS = set()

def modulos_html(mods):
    return '<div class="seg-cards modulos">' + ''.join(f'<div class="seg-card"><span class="item-icone">{icone(d)}</span><h3>{t}</h3><p>{x}</p></div>' for d, t, x in mods) + '</div>'

def fone_video(nome, legenda):
    return f'<figure class="fone-video"><div class="fone-video-tela"><video class="auto" data-src="/assets/video/{nome}.mp4" poster="/assets/video/{nome}.jpg" autoplay muted loop playsinline preload="none" aria-label="{legenda}"></video></div><figcaption>{legenda}</figcaption></figure>'

I = {
 'agenda': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18"/>',
 'pessoas': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c1-3.5 3.5-5.5 6.5-5.5s5.5 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18.5 14.8c1.6.8 2.6 2.5 3 5.2"/>',
 'ficha': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 'orcamento': '<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 'pacote': '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 'dinheiro': '<rect x="2.5" y="6" width="19" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.8"/>',
 'caixa': '<path d="M4 8h16v12H4z"/><path d="M2 4h20v4H2zM10 12h4"/>',
 'guia': '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/>',
 'portal': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M12 18v3M9 11l2 2 4-4"/>',
 'volta': '<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/>',
 'raio': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'lua': '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z"/>',
 'dente': '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .6 3 1 6.5 2.5 6.5S9 18 10 15c.5-1.3 1.2-2 2-2s1.5.7 2 2c1 3 1 6 2.5 6s1.9-3.5 2.5-6.5c.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
 'cruz': '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/>',
 'loja': '<path d="M4 10v10h16V10M3 4h18l-1.5 6h-15z"/><path d="M9 20v-5h6v5"/>',
 'escudo': '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
}


TESTE_TXT = '<b>15 dias de teste funcional · Primeiro pagamento só depois de 30 dias da plataforma funcionando.</b>'
PROMO_FAIXA = ''
def fmt(v):
    return f'{v:,}'.replace(',', '.')
def promo(valor):
    meia = (valor + 1) // 2
    return (f'<span class="preco-de"><s>R$&nbsp;{fmt(valor)}</s></span>'
            f'<div class="preco">R$ {fmt(meia)} <small>/mês</small></div>'
            f'<span class="preco-meses">nos 3 primeiros meses</span>')
PRECO_EXTRAS_CLI = TESTE_TXT + '<br>Profissional adicional R$ 147/mês · +1.000 conversas R$ 197/mês · Plano anual: 2 meses grátis · Contrato mínimo de 6 meses.'
pacotes_cli = [
 {'nome':'Essencial','para':'Para consultórios com até 2 profissionais.','preco':'<span class="a-partir">a partir de</span>'+promo(897)+'<span class="preco-a">+ implantação R$&nbsp;1.497</span>','botao':'Quero o Essencial',
  'itens':['IAna 24 h: dúvidas, agenda, confirmação, remarcação e lista de espera','Agenda, recepção e CRM de pacientes','Prontuário da especialidade e documentos em PDF','Financeiro e comprovantes de Pix','Até 2 profissionais e 1.000 conversas/mês']},
 {'nome':'Clínica','destaque':True,'etiqueta':'Mais escolhido','para':'Para a clínica inteira num sistema só.','preco':'<span class="a-partir">a partir de</span>'+promo(1697)+'<span class="preco-a">+ implantação R$&nbsp;2.997</span>','botao':'Quero o Clínica',
  'itens':['Tudo do Essencial','Orçamentos aprovados pelo WhatsApp','Trazer de volta: cuidado, saudade, aniversário e campanhas','Estoque com validade, kits e livro de controlados','Pacotes de sessões e portal do paciente','Até 6 profissionais e 3.000 conversas/mês']},
 {'nome':'Clínica Plus','para':'Para clínicas grandes e com convênios.','preco':'<span class="a-partir">a partir de</span>'+promo(2897)+'<span class="preco-a">+ implantação R$&nbsp;4.997</span>','botao':'Quero o Clínica Plus',
  'itens':['Tudo do Clínica','Convênios: guias TISS, senhas de autorização e lote XML','Nota fiscal de serviço','Gerente de conta, atendimento prioritário e reunião mensal','Até 12 profissionais e 6.000 conversas/mês']},
]
COMPARA = """<div class="compara">
<div><span>Recepcionista CLT</span><b>≈ R$ 3.085</b><p>por mês com encargos, para 44 horas por semana.</p></div>
<div><span>Horas de atendimento</span><b>168 h</b><p>por semana com a IAna, contra 44 de uma recepção. Noite, domingo e feriado incluídos.</p></div>
<div><span>Exemplo de conta</span><b>R$ 2.100</b><p>6 atendimentos recuperados no mês, com ticket médio de R$ 350, já pagam o plano Clínica.</p></div>
<div class="compara-nox"><span>NoxIA Gestão · Clínica</span><b>R$ 849</b><p>por mês nos 3 primeiros meses: sistema completo e IAna 24 horas, juntos, para até 6 profissionais.</p></div>
</div><p class="nota-secao">A IAna não substitui a sua equipe: ela tira dela o repetitivo e o fora de horário. Custo da recepcionista: média nacional de 2026 (Portal Salário/CAGED). O exemplo de conta é ilustrativo; o retorno de cada clínica depende do movimento e do ticket.</p>"""

# ---------------- INÍCIO ----------------
CEU_SEM_LUA = CEU.replace('<img class="lua-img" src="/assets/logo/noxia-lua.webp" alt="">','')
inicio = head('NoxIA Gestão · Sistema de gestão com IA', 'Agenda, clientes, prontuário, orçamentos, financeiro e estoque num só sistema, com uma secretária de IA atendendo no WhatsApp 24 horas. Para clínicas, consultórios e negócios com agenda.', '') + f"""
<header class="topo">{CEU_SEM_LUA}
{nav('Gestão com IA', 'NoxIA Gestão', LINKS_GERAIS)}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>NoxIA Gestão · sistema de gestão com IA</p>
<h1>Seu negócio inteiro num só sistema. E uma secretária de IA que não dorme.</h1>
<p class="lead">Agenda, clientes, prontuário, orçamentos, financeiro e estoque num lugar só. A IAna atende no WhatsApp 24 horas, marca, remarca, manda orçamento e traz de volta quem sumiu.</p>
<div class="acoes"><button type="button" class="btn btn-amarelo" data-demo>{BALAO} Conversar com a IAna agora</button><a class="btn btn-wpp" href="#" data-wpp="Olá! Vim pelo site e quero conhecer a NoxIA Gestão.">{WPP} Chamar no WhatsApp</a></div>
<p class="demo-dica">Grátis e sem cadastro. Você escreve como se fosse um cliente e ela responde na hora.</p>
</div>
{fone_video('gestao', 'A NoxIA Gestão em 1 minuto')}
</section>
</header>

<main>
<section id="edicoes" class="secao wrap" style="padding-bottom:30px">
<h2 class="secao-titulo">Um sistema, do jeito do seu negócio.</h2>
<p class="secao-sub">A NoxIA Gestão vem configurada para a sua área, com as fichas, os serviços e as regras certas.</p>
<div class="servicos">
<article class="servico servico-destaque"><span class="item-icone">{icone(I['dente'])}</span><h3>NoxIA Odonto</h3><p>Odontograma, periograma, plano de tratamento que vira orçamento, estoque com controlados e convênios.</p><a class="link-seta" href="/odonto">Ver a edição Odonto →</a></article>
<article class="servico"><span class="item-icone">{icone(I['cruz'])}</span><h3>Clínicas e consultórios</h3><p>Medicina, nutrição, psicologia, fisioterapia e estética, cada uma com o seu prontuário.</p><a class="link-seta" href="/clinicas">Ver a edição Clínicas →</a></article>
<article class="servico"><span class="item-icone">{icone(I['loja'])}</span><h3>Negócios com agenda</h3><p>Salões, estética, estúdios, pet shops e escritórios: agenda, clientes, pacotes e Pix.</p><a class="link-seta" href="/secretaria">Ver para o meu negócio →</a></article>
</div>
</section>

<section class="secao wrap" style="padding-top:60px">
<div class="faixa faixa-noite">
<p class="selo-amarelo">Mais faturamento</p>
<h2>O que a IAna faz enquanto você atende.</h2>
<div class="cards-4">
<div class="card-noite"><span class="item-icone">{icone(I['lua'])}</span><h3>Atende 24 horas</h3><p>Quem chama à noite ou no domingo já sai com horário marcado, em vez de procurar a concorrência.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['raio'])}</span><h3>Imprevisto sem correria</h3><p>O profissional bloqueia a agenda e a IAna avisa e remarca cada cliente. A equipe só recebe o aviso.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['orcamento'])}</span><h3>Orçamento vira venda</h3><p>O orçamento vai pelo WhatsApp, o cliente aprova por lá e a primeira sessão já fica marcada.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['volta'])}</span><h3>Traz de volta quem sumiu</h3><p>Cuidado depois do atendimento, saudade, aniversário e campanhas que você aprova.</p></div>
</div>
</div>
</section>

<section id="gestao" class="secao wrap">
<h2 class="secao-titulo">E não para aí: a gestão completa.</h2>
<p class="secao-sub">Tudo o que o seu negócio precisa, ligado à IAna. O que ela faz aparece na hora para a equipe; o que a equipe muda, ela já sabe.</p>
{modulos_html([
 (I['agenda'], 'Agenda', 'Cada profissional com a sua agenda, bloqueios, encaixes e lista de espera.'),
 (I['pessoas'], 'CRM de clientes', 'Do primeiro oi no WhatsApp ao retorno, com origem e funil.'),
 (I['ficha'], 'Prontuário e fichas', 'Do jeito da sua especialidade: odontologia, medicina, nutrição, psicologia, fisioterapia.'),
 (I['orcamento'], 'Orçamentos', 'Plano de tratamento que vira orçamento e é aprovado pelo WhatsApp.'),
 (I['pacote'], 'Pacotes de sessões', 'Cada atendimento realizado desconta uma sessão sozinho.'),
 (I['dinheiro'], 'Financeiro', 'Recebido, a receber e perdido com faltas, e o Pix do WhatsApp guardado.'),
 (I['caixa'], 'Estoque', 'Lote e validade, kit que sai sozinho a cada atendimento e livro de controlados.'),
 (I['guia'], 'Convênios e notas', 'Guias TISS, senhas de autorização, lote XML e nota fiscal de serviço.'),
 (I['portal'], 'Portal do cliente', 'Documentos para baixar e cadastro atualizado pelo próprio cliente.'),
])}
</section>

<section class="secao-painel">
<div class="wrap">
<h2 class="secao-titulo">Telas reais do sistema.</h2>
<p class="secao-sub">No computador ou no celular, cada pessoa com o próprio acesso. Toque em cada tela.</p>
{telas_html([
 ('inicio','Início','O dia inteiro numa tela só.',['Conversas que precisam da equipe e próximos horários','Resumo da semana: novos clientes, comparecimento e recebido','O que a IAna já resolveu sozinha']),
 ('agenda','Agenda','Cada profissional com a sua agenda.',['Quem atende hoje, ocupação e próximo horário livre','O profissional bloqueia e a IAna remarca os clientes','Lista de espera com encaixe automático']),
 ('followup','Trazer de volta','Mensagens que fazem o cliente voltar.',['Cuidado depois do atendimento, saudade e aniversário','Campanhas só com a aprovação do dono','Quem respondeu e quem voltou a marcar']),
 ('estoque','Estoque','Nada de engano no armário.',['Lote e validade: sai primeiro o que vence primeiro','Aviso do que está acabando ou vencendo','Livro de controlados pronto para imprimir']),
 ('financeiro','Financeiro','O que entrou, o que falta e de onde veio.',['Recebido, a receber e perdido com faltas','Comprovantes de Pix do WhatsApp para conferir','Resumo por profissional, só para o dono']),
], '')}
<p class="nota-secao">Telas reais da NoxIA Gestão, com dados de demonstração.</p>
</div>
</section>

<section id="precos" class="secao wrap">
<h2 class="secao-titulo">Um investimento que se paga.</h2>
{COMPARA}
{PROMO_FAIXA}
<div class="acoes-centro"><a class="btn btn-roxo" href="/clinicas#pacotes">Ver planos para clínicas {SETA}</a><a class="btn btn-contorno-escuro" href="/secretaria#planos">Ver planos para outros negócios</a></div>
</section>

<section class="wrap" style="padding-top:10px">
<div class="faixa faixa-lilas outros-neg">
<div><h2>Leve o material para a sua equipe.</h2><p style="color:#2E2140">Um PDF de duas páginas com tudo o que a NoxIA faz, para mostrar para sócios e equipe.</p></div>
<div class="acoes-materiais"><a class="btn btn-noite" href="/assets/material/NoxIA-Odonto-para-dentistas.pdf" target="_blank" rel="noopener">PDF NoxIA Odonto</a><a class="btn btn-noite" href="/assets/material/NoxIA-Gestao-para-negocios.pdf" target="_blank" rel="noopener">PDF NoxIA Gestão</a></div>
</div>
</section>

<section id="servicos" class="secao wrap" style="padding-top:60px">
<h2 class="secao-titulo">Outros serviços NoxIA.</h2>
<p class="secao-sub">Para quem vende online: agentes de IA que cuidam do tráfego, criam produtos e alimentam o Instagram, tudo pelo Telegram.</p>
<div class="servicos">
<article class="servico"><span class="item-icone">{icone('<path d="M3 3v18h18"/><path d="M7 14l4-4 3 3 5-6"/>')}</span><h3>Agentes de tráfego</h3><p>Lucro real de cada campanha às 8h, alerta quando uma campanha gasta sem vender e sugestão de verba que só muda com o seu OK.</p><p class="servico-preco">A partir de <b>R$ 147/mês</b></p><a class="link-seta" href="/agentes">Ver os agentes →</a></article>
<article class="servico"><span class="item-icone">{icone('<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>')}</span><h3>Bots de criação</h3><p>Pesquisam o nicho e criam ebook, landing page e vídeo de anúncio, entregues no seu Telegram.</p><a class="link-seta" href="/agentes#fluxo">Ver funcionando →</a></article>
<article class="servico"><span class="item-icone">{icone('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>')}</span><h3>Bot de Instagram</h3><p>Cria os posts, legendas e carrosséis do seu perfil. Você aprova cada um pelo Telegram antes de publicar.</p><a class="link-seta" href="#" data-wpp="Olá! Quero saber mais sobre o bot de Instagram da NoxIA.">Quero saber mais →</a></article>
</div>
</section>

<div id="contato"></div>
{cta_mascote('Hoje à noite, quem vai responder os seus clientes?', 'Converse com a IAna e marque 20 minutos para vermos a NoxIA Gestão funcionando no seu negócio.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero ver a NoxIA Gestão funcionando no meu negócio.">{WPP} Chamar no WhatsApp</a>', 'Eu respondo às 3h!')}
</main>
""" + RODAPE

# ---------------- CLÍNICAS ----------------
ICONES.update({
  'relogio': '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6"/>',
  'lista': '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
  'ficha': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="8.5" cy="11" r="2"/><path d="M5.5 16c.6-1.5 1.7-2.2 3-2.2s2.4.7 3 2.2M14 10h4M14 13.5h3"/>',
  'pix': '<path d="M12 3l3.5 3.5L12 10 8.5 6.5zM12 14l3.5 3.5L12 21l-3.5-3.5zM3 12l3.5-3.5L10 12l-3.5 3.5zM14 12l3.5-3.5L21 12l-3.5 3.5z"/>',
  'doc': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14l2 2 4-4"/>',
  'tela': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  'sync': '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 13a8 8 0 0 0 14.5 4.5L20 16"/><path d="M4 4v4h4M20 20v-4h-4"/>',
  'pessoa': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
  'cadeado': '<rect x="4" y="10" width="16" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
})

solucao = [
 ('balao','IAna no WhatsApp','Responde, agenda, confirma, remarca, cobra e manda documentos a qualquer hora, com o jeito da sua clínica.'),
 ('tela','Gestão da clínica','Recepção, agenda de cada profissional, prontuário da especialidade, financeiro, estoque e convênios, no computador ou no celular.'),
 ('sync','Tudo conectado','O que a IAna faz aparece na hora para a equipe. O que a equipe muda, a IAna já sabe.'),
]
solucao_html = ''.join(f'<div class="card-noite"><span class="item-icone">{icone(ICONES[i])}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in solucao)

faz = [
 ('agenda','Agenda','Marca, confirma, remarca e cancela, respeitando horário e bloqueios de cada profissional.'),
 ('sync','Imprevisto do profissional','O profissional bloqueia a agenda e a IAna avisa e remarca cada paciente. A recepção só recebe o aviso.'),
 ('doc','Orçamento aprovado no WhatsApp','Manda o plano de tratamento, o paciente aprova por lá e a primeira sessão já fica marcada.'),
 ('volta','Trazer de volta','Pergunta como o paciente está depois do atendimento, chama quem sumiu e lembra do aniversário.'),
 ('relogio','“Vou chegar atrasada”','Avisa a recepção na hora e segue a tolerância de atraso da clínica.'),
 ('lista','Lista de espera','Quando alguém desmarca, oferece o horário para quem esperava, uma pessoa por vez.'),
 ('ficha','Cadastro completo','Pede nascimento, CPF e convênio e lê a foto da carteirinha.'),
 ('pix','Pix e comprovante','Manda o Pix com o valor certo e guarda o comprovante para a recepção conferir.'),
 ('doc','Documentos e exames','Envia receita e atestado em PDF depois de confirmar a identidade e guarda exames no prontuário.'),
]
faz_html = ''.join(f'<div class="item"><span class="item-icone">{icone(ICONES[i])}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in faz)

telas = [
 ('inicio','Início','Tudo o que importa hoje, numa tela só.',
  ['Conversas que precisam da equipe e próximos horários', 'Resumo da semana: novos pacientes, comparecimento e recebido', 'Leitura da IA com a ação da semana']),
 ('conversas','Conversas','Quando precisa de alguém, a equipe assume com um clique.',
  ['A conversa chega com um resumo do que o paciente quer', 'A IA do painel sugere a resposta; a equipe revisa e envia', 'Ao terminar, a conversa volta para a IAna']),
 ('recepcao','Recepção','Quem chega, quem espera e quem está sendo atendido.',
  ['Chegada, sala de espera e chamada com um clique', 'Tela de chamada para a TV da sala de espera', 'Lista de espera, confirmações de amanhã e cadastro de quem chega']),
 ('agenda','Agenda','Cada profissional com a sua agenda. A recepção vendo tudo.',
  ['Horário, sala e avisos próprios de cada profissional', 'O profissional bloqueia a própria agenda e a recepção vê na hora', 'Agenda própria da NoxIA ou Google Agenda']),
 ('pacientes','Pacientes','Cada contato do WhatsApp entra no funil e anda sozinho.',
  ['Novo contato, em conversa, agendado, compareceu e retorno', 'Origem de cada paciente: Instagram, Google, indicação ou site', 'Taxa de agendamento e de comparecimento do mês']),
 ('prontuario','Prontuário','Evolução, exames, receitas, atestados e laudos. Prontos para imprimir ou mandar.',
  ['Alerta de saúde no topo da ficha', 'Receita e atestado em PDF com os dados da clínica', 'A evolução fica só com os profissionais']),
 ('financeiro','Financeiro','O que cada paciente pagou, como pagou e o que falta.',
  ['Valor, forma de pagamento e parcelas em cada atendimento', 'Pacotes e parcelas a receber, com lembrete automático', 'Faturamento por semana, profissional e origem, só para a dona da clínica']),
 ('estoque','Estoque','Lote, validade e o que está acabando.',
  ['Sai primeiro o que vence primeiro; lote vencido não entra no saldo', 'Kit de cada procedimento sai sozinho no atendimento', 'Livro de controlados com paciente, prescritor e receita']),
 ('followup','Trazer de volta','Mensagens que fazem o paciente voltar.',
  ['Cuidado pós-consulta: se o paciente não estiver bem, a recepção é avisada', 'Sentimos sua falta, aniversário e campanhas aprovadas pela dona', 'Quem respondeu e quem voltou a marcar']),
 ('guias','Convênios','Guias, senhas e lote XML.',
  ['Guias TISS de consulta e SP/SADT com código TUSS', 'Senha de autorização com aviso de vencimento', 'Lote XML, glosas e pagamento por lote']),
 ('ia','IAna no controle','A dona decide o que a IAna faz sozinha.',
  ['Liga e desliga cada automação', 'Vê cada mensagem enviada e cancela as que estão na fila', 'Acompanha a nota dos pacientes e os comprovantes para conferir']),
 ('equipe','Equipe','Cada pessoa entra com o próprio acesso.',
  ['Login individual, com e-mail e senha', 'Atendente ou dona: cada um vê só o que precisa', 'Quem sai da clínica é desativado e perde o acesso na hora']),
]
TELAS_USADAS.update(k for k, *_r in telas)
tabs_in = ''.join(f'<input type="radio" name="tela" id="tela-{k}" class="sr"{" checked" if n == 0 else ""}>' for n, (k, *_r) in enumerate(telas))
tabs_lb = ''.join(f'<label for="tela-{k}">{nome}</label>' for k, nome, *_r in telas)
tabs_pn = ''.join(f'''<div class="tela-painel tela-{k}"><div class="tela-texto"><h3>{titulo}</h3><ul class="lista-check">{''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in itens)}</ul></div>
<figure class="tela-janela"><div class="janela-barra"><i></i><i></i><i></i><span>painel.noxia.com.br</span></div><img src="/assets/painel/{k}.webp" alt="Tela {nome} do painel NoxIA para clínicas, com dados de demonstração" loading="lazy" width="1440" height="900"></figure></div>''' for k, nome, titulo, itens in telas)
painel_html = f'<div class="telas">{tabs_in}<div class="telas-abas" role="tablist" aria-label="Telas do painel">{tabs_lb}</div><div class="telas-paineis">{tabs_pn}</div></div>'

auto = [
 ('Na véspera','Lembrete com confirmação'), ('No dia','Horário, profissional e endereço'), ('Vaga aberta','Oferta para a lista de espera'),
 ('Depois de uma falta','Pergunta se está tudo bem e oferece novo horário'), ('Parcela e orçamento','Lembrete de vencimento e orçamento sem resposta'), ('Retorno e pesquisa','Retorno pedido pelo profissional e nota de 0 a 10'),
]
auto_html = ''.join(f'<div class="auto"><span>{q}</span><b>{o}</b></div>' for q, o in auto)

seg = [
 ('pessoa','Cada um vê o que precisa','O profissional não vê valores; a recepção não lê a evolução.'),
 ('cadeado','CPF e arquivos protegidos','Guardados criptografados, e cada abertura de ficha fica registrada.'),
 ('escudo','Identidade antes de documentos','A IAna confere nascimento e final do CPF antes de mandar qualquer documento.'),
 ('sync','Duas etapas e cópia diária','Login em duas etapas para quem administra e cópia de segurança todo dia.'),
]
seg_html = ''.join(f'<div class="card-noite"><span class="item-icone">{icone(ICONES[i])}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in seg)

pacotes = pacotes_cli
faq_cli = [
 ('Como a IAna ajuda a minha equipe?','Ela responde na hora, cuida das perguntas repetidas e do fora de horário, e deixa cada conversa organizada no painel, com o histórico do paciente. A equipe resolve tudo mais rápido e assume qualquer conversa com um clique.'),
 ('Funciona também no atendimento presencial?','Sim. A recepção registra a chegada, controla a sala de espera, chama o paciente (inclusive pela TV da sala) e cadastra quem chega sem ter falado pelo WhatsApp. A agenda e a ficha são as mesmas para os dois.'),
 ('A IA dá orientação de saúde?','Não. Ela informa sobre a clínica, agenda e cuida da parte administrativa. Qualquer pergunta clínica é passada para a sua equipe.'),
 ('A clínica precisa trocar de número?','Não. A clínica continua com o mesmo número de WhatsApp.'),
 ('Já uso outro sistema de gestão. Preciso dos dois?','Não. A NoxIA Gestão já tem agenda, prontuário, orçamentos, financeiro, estoque e convênios. Na implantação cadastramos os seus profissionais, procedimentos, valores e convênios.'),
 ('Funciona com a minha agenda?','Você pode usar a agenda própria da NoxIA ou o Google Agenda. Cada profissional tem os seus horários, sala e bloqueios.'),
 ('Preciso instalar alguma coisa?','Não. O painel abre no navegador, no computador ou no celular, e cada pessoa da equipe entra com o próprio login.'),
 ('E os dados dos pacientes?','São tratados como dados de saúde: cada perfil vê só o que precisa, CPF e arquivos ficam criptografados, cada abertura de ficha é registrada, há login em duas etapas para quem administra e cópia de segurança diária, com contrato de tratamento de dados conforme a LGPD.'),
]
clinicas = head('NoxIA Gestão para clínicas · Sistema de gestão com IA', 'Recepção, agenda, prontuário da sua especialidade, orçamentos, financeiro, estoque e convênios num só sistema, com a IAna atendendo os pacientes no WhatsApp 24 horas.', 'clinicas') + f'''
<header class="topo">{CEU}
{nav('Gestão para clínicas', '', [('O que faz','#faz'),('Especialidades','#especialidades'),('Sistema','#painel'),('Planos','#pacotes'),('Odonto','/odonto'),('Dúvidas','#duvidas')])}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>NoxIA Gestão para clínicas e consultórios</p>
<h1>A clínica inteira num só sistema. Atendendo até de madrugada.</h1>
<p class="lead">A IAna atende os pacientes no WhatsApp 24 horas. A equipe cuida de tudo num sistema só: recepção, agenda, prontuário da sua especialidade, orçamentos, financeiro, estoque e convênios.</p>
<div class="acoes"><button type="button" class="btn btn-amarelo btn-conversar" data-demo>{BALAO} Conversar com a IAna agora</button><a class="btn btn-wpp" href="#" data-wpp="Olá! Vim pelo site e quero conhecer a NoxIA para a minha clínica.">{WPP} Chamar no WhatsApp</a></div>
<p class="demo-dica">Grátis e sem cadastro. Você escreve como se fosse um paciente e ela responde na hora.</p>
</div>
<div class="chat chat-demo">
<div class="chat-topo"><img class="chat-avatar" src="/assets/logo/noxia-lua-icone.png" alt="" width="36" height="36"><div><b>Clínica NoxIA</b><small>IAna · online agora</small></div></div>
<div class="chat-corpo">
<div class="msg msg-paciente">Oi, vocês atendem sábado?<time>23:47</time></div>
<div class="msg msg-ia">Oi! Atendemos sim, aos sábados das 8h às 12h. Quer marcar uma avaliação?<time>23:47</time></div>
<div class="msg msg-paciente">Quero! Dia 6 às 9h tem?<time>23:48</time></div>
<div class="msg msg-ia">Prontinho, Mariana! Sábado, 6/12, às 9h. Te lembro na véspera por aqui.<time>23:49</time></div>
</div>
<button type="button" class="chat-entrada" data-demo aria-label="Abrir conversa com a IAna"><span>Escreva sua pergunta para a IAna…</span><i aria-hidden="true">➤</i></button>
<div class="chat-rodape">A conversa acima é um exemplo. Toque na caixa para falar com a IAna de verdade.</div>
</div>
</section>
</header>

<main>
<section class="secao wrap" style="padding-bottom:40px">
<div class="faixa faixa-noite">
<h2>Um sistema de gestão completo e uma secretária de IA. Trabalhando juntos.</h2>
<div class="cards-3">{solucao_html}</div>
</div>
</section>

<section id="faz" class="secao wrap" style="padding-top:60px">
<h2 class="secao-titulo">O que a recepção faz pelo WhatsApp, a IAna faz também.</h2>
<div class="grade-2">{faz_html}</div>
<p class="nota-secao">Entende áudio, se apresenta como assistente virtual e chama a equipe quando precisa.</p>
</section>

<section id="especialidades" class="secao wrap" style="padding-top:20px">
<h2 class="secao-titulo">Prontuário do jeito da sua especialidade.</h2>
<p class="secao-sub">Cada profissional ganha as fichas da sua área, automaticamente pela especialidade. Numa clínica com várias áreas, cada um vê o que é seu.</p>
{modulos_html([
 (I['dente'], 'Odontologia', 'Anamnese, odontograma, periograma e plano de tratamento que vira orçamento.'),
 (I['cruz'], 'Medicina', 'Evolução, receitas, exames, atestados, laudos e pré/pós-operatório.'),
 (I['ficha'], 'Nutrição', 'Anamnese alimentar, recordatório 24 h, gasto energético, medidas e plano alimentar.'),
 (I['escudo'], 'Psicologia', 'Anamnese e sessões sigilosas: só quem escreveu lê. Sem receitas nem exames.'),
 (I['pacote'], 'Fisioterapia', 'Avaliação, sessões com escala de dor e pacotes que descontam sozinhos.'),
 (I['pessoas'], 'Estética', 'Ficha de anamnese estética, medidas, pré/pós e pacotes de sessões.'),
])}
<div class="faixa faixa-noite" style="margin-top:46px">
<p class="selo-amarelo">E mais</p>
<h2>Estoque, convênios e notas no mesmo sistema.</h2>
<div class="cards-3">
<div class="card-noite"><span class="item-icone">{icone(I['caixa'])}</span><h3>Estoque com validade</h3><p>Sai sempre o que vence primeiro, o kit de cada procedimento sai sozinho no atendimento e o livro de controlados fica pronto.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['guia'])}</span><h3>Convênios</h3><p>Guias TISS de consulta e SP/SADT com TUSS, senha de autorização com aviso e lote XML com glosas.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['portal'])}</span><h3>Notas e portal</h3><p>Nota fiscal de serviço, recibo para reembolso e portal para o paciente baixar documentos.</p></div>
</div>
</div>
</section>

<section id="painel" class="secao-painel">
<div class="wrap">
<h2 class="secao-titulo">O sistema da clínica.</h2>
<p class="secao-sub">Tudo o que a recepção, os profissionais e a dona da clínica precisam, no computador ou no celular. Toque em cada tela.</p>
{painel_html}
<p class="nota-secao">Telas reais do painel, com dados de demonstração.</p>
</div>
</section>

<section class="secao wrap">
<h2 class="secao-titulo">Mensagens que a IAna manda sozinha, na hora certa.</h2>
<div class="autos">{auto_html}</div>
<p class="nota-secao">Só das 8h às 20h, no máximo duas por dia para cada paciente, nunca para quem pediu para não receber e nunca em massa.</p>
</section>

<section class="secao wrap alerta-wpp" style="padding-top:20px">
<div>
<h2 class="secao-titulo">Se o WhatsApp da clínica cair, vocês ficam sabendo na hora.</h2>
<p class="secao-sub">Se o celular da clínica desconectar, a recepção recebe um aviso no WhatsApp com um link para reconectar pelo QR code, sem precisar chamar ninguém. E a gente acompanha a conexão de cada clínica o tempo todo.</p>
<ul class="lista-check" style="margin-top:26px">
<li>{CHECK}<span><b>Aviso automático</b> poucos minutos depois da queda.</span></li>
<li>{CHECK}<span><b>Reconexão em 1 minuto</b>, pelo computador da recepção.</span></li>
<li>{CHECK}<span><b>Aviso de volta</b> quando estiver tudo funcionando de novo.</span></li>
</ul>
</div>
<figure class="prova"><div class="prova-tela"><img src="/assets/prova/wpp-reconexao.jpg" alt="Print real do aviso no WhatsApp informando que a conexão caiu, com o link de reconexão borrado" loading="lazy" width="1179" height="1570"></div><figcaption>Aviso real enviado pelo sistema. O link foi borrado por segurança.</figcaption></figure>
</section>

<section class="wrap">
<div class="faixa faixa-noite">
<p class="selo-amarelo">Segurança e LGPD</p>
<h2>Dados de saúde tratados como dados de saúde.</h2>
<div class="cards-4">{seg_html}</div>
</div>
</section>

<section id="pacotes" class="secao wrap">
<h2 class="secao-titulo">Planos</h2>
<p class="secao-sub">Sistema de gestão e IAna juntos, por um valor só. Implantação única e mensalidade, em contrato simples.</p>
{PROMO_FAIXA}
{planos_html(pacotes, ' para a minha clínica')}
<p class="nota-secao">{PRECO_EXTRAS_CLI}</p>
<h3 class="sub-titulo">Um investimento que se paga</h3>
{COMPARA}
<div class="sob-medida"><div><h3>NoxIA Enterprise: clínicas médicas completas e redes</h3><p>Para clínicas com muitas especialidades, centro de exames, várias unidades ou integração com laboratório e sistemas próprios: proposta sob medida, com gerente de conta, acordo de nível de serviço e implantação dedicada.</p></div><a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero uma proposta da NoxIA Enterprise para a minha clínica.">Pedir proposta</a></div>
</section>

<section class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Do primeiro contato ao ar.</h2>
<ol class="passos passos-4">
<li><h3>Levantamento</h3><p>Até 2 horas para entender procedimentos, valores, convênios, profissionais e regras.</p></li>
<li><h3>Configuração</h3><p>Montamos a base de conhecimento, as agendas e os acessos. A clínica revisa.</p></li>
<li><h3>15 dias de teste</h3><p>A equipe usa a plataforma funcionando de verdade e ajustamos o que precisar. O primeiro pagamento só vem depois de 30 dias no ar.</p></li>
<li><h3>No ar</h3><p>WhatsApp ligado, equipe treinada e acompanhamento de perto nas primeiras semanas.</p></li>
</ol>
<p class="nota-secao">A clínica continua com o mesmo número de WhatsApp.</p>
</section>

<section class="wrap" style="padding-top:20px">
<div class="faixa faixa-lilas outros-neg">
<div><h2>Não é clínica? A NoxIA Gestão também atende outros negócios com agenda.</h2><p style="color:#2E2140">O mesmo sistema, configurado com os serviços, profissionais e regras de cada negócio.</p>
<div class="chips"><span>Salões e estética</span><span>Escritórios</span><span>Academias e estúdios</span><span>Pet shops</span></div></div>
<a class="btn btn-noite" href="/secretaria">Ver exemplos {SETA}</a>
</div>
</section>

<section id="duvidas" class="secao wrap">
<h2 class="secao-titulo" style="margin-bottom:12px">Perguntas frequentes</h2>
{faq_html(faq_cli)}
</section>

{cta_mascote('Hoje à noite, quem vai responder os seus pacientes?', 'Converse com a IAna na nossa clínica de demonstração e marque uma conversa de 20 minutos para vermos a sua.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero agendar uma demonstração da plataforma NoxIA para a minha clínica.">{WPP} Chamar no WhatsApp</a>', 'Eu respondo às 3h!')}
</main>
''' + RODAPE

# ---------------- SECRETÁRIA (outros negócios) ----------------
ICONES.update({
  'tesoura': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.6 7.6L20 18M8.6 16.4L20 6"/>',
  'pasta': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
  'pulso': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
  'pata': '<circle cx="7" cy="9" r="1.8"/><circle cx="11" cy="6" r="1.8"/><circle cx="15" cy="6" r="1.8"/><circle cx="18" cy="10" r="1.8"/><path d="M8 17c0-2.5 2-4.5 4-4.5s4.5 2 4.5 4.5c0 1.5-1.2 2.5-2.5 2.5-1 0-1.4-.5-2-.5s-1 .5-2 .5c-1.3 0-2-1-2-2.5z"/>',
  'cruz': '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/>',
})

conversas_seg = [
 ('beleza', 'Beleza', 'Studio Bela', [
   ('p','Oi! Tem horário pra corte e escova no sábado?','23:12'),
   ('ia','Oi! Tenho sábado às 10h ou às 14h30 com a Carla. Qual prefere?','23:12'),
   ('p','10h','23:13'),
   ('ia','Prontinho, Júlia! Corte e escova no sábado, 6/12, às 10h. Te lembro na véspera por aqui 💜','23:13')]),
 ('escritorio', 'Escritório', 'Escritório Lima', [
   ('p','Boa noite, preciso de uma consulta sobre divórcio','22:40'),
   ('ia','Boa noite! Posso marcar uma primeira conversa com a Dra. Renata: terça às 9h ou quarta às 15h, online ou no escritório.','22:40'),
   ('p','Quarta às 15h, online','22:41'),
   ('ia','Agendado! Quarta, 10/12, às 15h, por videochamada. Já te mando o link e a lista de documentos.','22:41')]),
 ('bemestar', 'Bem-estar', 'Studio Movimento', [
   ('p','Vocês têm aula experimental de pilates?','21:05'),
   ('ia','Temos sim! Amanhã às 7h ou às 18h. Quer que eu reserve?','21:05'),
   ('p','18h, por favor','21:06'),
   ('ia','Reservado, Marcos! Aula experimental amanhã às 18h. Venha com roupa confortável 😊','21:06')]),
 ('pet', 'Pet', 'Pet Feliz', [
   ('p','Quero marcar banho e tosa pro Thor, porte médio','20:31'),
   ('ia','Oi! Para porte médio fica R$ 85. Tenho sexta às 9h ou às 14h.','20:31'),
   ('p','9h','20:32'),
   ('ia','Prontinho! Thor agendado na sexta, 5/12, às 9h. Te aviso aqui quando ele estiver pronto 🐶','20:32')]),
]
seg_in = ''.join(f'<input type="radio" name="seg" id="seg-{k}" class="sr"{" checked" if n == 0 else ""}>' for n, (k, *_r) in enumerate(conversas_seg))
seg_lb = ''.join(f'<label for="seg-{k}">{nome}</label>' for k, nome, *_r in conversas_seg)
seg_ch = ''.join(f'''<div class="chat chat-seg chat-{k}"><div class="chat-topo"><img class="chat-avatar" src="/assets/logo/noxia-lua-icone.png" alt="" width="36" height="36"><div><b>{negocio}</b><small>IAna · online agora</small></div></div>
<div class="chat-corpo">{''.join(f'<div class="msg msg-{"paciente" if w == "p" else "ia"}">{t}<time>{h}</time></div>' for w, t, h in msgs)}</div>
<div class="chat-rodape">Exemplo de conversa. Negócio fictício.</div></div>''' for k, nome, negocio, msgs in conversas_seg)
demo_seg = f'<div class="segs">{seg_in}<div class="segs-abas" role="tablist" aria-label="Escolha um tipo de negócio">{seg_lb}</div>{seg_ch}</div>'

para_quem = [
 ('cruz','Clínicas e consultórios','Pacientes, prontuário, convênio e recepção presencial, na versão feita para a saúde.', '<a class="link-seta" href="/clinicas">Ver a versão para clínicas →</a>'),
 ('tesoura','Beleza e estética','Salões, barbearias, estética e manicure: horários por profissional, pacotes e lembretes.', ''),
 ('pasta','Escritórios','Advogados, contadores e consultores: triagem, primeira consulta e lista de documentos.', ''),
 ('pulso','Bem-estar','Academias, pilates, estúdios e personal: aula experimental, turmas e planos.', ''),
 ('pata','Pet','Pet shops, banho e tosa e veterinários: porte, serviços e aviso de pronto.', ''),
]
para_quem_html = ''.join(f'<div class="seg-card"><span class="item-icone">{icone(ICONES[i])}</span><h3>{t}</h3><p>{d}</p>{l}</div>' for i, t, d, l in para_quem)

faz_sec = [
 ('agenda','Agenda','Marca, confirma, remarca e cancela, respeitando os horários e bloqueios de cada profissional.'),
 ('balao','Dúvidas na hora','Preços, serviços, endereço e horário de funcionamento, com as respostas que você aprovar.'),
 ('lista','Lista de espera','Quando alguém desmarca, oferece o horário para quem esperava, uma pessoa por vez.'),
 ('ficha','Cadastro','Pega nome, contato e os dados que o seu negócio precisa, direto na conversa.'),
 ('pix','Pix e comprovante','Manda o Pix com o valor certo e guarda o comprovante para a equipe conferir.'),
 ('doc','Orçamento e pacotes','Manda o orçamento, o cliente aprova pelo WhatsApp, e cada sessão do pacote é descontada sozinha.'),
 ('volta','Trazer de volta','Pós-atendimento, saudade, aniversário e campanhas que você aprova.'),
 ('escudo','Chama a equipe','Reclamação, negociação ou caso fora do padrão vão direto para uma pessoa, com o resumo da conversa.'),
]
faz_sec_html = ''.join(f'<div class="item"><span class="item-icone">{icone(ICONES[i])}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in faz_sec)

telas_sec = [
 ('inicio','Início','O dia do seu negócio numa tela só.',
  ['Conversas que precisam da equipe e próximos horários', 'Resumo da semana: novos clientes, comparecimento e recebido', 'Leitura da IA com a ação da semana']),
 ('conversas','Conversas','Quando precisa de alguém, a equipe assume com um clique.',
  ['A conversa chega com um resumo do que o cliente quer', 'A IA do painel sugere a resposta; a equipe revisa e envia', 'Ao terminar, a conversa volta para a IAna']),
 ('agenda','Agenda','Cada profissional com a sua agenda. A equipe vendo tudo.',
  ['Horários, intervalos e bloqueios de cada profissional', 'Quem atende bloqueia a própria agenda e a equipe vê na hora', 'Agenda própria da NoxIA ou Google Agenda']),
 ('pacientes','Clientes','Cada contato do WhatsApp entra no funil e anda sozinho.',
  ['Novo contato, em conversa, agendado, compareceu e retorno', 'Origem de cada cliente: Instagram, Google, indicação ou site', 'Taxa de agendamento e de comparecimento do mês']),
 ('financeiro','Financeiro','O que cada cliente pagou, como pagou e o que falta.',
  ['Valor, forma de pagamento e parcelas em cada atendimento', 'Pacotes e parcelas a receber, com lembrete automático', 'Faturamento por semana, profissional e origem, só para o dono']),
 ('ia','IAna no controle','Você decide o que a IAna faz sozinha.',
  ['Liga e desliga cada automação', 'Vê cada mensagem enviada e cancela as que estão na fila', 'Acompanha a nota dos clientes e os comprovantes para conferir']),
 ('equipe','Equipe','Cada pessoa entra com o próprio acesso.',
  ['Login individual, com e-mail e senha', 'Atendente ou dono: cada um vê só o que precisa', 'Quem sai é desativado e perde o acesso na hora']),
]
TELAS_USADAS.update(k for k, *_r in telas_sec)
_in = ''.join(f'<input type="radio" name="tela" id="tela-{k}" class="sr"{" checked" if n == 0 else ""}>' for n, (k, *_r) in enumerate(telas_sec))
_lb = ''.join(f'<label for="tela-{k}">{nome}</label>' for k, nome, *_r in telas_sec)
_pn = ''.join(f'''<div class="tela-painel tela-{k}"><div class="tela-texto"><h3>{titulo}</h3><ul class="lista-check">{''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in itens)}</ul></div>
<figure class="tela-janela"><div class="janela-barra"><i></i><i></i><i></i><span>painel.noxia.com.br</span></div><img src="/assets/painel/{k}.webp" alt="Tela {nome} do painel NoxIA, com dados de demonstração" loading="lazy" width="1440" height="900"></figure></div>''' for k, nome, titulo, itens in telas_sec)
painel_sec_html = f'<div class="telas">{_in}<div class="telas-abas" role="tablist" aria-label="Telas do painel">{_lb}</div><div class="telas-paineis">{_pn}</div></div>'

auto_sec = [
 ('Na véspera','Lembrete com confirmação'), ('No dia','Horário, profissional e endereço'), ('Vaga aberta','Oferta para a lista de espera'),
 ('Depois de uma falta','Pergunta se está tudo bem e oferece novo horário'), ('Parcela e orçamento','Lembrete de vencimento e orçamento sem resposta'), ('Retorno e pesquisa','Convite para voltar e nota de 0 a 10'),
]
auto_sec_html = ''.join(f'<div class="auto"><span>{q}</span><b>{o}</b></div>' for q, o in auto_sec)

planos_neg = [
 {'nome':'Start','para':'Para quem atende sozinho ou em dupla.','preco':'<span class="a-partir">a partir de</span>'+promo(497)+'<span class="preco-a">+ implantação R$&nbsp;997</span>','botao':'Quero o Start',
  'itens':['IAna 24 h: dúvidas, agenda, confirmação e remarcação','Agenda, clientes e lista de espera','Financeiro, Pix e comprovantes','Até 2 profissionais e 800 conversas/mês']},
 {'nome':'Equipe','destaque':True,'etiqueta':'Mais escolhido','para':'Para o negócio inteiro num sistema só.','preco':'<span class="a-partir">a partir de</span>'+promo(997)+'<span class="preco-a">+ implantação R$&nbsp;1.997</span>','botao':'Quero o Equipe',
  'itens':['Tudo do Start','Orçamentos aprovados pelo WhatsApp','Pacotes de sessões e estoque com validade','Trazer de volta: pós-atendimento, aniversário e campanhas','Até 6 profissionais e 2.000 conversas/mês']},
 {'nome':'Sob medida','para':'Para redes, franquias e várias unidades.','preco':'<div class="preco" style="font-size:30px">Sob consulta</div><span class="preco-a">depois de uma conversa de 20 minutos</span>','botao':'Pedir proposta',
  'itens':['Tudo do Equipe','Várias unidades e mais profissionais','Integração com o sistema que você já usa','Atendimento prioritário e reunião mensal']},
]
faq_sec = [
 ('Funciona para o meu tipo de negócio?','Se você atende com horário marcado e conversa com clientes pelo WhatsApp, quase sempre sim. Na conversa de 20 minutos vemos os seus serviços, profissionais e regras e mostramos como fica.'),
 ('A IAna se passa por pessoa?','Não. Ela se apresenta como assistente virtual do seu negócio e chama a equipe sempre que o cliente precisa de uma pessoa.'),
 ('Preciso trocar de número?','Não. O seu negócio continua com o mesmo número de WhatsApp.'),
 ('Funciona com a minha agenda?','Você pode usar a agenda própria da NoxIA ou o Google Agenda, com horários e bloqueios de cada profissional.'),
 ('Preciso instalar alguma coisa?','Não. O painel abre no navegador, no computador ou no celular, e cada pessoa da equipe entra com o próprio login.'),
 ('E os dados dos meus clientes?','Ficam em servidor dedicado, com acesso por perfil, login em duas etapas para quem administra, cópia de segurança diária e contrato de tratamento de dados conforme a LGPD.'),
]

secretaria = head('NoxIA Gestão para negócios com agenda · Sistema de gestão com IA', 'Agenda, clientes, orçamentos, pacotes, financeiro e estoque num só sistema, com a IAna atendendo no WhatsApp 24 horas. Para salões, estética, estúdios, pet shops e escritórios.', 'secretaria') + f'''
<header class="topo">{CEU}
{nav('Gestão para negócios', '', [('O que faz','#faz'),('Sistema','#painel'),('Para quem','#para-quem'),('Planos','#planos'),('Dúvidas','#duvidas')])}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>NoxIA Gestão para negócios com agenda</p>
<h1>Seu negócio inteiro num só sistema. Com a IAna atendendo no WhatsApp.</h1>
<p class="lead">A IAna responde seus clientes na hora, marca, confirma, remarca, manda orçamento e o Pix. A equipe acompanha tudo num sistema só: agenda, clientes, pacotes, financeiro e estoque.</p>
<div class="acoes"><a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero ver a secretária com IA da NoxIA funcionando no meu negócio.">{WPP} Quero ver no meu negócio</a><a class="btn btn-contorno" href="#painel">Ver o painel</a></div>
<p class="demo-dica">Toque nos tipos de negócio ao lado para ver a IAna em ação.</p>
</div>
{demo_seg}
</section>
</header>

<main>
<section id="para-quem" class="secao wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Para quem atende com horário marcado.</h2>
<p class="secao-sub">A NoxIA nasceu para clínicas. O mesmo sistema se adapta a outros negócios com agenda, configurado com os seus serviços, profissionais, horários e regras.</p>
<div class="seg-cards">{para_quem_html}</div>
</section>

<section id="faz" class="secao wrap" style="padding-top:60px">
<h2 class="secao-titulo">O que a sua secretária faz pelo WhatsApp, a IAna faz também.</h2>
<div class="grade-2">{faz_sec_html}</div>
<p class="nota-secao">Entende áudio, se apresenta como assistente virtual e chama a equipe quando precisa.</p>
</section>

<section id="painel" class="secao-painel">
<div class="wrap">
<h2 class="secao-titulo">Um sistema para a equipe acompanhar tudo.</h2>
<p class="secao-sub">O que a IAna faz aparece na hora para a equipe. O que a equipe muda, a IAna já sabe. Toque em cada tela.</p>
{painel_sec_html}
<p class="nota-secao">Telas reais do sistema na demonstração para clínicas. Na implantação, configuramos tudo com os serviços, profissionais e regras do seu negócio.</p>
</div>
</section>

<section class="secao wrap">
<h2 class="secao-titulo">Mensagens que a IAna manda sozinha, na hora certa.</h2>
<div class="autos">{auto_sec_html}</div>
<p class="nota-secao">Só das 8h às 20h, no máximo duas por dia para cada cliente, nunca para quem pediu para não receber e nunca em massa.</p>
</section>

<section class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Do primeiro contato ao ar.</h2>
<ol class="passos passos-4">
<li><h3>Levantamento</h3><p>Entendemos serviços, valores, profissionais, horários e regras do seu negócio.</p></li>
<li><h3>Configuração</h3><p>Montamos as respostas, a agenda e os acessos da equipe. Você revisa.</p></li>
<li><h3>15 dias de teste</h3><p>A equipe usa a plataforma funcionando de verdade e ajustamos o que precisar. O primeiro pagamento só vem depois de 30 dias no ar.</p></li>
<li><h3>No ar</h3><p>WhatsApp ligado, equipe treinada e acompanhamento de perto nas primeiras semanas.</p></li>
</ol>
<p class="nota-secao">O seu negócio continua com o mesmo número de WhatsApp.</p>
</section>

<section id="planos" class="secao wrap">
<h2 class="secao-titulo">Planos</h2>
<p class="secao-sub">Sistema de gestão e IAna juntos, por um valor só. Implantação única e mensalidade, em contrato simples.</p>
{PROMO_FAIXA}
{planos_html(planos_neg, ' para o meu negócio')}
<p class="nota-secao">{TESTE_TXT}<br>Profissional adicional R$ 97/mês · +1.000 conversas R$ 197/mês · Plano anual: 2 meses grátis · Contrato mínimo de 6 meses.</p>
</section>

<section id="duvidas" class="secao wrap">
<h2 class="secao-titulo" style="margin-bottom:12px">Perguntas frequentes</h2>
{faq_html(faq_sec)}
</section>

{cta_mascote('Hoje à noite, quem vai responder os seus clientes?', 'Conte como o seu negócio atende hoje. Em 20 minutos mostramos a IAna funcionando com os seus serviços.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero agendar uma demonstração da secretária com IA da NoxIA.">{WPP} Agendar uma demonstração</a>', 'Eu respondo às 3h!')}
</main>
''' + RODAPE

# ---------------- AGENTES ----------------
agentes_lista = [
 ('Financeiro','Essencial','Cruza os Pix do WhatsApp com o Google Ads e mostra gasto, vendas, lucro e ROAS de cada campanha, todo dia às 8h.'),
 ('Conversões','Essencial','Confere se cada venda voltou para o Google Ads como conversão e envia as que faltaram.'),
 ('Guardião','Essencial','Vigia site fora do ar, anúncio reprovado e campanha gastando sem vender. Avisa na hora.'),
 ('Gestor de Tráfego','Pro','Sugere quando subir ou cortar verba, dentro do seu teto diário. Só muda com o seu OK.'),
 ('Caçador de Nichos','Pro','Pesquisa na web, no YouTube e no Google Trends os nichos em alta, com nota e evidências.'),
 ('Produtor de Ebook','Fábrica','Cria um ebook de cerca de 40 páginas, diagramado, com capa e imagens.'),
 ('Fábrica de Sites','Fábrica','Publica uma página de vendas com o seu WhatsApp, rastreamento do Google e o endereço que você escolher.'),
 ('Criativos e Editor','Fábrica','Monta vídeos de anúncio de 40 a 90 segundos com voz e legenda, e corta vídeos longos em cenas.'),
]
NIVEL = {'Essencial': 1, 'Pro': 2, 'Fábrica': 3}
SIM = '<svg class="sim" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Incluído"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
NAO = '<span class="nao" aria-label="Não incluído">–</span>'
linhas = ''
for n, p, d in agentes_lista:
    cels = ''.join(f'<td{" class=\"col-pro\"" if col == 2 else ""}>{SIM if NIVEL[p] <= col else NAO}</td>' for col in (1, 2, 3))
    linhas += f'<tr><th scope="row"><b>{n}</b><span>{d}</span></th>{cels}</tr>'
linhas += '<tr class="linha-extra"><th scope="row"><b>Créditos de IA por mês</b><span>Para ebooks, sites e vídeos.</span></th><td>–</td><td class="col-pro"><b>20</b></td><td><b>60</b></td></tr>'
ag_html = f'''<div class="comparar"><table>
<thead><tr><th scope="col"><span class="sr">Agente</span></th>
<th scope="col">Essencial<small>R$ 147<span class="mes">/mês</span></small></th>
<th scope="col" class="col-pro">Pro<small>R$ 397<span class="mes">/mês</span></small></th>
<th scope="col">Fábrica<small>R$ 697<span class="mes">/mês</span></small></th></tr></thead>
<tbody>{linhas}</tbody></table></div>'''
planos_ag = [
 {'nome':'Essencial','para':'Para saber o lucro real e não perder dinheiro.','preco':'<div class="preco">R$ 147 <small>/mês</small></div>','botao':'Quero o Essencial',
  'itens':['Relatório diário de lucro por campanha','Conferência de conversões (GCLID)','Guardião 24 h','Perguntas livres sobre os seus números']},
 {'nome':'Pro','destaque':True,'para':'Para escalar com segurança.','preco':'<div class="preco">R$ 397 <small>/mês</small></div>','botao':'Quero o Pro',
  'itens':['Tudo do Essencial','Gestor de Tráfego com aprovação em 1 toque','Caçador de Nichos semanal','20 créditos de IA por mês']},
 {'nome':'Fábrica','para':'Para lançar produtos novos todo mês.','preco':'<div class="preco">R$ 697 <small>/mês</small></div>','botao':'Quero o Fábrica',
  'itens':['Tudo do Pro','Ebook, site e vídeo com IA','Editor de cenas e biblioteca de mídias','60 créditos de IA por mês']},
]
faq_ag = [
 ('Preciso entender de tecnologia?','Não. Você cria o bot no Telegram seguindo um passo a passo com imagens, e a gente ajuda a conectar o Google Ads.'),
 ('A IA pode gastar a minha verba sozinha?','Não. O Gestor de Tráfego só sugere. Nenhuma verba muda sem o seu OK, e existe um teto diário que você define.'),
 ('Funciona se eu confirmo o Pix na mão?','Sim. Você registra a venda com um botão no bot, ou liga o seu CRM ou gateway para enviar as vendas sozinho.'),
 ('E se eu não usar Google Ads?','O relatório de lucro por campanha é feito para o Google Ads. Guardião, ebook, site e vídeos funcionam mesmo assim.'),
 ('Posso cancelar quando quiser?','Pode. É mensal e sem fidelidade. Se você pedir, os seus dados são apagados.'),
]
agentes = head('Outros serviços NoxIA · Time de agentes de IA para quem vende online', 'Lucro real de cada campanha às 8h, alertas na hora e criação de ebook, site e vídeo. Um time de agentes de IA no seu Telegram.', 'agentes') + f'''
<header class="topo">{CEU}
{nav('outros serviços', '', [('Agentes','#agentes'),('Funcionando','#real'),('Planos','#planos'),('Dúvidas','#duvidas'),('NoxIA Gestão','/')])}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>Outros serviços NoxIA · para quem vende online</p>
<h1>Um time de IA cuidando das suas vendas.</h1>
<p class="lead">Lucro real de cada campanha às 8h, alerta quando algo quebra e sugestão de verba com um toque. Quando quiser um produto novo, ele cria o ebook, o site e o vídeo.</p>
<div class="acoes"><a class="btn btn-amarelo" href="#planos">Ver planos</a><a class="btn btn-contorno" href="#agentes">Conhecer os agentes</a></div>
</div>
<figure class="fone fone-real">
<div class="fone-tela"><img src="/assets/prova/relatorio2.webp" alt="Print real do relatório diário do bot: faturamento, gasto em anúncios, lucro e ROAS por campanha" width="600" height="1228"></div>
<figcaption class="legenda">Print real do bot, relatório de 23/11</figcaption>
</figure>
</section>
</header>

<div class="faixa-ferramentas"><div class="wrap"><b>Conversa com o que você já usa:</b><span>Google Ads</span><span>WhatsApp</span><span>Telegram</span><span>Pix</span><span>Google Planilhas</span><span>Seu site</span></div></div>

<main>
<section id="agentes" class="secao wrap">
<h2 class="secao-titulo">Um agente para cada trabalho que hoje toma o seu dia.</h2>
{ag_html}
</section>

<section id="real" class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Isso não é maquete.</h2>
<p class="secao-sub">Prints e vídeo reais de operações que já usam os agentes, entre 20 e 24 de novembro de 2026. Campanhas, valores e aprovações de verdade.</p>
<div class="provas">
<figure class="prova prova-video"><div class="prova-tela"><video class="auto" data-src="/assets/prova/bot-rodando.mp4" data-webp="/assets/prova/bot-rodando.webp" poster="/assets/prova/bot-rodando.jpg" autoplay muted loop playsinline preload="none" aria-label="Vídeo rolando as mensagens do bot no Telegram"></video></div><figcaption><b>O dia no celular</b>Relatório parcial, alerta de campanha no prejuízo e sugestões de verba.</figcaption></figure>
<figure class="prova"><div class="prova-tela"><img src="/assets/prova/gestor.webp" alt="Print real do Gestor de Tráfego sugerindo baixar a verba de uma campanha e confirmando após aprovação" loading="lazy" width="600" height="778"></div><figcaption><b>Gestor de Tráfego</b>ROAS abaixo da meta por 3 dias: sugeriu baixar a verba, só mudou depois do OK.</figcaption></figure>
<figure class="prova"><div class="prova-tela"><img src="/assets/prova/guardiao.webp" alt="Print real do Guardião avisando que uma campanha gastou sem vender e depois que voltou a vender" loading="lazy" width="600" height="444"></div><figcaption><b>Guardião</b>Avisou às 10h25 que a campanha gastava sem vender, e às 10h55 que voltou.</figcaption></figure>
<figure class="prova"><div class="prova-tela"><img src="/assets/prova/comparativo.webp" alt="Print real com comparação contra a média de 7 dias e conferência de conversões na planilha" loading="lazy" width="600" height="1300"></div><figcaption><b>Comparativo e conversões</b>Resultado contra a média de 7 dias e 53 de 53 vendas conferidas na planilha.</figcaption></figure>
</div>
</section>

<section id="fluxo" class="secao wrap" style="padding-top:80px">
<h2 class="secao-titulo">Do nicho ao anúncio, no mesmo dia.</h2>
<p class="secao-sub">Gravações reais de 24/11, sem cortes de edição: o Caçador encontrou o nicho, a Fábrica publicou o site, o Produtor entregou o ebook e os Criativos fizeram o vídeo do anúncio.</p>
<ol class="fluxo">
<li><div class="prova-tela"><video class="auto" data-src="/assets/prova/nicho.mp4" data-webp="/assets/prova/nicho.webp" autoplay poster="/assets/prova/nicho.jpg" muted loop playsinline preload="none" aria-label="Gravação do Caçador de Nichos listando os 5 melhores nichos educativos com nota e evidências"></video></div>
<h3>Caçador de Nichos</h3><p>"/nichos educativos": 12 nichos avaliados em 1 minuto, com nota, views no YouTube, concorrência e fontes. Cada um já vem com os botões de ebook e site.</p></li>
<li><div class="prova-tela"><video class="auto" data-src="/assets/prova/site.mp4?v=2" data-webp="/assets/prova/site.webp" autoplay poster="/assets/prova/site.jpg?v=2" muted loop playsinline preload="none" aria-label="Gravação da Fábrica de Sites criando e publicando uma página de vendas"></video></div>
<h3>Fábrica de Sites</h3><p>Um toque e a página de vendas sai publicada na hora, com layout próprio do nicho, fotos, preço e botão de WhatsApp.</p></li>
<li><div class="prova-tela"><video class="auto" data-src="/assets/prova/ebook.mp4" data-webp="/assets/prova/ebook.webp" autoplay poster="/assets/prova/ebook.jpg" muted loop playsinline preload="none" aria-label="Gravação do Produtor de Ebook entregando um PDF de 32 páginas diagramado"></video></div>
<h3>Produtor de Ebook</h3><p>O PDF chega no Telegram: 20 atividades, 32 páginas, diagramado e com imagens, pronto para revisar e vender.</p></li>
<li><div class="prova-tela"><video class="auto" data-src="/assets/prova/criativo.mp4" data-webp="/assets/prova/criativo.webp" autoplay poster="/assets/prova/criativo.jpg" muted loop playsinline preload="none" aria-label="Gravação do agente de Criativos gerando um vídeo de anúncio a partir de um pedido em texto"></video></div>
<h3>Criativos</h3><p>"/criativo" com o pedido em texto: roteiro, cenas, narração e legenda. Um vídeo de 43 segundos pronto para anunciar, por cerca de R$ 8.</p></li>
</ol>
</section>

<section class="wrap">
<div class="faixa faixa-noite" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:40px;align-items:start">
<div><h2>Tudo chega no celular. Nada muda sem o seu OK.</h2><p>Você não precisa aprender painel novo. Os agentes falam com você pelo Telegram, explicam cada sugestão e esperam a sua aprovação antes de mexer em qualquer verba.</p></div>
<div class="alertas">
<div class="alerta"><b>Guardião · 10:25</b><p>Campanha 4 já gastou R$ 44,09 hoje e ainda não teve nenhuma venda.</p></div>
<div class="alerta"><b>Conversões · 08:00</b><p>Vendas com GCLID: 53, já na planilha: 53. Nenhuma faltando.</p></div>
<div class="alerta"><b>Gestor de Tráfego · 08:05</b><p>Campanha 1 com ROAS 0,92 há 3 dias. Baixar a verba de R$ 88,00 para R$ 70,40?</p></div>
<div class="alerta"><b>Você pergunta</b><p>"Qual campanha deu mais lucro no mês?" Ele responde com os números.</p></div>
</div>
</div>
</section>

<section id="planos" class="secao wrap">
<h2 class="secao-titulo">Planos mensais, sem fidelidade.</h2>
<p class="secao-sub">Escolha o plano e chame no WhatsApp. A gente cria a sua conta e acompanha a configuração com você.</p>
{planos_html(planos_ag, ' do time de agentes')}
<div class="nota"><span><b>Créditos de IA:</b> 1 site = 1 crédito · 1 ebook = 4 · 1 vídeo com IA = 4 · 1 vídeo com as suas mídias = 1</span><b>Pacote extra de 20 créditos: R$ 97</b></div>
</section>

<section class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Simples assim.</h2>
<ol class="passos">
<li><h3>Escolha o plano</h3><p>Chame no WhatsApp, pague por Pix ou cartão e receba o passo a passo para criar o seu bot no Telegram.</p></li>
<li><h3>Conecte o Google Ads e o site</h3><p>Você recebe o script do site e a planilha de conversões prontos para copiar, com tutorial.</p></li>
<li><h3>Receba às 8h</h3><p>O primeiro relatório chega na manhã seguinte. A partir daí, os agentes trabalham todo dia.</p></li>
</ol>
</section>

<section id="duvidas" class="secao wrap">
<h2 class="secao-titulo" style="margin-bottom:12px">Perguntas frequentes</h2>
{faq_html(faq_ag)}
</section>

{cta_mascote('Amanhã às 8h você já sabe quanto lucrou ontem.', 'Fale com a gente e comece ainda nesta semana.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero começar com o time de agentes da NoxIA.">{WPP} Chamar no WhatsApp</a>', 'Relatório às 8h!')}
</main>
''' + RODAPE

# ---------------- ODONTO ----------------
faq_odo = [
 ('Funciona para consultório de um dentista só?','Sim. O plano Essencial atende até 2 profissionais, com IAna, agenda, odontograma, plano de tratamento e financeiro.'),
 ('Já uso outro sistema odontológico. Preciso dos dois?','Não. A NoxIA Odonto já tem agenda, odontograma, periograma, plano de tratamento, orçamentos, financeiro, estoque e convênios. Na implantação cadastramos os seus dentistas, procedimentos, valores e convênios.'),
 ('A IAna dá orientação clínica?','Não. Ela informa sobre a clínica, agenda, manda orçamento e cuida da parte administrativa. Qualquer pergunta clínica vai para a equipe.'),
 ('E se o dentista tiver um imprevisto?','Ele bloqueia o horário no sistema e escolhe: a IAna pede para remarcar, abre um dia de exceção ou cancela e avisa. A recepção só recebe o aviso do que foi feito.'),
 ('Funciona com convênio odontológico?','Sim. Guias TISS com código TUSS, senha de autorização e lote XML para o convênio, no plano Clínica Plus.'),
 ('A clínica precisa trocar de número?','Não. A clínica continua com o mesmo número de WhatsApp.'),
]
odonto = head('NoxIA Odonto · Sistema de gestão com IA para clínicas odontológicas', 'Odontograma, periograma, plano de tratamento que vira orçamento, estoque com controlados e convênios num só sistema, com a IAna atendendo os pacientes no WhatsApp 24 horas.', 'odonto') + f"""
<header class="topo">{CEU}
{nav('Odonto', '', [('O que faz','#faz'),('Prontuário','#prontuario'),('Sistema','#painel'),('Planos','#pacotes'),('Dúvidas','#duvidas')])}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>NoxIA Odonto · parte da NoxIA Gestão</p>
<h1>A clínica odontológica inteira num só sistema.</h1>
<p class="lead">Odontograma, plano de tratamento, orçamentos, financeiro, estoque e convênios. E a IAna atendendo os pacientes no WhatsApp 24 horas, remarcando quando o dentista tem um imprevisto e trazendo de volta quem sumiu.</p>
<div class="acoes"><button type="button" class="btn btn-amarelo" data-demo>{BALAO} Conversar com a IAna agora</button><a class="btn btn-wpp" href="#" data-wpp="Olá! Vim pelo site e quero conhecer a NoxIA Odonto.">{WPP} Chamar no WhatsApp</a></div>
<p class="hero-pdf"><a href="/assets/material/NoxIA-Odonto-para-dentistas.pdf" target="_blank" rel="noopener">Baixar o PDF da NoxIA Odonto</a></p>
<p class="demo-dica">Grátis e sem cadastro. Você escreve como se fosse um paciente e ela responde na hora.</p>
</div>
{fone_video('odonto', 'A NoxIA Odonto em 1 minuto')}
</section>
</header>

<main>
<section id="faz" class="secao wrap">
<div class="faixa faixa-noite">
<p class="selo-amarelo">Mais faturamento na sua clínica</p>
<h2>O que a IAna faz enquanto você atende.</h2>
<div class="cards-4">
<div class="card-noite"><span class="item-icone">{icone(I['lua'])}</span><h3>Agenda 24 horas</h3><p>Responde na hora, oferece os horários do dentista certo e já deixa marcado, até de madrugada.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['raio'])}</span><h3>Imprevisto sem correria</h3><p>O dentista bloqueia a agenda e a IAna avisa e remarca cada paciente. A recepção só recebe o aviso.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['orcamento'])}</span><h3>Orçamento vira tratamento</h3><p>O plano vai pelo WhatsApp, o paciente aprova por lá e a primeira sessão já fica marcada.</p></div>
<div class="card-noite"><span class="item-icone">{icone(I['volta'])}</span><h3>A cadeira não fica vazia</h3><p>Cancelou? O horário vai na hora para a lista de espera, pelo procedimento e pelo dentista preferido.</p></div>
</div>
</div>
</section>

<section id="prontuario" class="secao wrap" style="padding-top:40px">
<h2 class="secao-titulo">Odontologia completa, dente a dente.</h2>
<p class="secao-sub">Um prontuário feito para dentista, tão completo quanto o médico.</p>
{modulos_html([
 (I['dente'], 'Odontograma clicável', 'Cárie, restauração, canal, coroa, implante e extração, por dente e por face, em dentição permanente, mista ou decídua.'),
 (I['ficha'], 'Periograma', 'Profundidade de sondagem, sangramento e mobilidade, com o resumo de bolsas e sangramento.'),
 (I['orcamento'], 'Plano de tratamento', 'Montado pelo odontograma, vira orçamento e cada item é marcado quando é feito.'),
 (I['escudo'], 'Anamnese odontológica', 'Alergias, anticoagulante, diabetes e gestação, com alerta no topo da ficha.'),
 (I['caixa'], 'Estoque e controlados', 'Anestésico com lote e validade, kit que sai sozinho no atendimento e livro de controlados.'),
 (I['guia'], 'Convênios', 'Guias TISS com TUSS, senha de autorização, lote XML e nota fiscal de serviço.'),
])}
</section>

<section id="painel" class="secao-painel">
<div class="wrap">
<h2 class="secao-titulo">Telas reais da NoxIA Odonto.</h2>
<p class="secao-sub">No computador ou no celular, cada pessoa da equipe com o próprio acesso. Toque em cada tela.</p>
{telas_html([
 ('odontograma','Odontograma','Clique no dente e na face.',['Vermelho é o que precisa tratar; azul, o que já existe','Lista do que está a tratar, pronta para virar plano','Cada versão fica guardada com data e dentista']),
 ('plano','Plano de tratamento','Do odontograma ao orçamento aprovado.',['Procedimentos por dente, com faces e valores','Vira orçamento para a IAna mandar no WhatsApp','Andamento: o que já foi feito e o que falta']),
 ('periograma','Periograma','Sondagem, sangramento e mobilidade.',['3 pontos por face, vestibular e palatina/lingual','4 mm ou mais fica destacado em vermelho','Comparação com os exames anteriores']),
 ('estoque','Estoque','Nada de engano no armário.',['Sai primeiro o lote que vence primeiro','Aviso do que está acabando, vencendo ou vencido','Kit de cada procedimento sai sozinho no atendimento']),
 ('controlados','Controlados','Livro de controlados pronto.',['Cada entrada e saída com lote, paciente e prescritor','Saldo depois de cada movimento; nada se apaga','Imprime ou baixa em planilha']),
 ('guias','Convênios','Guias, senhas e lote XML.',['Guias TISS com código TUSS do procedimento','Senha de autorização com aviso de vencimento','Lote XML, glosas e pagamento por lote']),
 ('financeiro','Financeiro','O que entrou, o que falta e de onde veio.',['Recebido, a receber e perdido com faltas','Comprovantes de Pix do WhatsApp para conferir','Resumo por dentista, só para a dona']),
], ' Odonto')}
<p class="nota-secao">Telas reais do sistema, com dados de demonstração.</p>
</div>
</section>

<section id="pacotes" class="secao wrap">
<h2 class="secao-titulo">Planos</h2>
<p class="secao-sub">Sistema odontológico e IAna juntos, por um valor só. Implantação única e mensalidade, em contrato simples.</p>
{PROMO_FAIXA}
{planos_html(pacotes_cli, ' da NoxIA Odonto')}
<p class="nota-secao">{PRECO_EXTRAS_CLI} Redes e várias unidades: NoxIA Enterprise, sob proposta.</p>
<h3 class="sub-titulo">Um investimento que se paga</h3>
{COMPARA}
</section>

<section class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Do primeiro contato ao ar.</h2>
<ol class="passos passos-4">
<li><h3>Levantamento</h3><p>Até 2 horas para entender procedimentos, valores, convênios, dentistas e regras.</p></li>
<li><h3>Configuração</h3><p>Montamos a base de conhecimento, as agendas, o estoque e os acessos. A clínica revisa.</p></li>
<li><h3>15 dias de teste</h3><p>A equipe usa a plataforma funcionando de verdade e ajustamos o que precisar. O primeiro pagamento só vem depois de 30 dias no ar.</p></li>
<li><h3>No ar</h3><p>WhatsApp ligado, equipe treinada e acompanhamento de perto nas primeiras semanas.</p></li>
</ol>
<p class="nota-secao">A clínica continua com o mesmo número de WhatsApp.</p>
</section>

<section id="duvidas" class="secao wrap">
<h2 class="secao-titulo" style="margin-bottom:12px">Perguntas frequentes</h2>
{faq_html(faq_odo)}
</section>

{cta_mascote('Hoje à noite, quem vai responder os seus pacientes?', 'Converse com a IAna na nossa clínica de demonstração e marque 20 minutos para vermos a sua.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero ver a NoxIA Odonto funcionando na minha clínica.">{WPP} Chamar no WhatsApp</a>', 'Eu respondo às 3h!')}
</main>
""" + RODAPE

# ---------------- PRIVACIDADE ----------------
privacidade = head('Política de privacidade · NoxIA', 'Como a NoxIA trata os dados de quem visita o site e de quem contrata os nossos serviços.', 'privacidade') + f'''
<header class="topo">{nav('Gestão com IA', '', LINKS_GERAIS)}</header>
<main class="texto-legal">
<h1>Política de privacidade</h1>
<p>Esta política explica como a GM Ventures LTDA (CNPJ 68.642.773/0001-05), responsável pela marca NoxIA, trata dados pessoais, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p>
<h2>Dados que coletamos</h2>
<p>No site: dados de navegação, cookies e identificadores de anúncios, usados para medir visitas e campanhas. Quando você nos chama no WhatsApp: nome, telefone e o conteúdo da conversa.</p>
<p>Na prestação dos serviços: os dados que o cliente nos autoriza a tratar em seu nome, como conversas de atendimento e agendamentos. Nesses casos, a NoxIA atua como operadora, seguindo as instruções do cliente e o contrato.</p>
<h2>Para que usamos</h2>
<p>Responder contatos, prestar e melhorar os serviços contratados, cumprir obrigações legais e medir o desempenho do site e dos anúncios.</p>
<h2>Compartilhamento</h2>
<p>Usamos fornecedores de infraestrutura, mensagens e inteligência artificial necessários para operar os serviços. Não vendemos dados pessoais.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir acesso, correção, portabilidade ou exclusão dos seus dados, e revogar consentimentos, pelo e-mail <a href="mailto:contato@noxia.com.br">contato@noxia.com.br</a>.</p>
<h2>Segurança e retenção</h2>
<p>Os dados ficam em servidores com acesso restrito e são mantidos apenas pelo tempo necessário para as finalidades acima ou exigido por lei.</p>
<p style="margin-top:32px;font-size:14px">Última atualização: novembro de 2026.</p>
</main>
''' + RODAPE

ORIGINAIS = {'inicio','conversas','recepcao','agenda','pacientes','prontuario','financeiro','ia','equipe'}
css = (RAIZ / 'assets/style.css').read_text(encoding='utf-8')
MARCA_CSS = '/* === telas extras (gerado) === */'
if MARCA_CSS in css:
    css = css[:css.index(MARCA_CSS)].rstrip() + '\n'
regras = ''.join(f'#tela-{k}:checked~.telas-paineis .tela-{k}{{display:grid}}#tela-{k}:checked~.telas-abas label[for=tela-{k}]{{background:var(--noite);color:var(--branco);box-shadow:none}}#tela-{k}:focus-visible~.telas-abas label[for=tela-{k}]{{outline:3px solid var(--amarelo);outline-offset:2px}}\n' for k in sorted(TELAS_USADAS - ORIGINAIS))
(RAIZ / 'assets/style.css').write_text(css + '\n' + MARCA_CSS + '\n' + regras, encoding='utf-8')

for nome, html in [('index.html', inicio), ('odonto.html', odonto), ('clinicas.html', clinicas), ('secretaria.html', secretaria), ('agentes.html', agentes), ('privacidade.html', privacidade)]:
    (RAIZ / nome).write_text(html, encoding='utf-8')
print('ok')
