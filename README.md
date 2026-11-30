# Desvendar Psicologia — site

Site estático (sem WordPress). Publicado em `public_html/` pelo deploy do cPanel (`.cpanel.yml`).

## Estrutura
- `index.html` — página inicial
- `abordagens/` — página Abordagens
- `blog/` — lista de artigos; cada artigo fica em `/<slug>/` (mesmas URLs do WordPress antigo)
- `assets/` — imagens, `style.css` (estilos do site) e `pages.css` (páginas internas)
- `conteudo/posts/` — texto de cada artigo (HTML simples)
- `tools/build_pages.py` — gera as páginas internas: `python3 tools/build_pages.py`
- `.cpanel.yml` — o que o cPanel copia para `public_html/` a cada deploy

## Novo artigo ou capa
- Texto novo: `conteudo/posts/<slug>.html` + uma entrada em `POSTS` no `tools/build_pages.py`, depois rodar o script.
- Capa: salvar como `assets/capa-<slug>.jpg` (1200×630 px). O script usa a capa automaticamente.
- Novas pastas de artigo precisam entrar na lista do `.cpanel.yml`.

## Publicar
Depois de enviar as mudanças ao GitHub: cPanel → Git Version Control → Manage → aba
"Pull or Deploy" → **Update from Remote** → **Deploy HEAD Commit**.
