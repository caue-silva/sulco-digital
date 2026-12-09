# NavBar

Barra de navegação do site: logo à esquerda, links no meio e o botão de WhatsApp à direita.

- Logo: `sulco-lockup-fundo-claro.svg` com 40px de altura (no celular, só o símbolo `sulco-simbolo-grafite.svg` com 40px).
- Links: Serviços, Projetos, Como funciona, Contato. No máximo cinco.
- CTA: um `sd-btn--primary` "Falar no WhatsApp".
- A barra usa `flex-wrap: wrap`: no celular os links quebram para a linha de baixo ou viram um menu. Nunca fixe com `position: sticky` sobre o conteúdo do hero no celular.
- Fundo `surface-page`, divisória `border` embaixo.
