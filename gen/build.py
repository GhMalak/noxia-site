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
<meta property="og:image:alt" content="NoxIA: a IA que trabalha enquanto você descansa">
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
<div class="menu">{itens}</div>
<div class="nav-acoes"><a class="link" href="/agentes#planos">Área do cliente</a><a class="btn btn-amarelo" href="#" data-wpp="Olá! Vim pelo site da NoxIA e quero saber mais.">Falar no WhatsApp</a></div>
<button class="menu-botao" aria-label="Abrir menu" aria-expanded="false"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</nav></div>'''

CEU = '''<div class="ceu" aria-hidden="true"><img class="lua-img" src="/assets/logo/noxia-lua.webp" alt="">
<i class="estrela" style="left:7%;top:30%"></i><i class="estrela" style="left:22%;top:14%"></i><i class="estrela" style="left:41%;top:62%"></i>
<i class="estrela" style="left:55%;top:22%;background:#FFD54A"></i><i class="estrela" style="left:33%;top:82%"></i><i class="estrela" style="left:63%;top:78%"></i></div>'''

BALAO = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>'

RODAPE = f'''<footer class="rodape"><div class="wrap">
<div><span class="marca-nome">Nox<span style="color:#FFD54A">IA</span></span><p style="margin-top:6px">NoxIA é uma marca da GM Ventures LTDA · CNPJ 68.642.773/0001-05</p><p>© <span data-ano>2026</span> · Brasília/DF</p></div>
<div class="links"><a href="/clinicas">Para clínicas</a><a href="/agentes">Para quem vende online</a><a href="/privacidade">Privacidade</a><a href="#" data-wpp="Olá! Vim pelo site da NoxIA.">Contato</a><a class="link-insta" href="https://www.instagram.com/n0x_ia/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>@n0x_ia</a></div>
</div></footer>
<a class="wpp-flutuante" href="#" data-wpp="Olá! Vim pelo site da NoxIA." aria-label="Falar no WhatsApp">{WPP}</a>
<script src="/assets/site.js"></script>
</body>
</html>
'''

def planos_html(planos, prefixo_btn):
    out = []
    for p in planos:
        cls = 'plano plano-destaque' if p.get('destaque') else 'plano'
        btn = 'btn btn-amarelo' if p.get('destaque') else 'btn btn-roxo'
        etiqueta = '<span class="etiqueta">Recomendado</span>' if p.get('destaque') else ''
        itens = ''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in p['itens'])
        out.append(f'''<article class="{cls}">{etiqueta}<h3 class="nome">{p['nome']}</h3><p class="para">{p['para']}</p>
<div>{p['preco']}</div><ul>{itens}</ul>
<a class="{btn}" href="#" data-wpp="Olá! Tenho interesse no plano {p['nome']}{prefixo_btn}.">{p['botao']}</a></article>''')
    return '<div class="planos">' + ''.join(out) + '</div>'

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

LINKS_GERAIS = [('Para clínicas', '/clinicas'), ('Para quem vende online', '/agentes'), ('Contato', '#contato')]

# ---------------- INÍCIO ----------------
CEU_SEM_LUA = CEU.replace('<img class="lua-img" src="/assets/logo/noxia-lua.webp" alt="">','')
inicio = head('NoxIA · Atendimento e vendas com IA', 'IA que atende seus clientes de madrugada, agenda consultas e cuida do seu tráfego. Para clínicas e para quem vende online.', '') + f'''
<header class="topo">{CEU_SEM_LUA}
{nav('Atendimento e vendas com IA', '', LINKS_GERAIS)}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>Atendimento e vendas com IA</p>
<h1>A IA que trabalha enquanto você descansa.</h1>
<p class="lead">Seu cliente é atendido de madrugada, no domingo e no horário de pico. Você acorda com tudo respondido, agendado e com o resultado de ontem no celular.</p>
<div class="acoes"><a class="btn btn-amarelo" href="#solucoes">Escolher por onde começar</a><a class="btn btn-contorno" href="#" data-wpp="Olá! Quero entender o que a NoxIA pode fazer no meu negócio.">Conversar com a gente</a></div>
</div>
<div class="logo-anim" aria-hidden="true">
<div class="aura"></div>
<div class="imagem"><img src="/assets/logo/noxia-lua.webp" alt="" width="401" height="417"></div>
<i class="brilho" style="left:66%;top:20%;width:22px;height:22px"></i>
<i class="brilho" style="left:84%;top:46%;width:12px;height:12px"></i>
<i class="brilho" style="left:10%;top:16%;width:10px;height:10px"></i>
<i class="brilho" style="left:20%;top:78%;width:9px;height:9px"></i>
<div class="orbita"></div>
</div>
</section>
</header>

