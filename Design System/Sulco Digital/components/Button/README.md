# Button

Botão em pílula para chamadas de ação, em três variantes: primário, secundário e destaque.

Use um `<a class="sd-btn sd-btn--primary">` para levar a outra página ou ao WhatsApp e um `<button>` para enviar formulário. Classes em `components/bundle.css`.

| Variante | Classe | Onde usar |
| --- | --- | --- |
| Primário | `sd-btn--primary` | Ação principal em fundo claro: "Quero um orçamento", "Falar no WhatsApp". No máximo um por bloco. |
| Secundário | `sd-btn--secondary` | Ação alternativa ao lado do primário: "Ver projetos". |
| Destaque | `sd-btn--accent` | Ação principal sobre fundo escuro (surface-hero, rodapé, post). Nunca em fundo claro. |

- Altura mínima 48px (área de toque). Texto no estilo `button` (17px, 500).
- Verbo + objeto, em primeira pessoa do cliente: "Quero um orçamento", não "Solicite orçamento".
- Ícone opcional à esquerda, em traço (Lucide, 20px). O do WhatsApp é o único ícone de marca permitido.
- Foco: anel `focus` de 2px, afastado 2px.

```html
<a class="sd-btn sd-btn--primary" href="https://wa.me/55XXXXXXXXXXX">Falar no WhatsApp</a>
<a class="sd-btn sd-btn--secondary" href="/projetos">Ver projetos</a>
```
