<p align="center">
  <img src="assets/logo/noxia-logo-fundo-escuro.png" alt="NoxIA" width="260">
</p>

<h3 align="center">A IA que trabalha enquanto você descansa.</h3>

<p align="center">
  Site da <a href="https://noxia.com.br">NoxIA</a>: NoxIA Gestão, sistema de gestão com IA para clínicas e negócios (edição NoxIA Odonto para dentistas). Agentes de vendas como outros serviços.
</p>

<p align="center">
  <a href="https://noxia.com.br"><b>noxia.com.br</b></a> ·
  <a href="https://noxia.com.br/clinicas">Para clínicas</a> ·
  <a href="https://noxia.com.br/odonto">NoxIA Odonto</a> ·
  <a href="https://noxia.com.br/agentes">Para quem vende online</a>
</p>

![Página inicial da NoxIA](assets/og-noxia.jpg)

## Sobre o projeto

Site estático, rápido e sem framework, gerado por um script Python e publicado na Vercel.

- **Gerador próprio:** `gen/build.py` monta as páginas (`index`, `odonto`, `clinicas`, `secretaria`, `agentes`, `privacidade`) a partir de um único lugar, mantendo cabeçalho, rodapé e SEO consistentes.
- **Demo ao vivo:** a página de clínicas abre uma conversa real com a IAna, a atendente de IA da NoxIA, via widget do Chatwoot. O link `?demo=1` já abre a conversa.
- **Rastreamento de conversões:** Google Ads e Pixel da Meta configurados num só arquivo (`assets/site.js`), com no máximo um disparo de cada conversão por visita.
- **Provas reais:** vídeos e prints dos agentes de IA em produção em `assets/prova/`, servidos em WebP e MP4 leves.
- **Acessível e responsivo:** HTML semântico, foco visível, contraste alto e layout pensado para celular primeiro.

## Stack

HTML · CSS · JavaScript puro · Python (gerador) · Vercel

## Como rodar

```bash
python gen/build.py      # regenera as páginas
npx serve .              # ou qualquer servidor estático
```

Antes de publicar, preencha o topo de `assets/site.js` com o número do WhatsApp, a URL e o token do widget do Chatwoot e os IDs do Google Ads e da Meta. Neste repositório esses campos estão vazios.

## Estrutura

```
├── index.html, clinicas.html, agentes.html, privacidade.html
├── assets/
│   ├── style.css, site.js
│   ├── logo/      → logos, ícones e mascote
│   └── prova/     → prints e vídeos dos agentes em produção
├── gen/build.py   → gerador das páginas
└── vercel.json
```

---

Feito por [Gustavo Malaquias](https://github.com/GhMalak) · NoxIA é uma marca da GM Ventures LTDA · Brasília/DF
