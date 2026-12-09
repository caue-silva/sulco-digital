# ServiceCard

Cartão de serviço com ícone, título e uma frase, usado em grade na seção "Serviços" do site.

- Estrutura: `.sd-card` > `.sd-card__icon` (ícone de traço em lima sobre grafite) + `h3.sd-card__title` + `p.sd-card__text`.
- O texto diz o resultado para o cliente, não a tecnologia: "Seu cliente acha você no Google e chama no WhatsApp", e não "Desenvolvimento web responsivo".
- Grade: `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))`, gap `space-6`.
- Os quatro serviços da Sulco: Sites, Sistemas sob medida, Inteligência artificial, Marketing digital. O consumidor escreve o texto de cada um.
- Sem sombra: o cartão se separa do fundo pela borda `border` e pelo `surface-card`.
