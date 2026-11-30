# Desvendar Psicologia — site

Site estático (HTML + CSS + JS no próprio `index.html`).

- `index.html` — página inteira
- `assets/` — imagens (logos, fotos, depoimentos)
- `.cpanel.yml` — instrui o cPanel/HostGator a copiar o site para `public_html/` a cada deploy

## Trocar uma imagem
Substitua o arquivo em `assets/` mantendo o mesmo nome (ou ajuste o nome no `index.html`).

## Publicar
Depois de salvar as mudanças no GitHub: cPanel → Git Version Control → Manage → aba
"Pull or Deploy" → **Update from Remote** → **Deploy HEAD Commit**.
