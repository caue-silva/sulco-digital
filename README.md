# Sulco Digital

Site da Sulco Digital: criação de sites, SEO, sistemas e IA em Pilar do Sul, SP.

## Como atualizar

1. Edite as páginas em `src/pages/` e as partes comuns em `src/partials/`.
2. Gere o site:

   ```bash
   python3 build.py
   ```

3. Confira localmente:

   ```bash
   python3 -m http.server 4321 --directory Site
   ```

4. Faça commit e push. A Vercel publica a pasta `Site/` automaticamente.

## Estrutura

- `Site/`: o site pronto, publicado pela Vercel.
- `src/pages/`: o conteúdo de cada página.
- `src/partials/`: cabeçalho, rodapé e estrutura comum.
- `build.py`: gera as páginas, o `sitemap.xml` e o `robots.txt`.
- `Design System/`: referência de cores, tipografia e componentes.