<main>
<section id="solucoes" class="wrap escolha" aria-labelledby="escolha-titulo">
<div class="escolha-caixa">
<input type="radio" name="meio" id="meio-cli" class="sr">
<input type="radio" name="meio" id="meio-on" class="sr">
<div class="escolha-topo">
<h2 id="escolha-titulo">Qual é o seu negócio?</h2>
<div class="opcoes" role="radiogroup" aria-label="Tipo de negócio">
<label for="meio-cli">Clínica ou consultório</label>
<label for="meio-on">Tráfego digital</label>
</div>
<p class="escolha-dica">Toque em uma opção para ver como a NoxIA funciona para você.</p>
</div>
<div class="paineis">
<div class="painel painel-cli">
<div>
<h3>Recepção no WhatsApp que não deixa paciente esperando.</h3>
<ul class="lista-check">
<li>{CHECK}<span><b>Responde na hora, até de madrugada:</b> horário, preço, convênio e endereço.</span></li>
<li>{CHECK}<span><b>Marca, confirma e lembra</b> as consultas na sua agenda.</span></li>
<li>{CHECK}<span><b>Sua equipe assume quando precisa</b>, com a conversa inteira no painel.</span></li>
</ul>
<p class="preco-linha">A partir de <b>R$ 397/mês</b></p>
<div class="acoes-painel"><button type="button" class="btn btn-amarelo" data-demo>{BALAO} Testar a IAna agora</button><a class="btn btn-roxo" href="/clinicas">Ver atendimento para clínicas {SETA}</a></div>
</div>
<div class="mini-chat" aria-hidden="true">
<div class="msg msg-paciente">Oi, vocês atendem sábado?<time>23:47</time></div>
<div class="msg msg-ia">Atendemos sim, das 8h às 12h. Quer marcar uma avaliação?<time>23:47</time></div>
<div class="msg msg-paciente">Quero, dia 6 às 9h<time>23:48</time></div>
<div class="msg msg-ia">Prontinho, Mariana! Sábado, 6/12, às 9h. Te lembro na véspera.<time>23:48</time></div>
</div>
</div>
<div class="painel painel-on">
<div>
<h3>Um time de agentes cuidando do seu tráfego e das suas vendas.</h3>
<ul class="lista-check">
<li>{CHECK}<span><b>Lucro real de cada campanha</b> do Google Ads, todo dia às 8h.</span></li>
<li>{CHECK}<span><b>Alerta na hora</b> quando o site cai ou uma campanha gasta sem vender.</span></li>
<li>{CHECK}<span><b>Do nicho ao produto:</b> pesquisa o nicho e cria ebook, site e vídeo.</span></li>
</ul>
<p class="preco-linha">A partir de <b>R$ 147/mês</b> · nada muda na sua verba sem o seu OK</p>
<a class="btn btn-roxo" href="/agentes">Ver o time de agentes {SETA}</a>
</div>
<div class="mini-fone" aria-hidden="true"><img src="/assets/prova/relatorio2.webp" alt="" width="600" height="1228" loading="lazy"></div>
</div>
</div>
</div>
</section>

