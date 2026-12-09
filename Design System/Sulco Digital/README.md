# Sulco Digital

Agência de marketing digital, sites, sistemas e inteligência artificial para negócios de Pilar do Sul e região, no interior de São Paulo.

**A ideia da marca.** Sulco é o corte que se abre na terra para plantar. A Sulco Digital prepara o terreno digital para o negócio do cliente crescer. A raiz é local e o agro está presente, mas a marca não usa clichês de roça: nada de trator, folha, chapéu ou textura de madeira. A ligação com a terra aparece só na forma das ondas e no nome.

**Frase de apoio:** A gente prepara o terreno pro seu negócio crescer.

---

## 1. Voz e conteúdo

A Sulco fala como alguém da cidade que entende de tecnologia, e não como uma agência da capital.

- **Calorosa e direta.** Frases curtas, voz ativa, primeira pessoa do plural informal: "a gente faz", "a gente cuida".
- **Resultado antes da ferramenta.** "Seu cliente acha você no Google e chama no WhatsApp" vale mais que "site responsivo com SEO on-page".
- **Sem jargão nem anglicismo sem necessidade.** Use "atendimento automático" no lugar de "chatbot omnichannel" e "painel" no lugar de "dashboard". Se um termo técnico for inevitável, explique-o na mesma frase.
- **Concreta e local.** Cite situações reais da região: a fábrica sem site, o estúdio que agenda pelo WhatsApp, o escritório de contabilidade que repete a mesma resposta vinte vezes por dia.
- **Sem promessa vazia.** Não use "revolucione", "alavanque", "10x". Não use números inventados.
- **Sem emoji** em peças da marca. No WhatsApp, no máximo um, e só se o cliente usar primeiro.

| Em vez de | Escreva |
| --- | --- |
| Soluções digitais inovadoras para alavancar seu negócio | Sites, sistemas e IA que fazem seu negócio crescer |
| Solicite um orçamento | Quero um orçamento |
| Somos especialistas em transformação digital | A gente cuida do digital para você cuidar do negócio |

## 2. Logo

As versões estão no grupo de assets **Logos**.

| Arquivo | Uso |
| --- | --- |
| `sulco-lockup-fundo-claro.svg` | Logo principal sobre `papel`, branco ou fotos claras. |
| `sulco-lockup-fundo-escuro.svg` | Logo principal sobre `grafite`, `mata` ou fotos escuras. |
| `sulco-simbolo-grafite.svg` | Símbolo sozinho: favicon, ícone de app, avatar sobre fundo claro. |
| `sulco-simbolo-lima.svg` | Símbolo sozinho sobre fundo escuro; avatar de Instagram (recortado em círculo). |
| `sulco-ondas-mono-grafite.svg` / `-branco.svg` | Uma cor só: carimbo, gravação, bordado, documentos em preto e branco. |

- **Composição.** O símbolo é um quadrado de cantos arredondados (`radius-md`, 25% do lado) com três ondas em traço. Ao lado vem "sulco" em Space Grotesk 700 e "digital" em Space Grotesk 400 na cor `text-muted`. Tudo em caixa baixa.
- **Área de proteção.** Deixe em volta do logo um espaço livre igual a metade da altura do símbolo.
- **Tamanho mínimo.** Lockup com 120px de largura no digital (30 mm no impresso). Símbolo com 16px.
- **Não faça.** Não mude as cores do símbolo fora das versões acima. Não coloque as ondas em lima sobre fundo claro. Não aplique sombra, contorno, degradê ou rotação. Não troque a fonte e não escreva "Sulco Digital" com maiúsculas no logo. Em texto corrido, escreva "Sulco Digital".

## 3. Cores

São quatro cores de marca, e o resto é semântico (veja os tokens).

| Token | Hex | Papel |
| --- | --- | --- |
| `grafite` | #111418 | Base escura, texto principal |
| `papel` | #F4F3EE | Base clara, fundo de página |
| `lima` | #B8F040 | Destaque, só sobre escuro |
| `mata` | #1E3A2F | Apoio, links, monocromia |

**Proporção.** Use cerca de 60% de `papel`, 30% de `grafite`, 10% de `lima` e `mata` como tempero.

**Regras:**

- **Lima é só para fundo escuro.** Sobre `papel` o contraste é 1.2:1 e a leitura fica impossível. Em fundo claro, o destaque é `grafite`, e o link é `mata`.
- Em títulos escuros, pinte uma única palavra-chave em `lima`, como em "…pro seu negócio **crescer.**", e nunca uma frase inteira.
- Para texto corrido use `text-body`, e para legendas `text-muted`. Ambos passam de 4.5:1 nos dois temas.
- O tema escuro existe para seções e peças de destaque. O site é claro por padrão, com faixas escuras no hero, no CTA final e no rodapé.

