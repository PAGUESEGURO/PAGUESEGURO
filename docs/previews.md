# Prévias dos projetos

O README usa os WebPs animados em `public/previews/`. Os mesmos projetos têm vídeos MP4 e imagens JPG para uso em páginas web. As gravações são públicas e não envolvem login nem ações nos sites.

## Atualizar as gravações

Instale Python, FFmpeg, `playwright` (`python -m pip install playwright`) e o navegador (`python -m playwright install chromium`). Na raiz do repositório, execute `python scripts/capture_previews.py`.

O Playwright grava em sua taxa nativa; não garante captura real em 60 fps. As prévias WebP são otimizadas para 12 fps e 640 pixels de largura. Revise os arquivos antes de publicá-los, especialmente depois de mudanças nas páginas.

## Usar no site

Copie `components/ProjectShowcase.tsx` para uma aplicação Next.js com React e Tailwind e copie `public/previews/` para a pasta `public/previews/` dessa aplicação. O componente usa MP4 silencioso, imagem de apoio e alternativa estática para preferência de movimento reduzido. Ajuste o local de importação e inclua `<ProjectShowcase />` na página escolhida.