<div id="contato"></div>
{cta_mascote('Conte o que mais toma o seu tempo.', 'Em uma conversa de 15 minutos mostramos o que a IA pode assumir no seu negócio, e o que não pode.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero marcar a conversa de 15 minutos com a NoxIA.">{WPP} Chamar no WhatsApp</a>', 'Bora conversar?')}
</main>
''' + RODAPE

# ---------------- CLÍNICAS ----------------
faz = [
 ('balao','Responde dúvidas na hora','Horários, endereço, convênios, preparo para exames e os valores que a clínica autorizar.'),
 ('agenda','Marca e remarca consultas','Consulta a agenda, oferece os horários livres e registra o agendamento.'),
 ('sino','Confirma e lembra','Manda a confirmação na véspera e libera o horário quando o paciente cancela.'),
 ('volta','Retoma quem sumiu','Volta a falar com orçamentos parados e lembra quem está no prazo de retorno.'),
 ('escudo','Separa o que é da equipe','Urgência, reclamação ou pergunta clínica vão direto para uma pessoa da clínica.'),
 ('voz','Fala do jeito da sua clínica','Tom de voz, regras e informações configurados com você antes de ir ao ar.'),
]
faz_html = ''.join(f'<div class="item"><span class="item-icone">{icone(ICONES[i])}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in faz)
pacotes = [
 {'nome':'Recepção','para':'Para parar de perder mensagem fora do horário.','preco':'<span class="conv">até 500 conversas/mês</span><span class="a-partir">a partir de</span><div class="preco">R$ 397 <small>/mês</small></div><span class="preco-a">+ implantação a partir de R$&nbsp;997</span>','botao':'Quero o Recepção',
  'itens':['Atendimento 24 h no WhatsApp','Respostas com as informações da clínica','Painel para a equipe assumir as conversas','Ajustes mensais nas respostas']},
 {'nome':'Agenda','destaque':True,'para':'Para encher a agenda sem ocupar a recepção.','preco':'<span class="conv">até 1.000 conversas/mês</span><span class="a-partir">a partir de</span><div class="preco">R$ 597 <small>/mês</small></div><span class="preco-a">+ implantação a partir de R$&nbsp;1.497</span>','botao':'Quero o Agenda',
  'itens':['Tudo do Recepção','Agendamento integrado à sua agenda','Confirmação e lembrete automáticos','Relatório semanal de atendimentos']},
 {'nome':'Completo','para':'Para clínicas com várias agendas e especialidades.','preco':'<span class="conv">até 2.000 conversas/mês</span><span class="a-partir">a partir de</span><div class="preco">R$ 897 <small>/mês</small></div><span class="preco-a">+ implantação a partir de R$&nbsp;1.997</span>','botao':'Quero o Completo',
  'itens':['Tudo do Agenda','Várias agendas e especialidades','Retomada de orçamentos e retornos','Suporte prioritário']},
 {'nome':'Empresarial','para':'Para clínicas com bastante movimento.','preco':'<span class="conv">até 3.000 conversas/mês</span><span class="a-partir">a partir de</span><div class="preco">R$ 1.997 <small>/mês</small></div><span class="preco-a">+ implantação a partir de R$&nbsp;2.997</span>','botao':'Quero o Empresarial',
  'itens':['Tudo do Completo','Integração com o sistema de gestão da clínica','Relatório mensal de atendimentos','Suporte prioritário']},
]
faq_cli = [
 ('Como a IAna ajuda a minha equipe?','Ela responde na hora, cuida das perguntas repetidas e do fora de horário e deixa cada conversa organizada no painel, com o histórico do paciente. A equipe resolve tudo mais rápido e assume qualquer conversa quando quiser.'),
 ('A IA dá orientação de saúde?','Não. Ela informa sobre a clínica e agenda. Qualquer pergunta clínica é passada para a sua equipe.'),
 ('Funciona no número que a clínica já usa?','Na maioria dos casos, sim. Na conversa inicial vemos o melhor caminho para o seu número.'),
 ('Funciona com a minha agenda?','Integramos com o Google Agenda e avaliamos o seu sistema de gestão na conversa inicial.'),
 ('E os dados dos pacientes?','Ficam em servidor dedicado, com acesso restrito e contrato de tratamento de dados conforme a LGPD.'),
]
clinicas = head('NoxIA para clínicas · Recepção no WhatsApp com IA', 'Sua clínica responde no WhatsApp em segundos, até de madrugada: tira dúvidas, marca e confirma consultas e chama a equipe quando precisa.', 'clinicas') + f'''
<header class="topo">{CEU}
{nav('para clínicas', '', [('O que faz','#faz'),('Pacotes','#pacotes'),('Dúvidas','#duvidas'),('Para quem vende online','/agentes')])}
<section class="wrap hero hero-grid">
<div>
<h1>Sua clínica responde no WhatsApp em segundos. Até de madrugada.</h1>
<p class="lead">A IAna é a recepcionista de IA que tira dúvidas, marca consultas e confirma horários, e chama a sua equipe sempre que o paciente precisa de uma pessoa.</p>
<div class="acoes"><button type="button" class="btn btn-amarelo btn-conversar" data-demo>{BALAO} Conversar com a IAna agora</button><a class="btn btn-contorno" href="#pacotes">Ver pacotes</a></div>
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
<section id="faz" class="secao wrap">
<h2 class="secao-titulo">O que a sua recepção para de fazer na mão.</h2>
<div class="grade-2">{faz_html}</div>
</section>