## 4. Tipografia

A marca usa uma família só, a **Space Grotesk**, nos pesos 400, 500 e 700. Os arquivos estão em `fonts/`, e no Google Fonts ela tem o mesmo nome.

- **Títulos** em 700, com entrelinha curta (1.02–1.3) e espaçamento negativo entre letras (−0.035em no display até −0.015em no h3).
- **Texto corrido** em 400, de 17px no `body` a 20px no `body-lg`, com entrelinha 1.5–1.55 e linhas de no máximo 70 caracteres.
- **Rótulos** (`eyebrow`) em 500, 13px, caixa alta, com espaçamento de 0.18em, na cor `text-muted`.
- **No celular**, `display` cai para o tamanho do `h1` e `h1` para o do `h2`.

## 5. Espaço, raios e superfícies

- **Espaçamento.** A escala é 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 80 · 88. As seções do site têm `space-20` de padding vertical no desktop e `space-12` no celular.
- **Largura.** A página tem margem lateral de `space-20` no desktop e `space-6` no celular, com conteúdo de no máximo 1200px.
- **Raios.** Botões e tags são pílulas (`radius-pill`), cartões usam `radius-lg` e o painel do hero usa `radius-xl`. Nada fica com canto vivo.
- **Superfícies sem sombra.** Para separar planos, use `surface-card` com borda `border`, ou troque o fundo para escuro.

## 6. Iconografia e imagem

- **Ícones de traço** de 2px com pontas arredondadas, combinando com as ondas do símbolo. Use [Lucide](https://lucide.dev) fixado em `lucide@0.469.0`, nos tamanhos 20px (botões) e 26px (cartões). Ícone de marca só o do WhatsApp. Sem emoji.
- **O padrão das ondas** do símbolo pode virar elemento gráfico grande, como no painel do hero ou como marca d'água em seção escura, sempre em `lima` sobre `grafite`/`mata` ou em `mata` sobre `papel`.
- **Fotos** de gente e lugares reais da região, com luz natural: o cliente no próprio negócio, a tela no balcão, o celular na mão. Evite banco de imagem genérico, pessoas de terno apontando para gráficos e imagens de "robô de IA".

## 7. Componentes

Os componentes ficam em `components/`, em HTML + CSS puro. As classes estão em `components/bundle.css` e todas usam as variáveis de `tokens.css`, então dá para copiar direto para qualquer site.

- **Button**: primário, secundário e destaque.
- **Tag**: neutra, destaque e apoio.
- **ServiceCard**: cartão da grade de serviços.
- **NavBar**: cabeçalho do site.

## 8. Guia para o site

**Páginas:**

1. **Home**, com as seções nesta ordem:
   - Hero: eyebrow "Pilar do Sul e região", título `display`, `body-lg`, CTA primário "Quero um orçamento" + secundário "Ver projetos", e painel `surface-hero` com as ondas.
   - Serviços: grade de ServiceCard.
   - Como funciona: três passos.
   - Projetos: cases reais.
   - CTA final: faixa `grafite` com `sd-btn--accent` "Falar no WhatsApp".
   - Rodapé.
2. **Serviços**: uma seção por serviço (Sites, Sistemas sob medida, Inteligência artificial, Marketing digital).
3. **Projetos**: cases com o problema, o que foi feito e o resultado, descrito em palavras e sem métrica inventada.
4. **Contato**: WhatsApp, e-mail, formulário curto (nome, empresa, WhatsApp, mensagem) e "Pilar do Sul · SP".

**Detalhes técnicos:**

- Para SEO local, ponha "Pilar do Sul" e a região no `<title>`, no h1 de pelo menos uma página e no rodapé, e use dados estruturados `LocalBusiness`.
- O WhatsApp aparece no cabeçalho, no CTA final e como botão flutuante no celular.
- Use HTML semântico (`<nav>`, `<main>`, `<section>`, `<footer>`), contraste de 4.5:1 ou mais e foco visível com o token `focus`.

## 9. Perguntas para quem usa este sistema

Pergunte à pessoa antes de construir, se ainda não souber:

- Quais os contatos oficiais (WhatsApp, e-mail, Instagram) e o domínio final?
- Quais projetos podem aparecer como case, e com que nome de cliente?