<section class="wrap">
<div class="faixa faixa-lilas faixa-flex" style="align-items:flex-start">
<div style="flex:1 1 380px"><h2>Sua equipe vê tudo e assume quando quiser.</h2><p style="color:#2E2140">Todas as conversas ficam num painel compartilhado, no computador e no celular. A recepção e o dono acompanham em tempo real, respondem por cima da IA e veem o histórico de cada paciente.</p></div>
<ul style="flex:1 1 320px;list-style:none;margin:0;padding:0;display:grid;gap:12px;font-weight:700">
<li style="background:#fff;border-radius:14px;padding:15px 18px">Várias pessoas atendendo o mesmo número</li>
<li style="background:#fff;border-radius:14px;padding:15px 18px">A IA para quando alguém da equipe assume</li>
<li style="background:#fff;border-radius:14px;padding:15px 18px">Transferência automática para a recepção</li>
</ul>
</div>
</section>

<section class="secao wrap alerta-wpp">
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

<section id="pacotes" class="secao wrap">
<h2 class="secao-titulo">Pacotes</h2>
<p class="secao-sub">Implantação única e mensalidade, em contrato simples. O pacote acompanha o volume de conversas da clínica.</p>
{planos_html(pacotes, ' para a minha clínica')}
<div class="sob-medida"><div><span class="conv">acima de 3.000 conversas/mês</span><h3>Clínicas maiores e redes</h3><p>Para mais de 3.000 conversas por mês ou várias unidades, o valor é calculado pela demanda: volume de conversas, número de unidades e integrações com o seu sistema. Fazemos a proposta depois de uma conversa de 20 minutos.</p><p class="nota-conv">Cada paciente diferente que escreve no mês conta como uma conversa.</p></div><a class="btn btn-amarelo" href="#" data-wpp="Olá! Minha clínica tem mais de 3.000 conversas por mês e quero uma proposta da NoxIA.">Pedir proposta sob medida</a></div>
</section>

<section class="wrap" style="padding-bottom:40px">
<h2 class="secao-titulo">Do primeiro contato ao ar.</h2>
<ol class="passos">
<li><h3>Conversa de 20 minutos</h3><p>Entendemos como a clínica atende hoje, a agenda que usa e o que mais se repete no WhatsApp.</p></li>
<li><h3>Configuramos com você</h3><p>Montamos as respostas, o tom e as regras. Você testa e aprova antes de qualquer paciente ver.</p></li>
<li><h3>Vai ao ar e acompanhamos</h3><p>Ligamos no seu número e revisamos as conversas nas primeiras semanas.</p></li>
</ol>
</section>

<section id="duvidas" class="secao wrap">
<h2 class="secao-titulo" style="margin-bottom:12px">Antes de chamar.</h2>
{faq_html(faq_cli)}
</section>

{cta_mascote('Hoje à noite, quem vai responder os seus pacientes?', 'A gente mostra o atendente funcionando com as informações da sua clínica.', '<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero agendar uma demonstração do atendimento com IA para a minha clínica.">Agendar uma demonstração</a>', 'Eu respondo às 3h!')}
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
agentes = head('NoxIA para quem vende online · Time de agentes de IA', 'Lucro real de cada campanha às 8h, alertas na hora e criação de ebook, site e vídeo. Um time de agentes de IA no seu Telegram.', 'agentes') + f'''
<header class="topo">{CEU}
{nav('para quem vende online', '', [('Agentes','#agentes'),('Funcionando','#real'),('Planos','#planos'),('Dúvidas','#duvidas'),('Para clínicas','/clinicas')])}
<section class="wrap hero hero-grid">
<div>
<p class="selo"><i></i>Para quem vende pelo WhatsApp com Google Ads</p>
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
<h2 class="secao-titulo" style="margin-bottom:12px">Antes de assinar.</h2>
{faq_html(faq_ag)}
</section>

{cta_mascote('Amanhã às 8h você já sabe quanto lucrou ontem.', 'Fale com a gente e comece ainda nesta semana.', f'<a class="btn btn-amarelo" href="#" data-wpp="Olá! Quero começar com o time de agentes da NoxIA.">{WPP} Chamar no WhatsApp</a>', 'Relatório às 8h!')}
</main>
''' + RODAPE

# ---------------- PRIVACIDADE ----------------
privacidade = head('Política de privacidade · NoxIA', 'Como a NoxIA trata os dados de quem visita o site e de quem contrata os nossos serviços.', 'privacidade') + f'''
<header class="topo">{nav('Atendimento e vendas com IA', '', LINKS_GERAIS)}</header>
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

for nome, html in [('index.html', inicio), ('clinicas.html', clinicas), ('agentes.html', agentes), ('privacidade.html', privacidade)]:
    (RAIZ / nome).write_text(html, encoding='utf-8')
print('ok')
