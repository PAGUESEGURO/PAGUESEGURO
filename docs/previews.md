# Prévias dos projetos

O perfil usa o cabeçalho vetorial `assets/assinatura.svg` e uma imagem estática do ConcursoPro em `public/previews/concursopro.jpg`. Mantenha a imagem vinculada à aplicação e atualize o texto alternativo quando a jornada mudar.

## Capturar a página publicada

Instale FFmpeg, Python, Playwright e Chromium. Execute na raiz deste repositório.

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/capture_previews.py --site concursopro
```

A captura do ConcursoPro espera o primeiro resultado e as fontes. Usa um navegador temporário sem login, seleciona apenas os cookies essenciais e volta ao topo. Produz um JPG de 1.280 × 1.000 px para o GitHub e um MP4 para o componente web. O parâmetro opcional `--mobile arquivo.png` registra a visão de 390 × 844 px com densidade 2×.

Confira os arquivos antes de publicar. Nenhuma prévia deve mostrar dados de uma conta ou do dispositivo de quem executa o script. A captura falha quando a lista está vazia para evitar publicar uma tela de erro como apresentação do produto.

## Portfólio em Next.js

O arquivo `components/ProjectShowcase.tsx` usa React e Tailwind. A lista e a ordem vêm de `portfolio/projects.json`. Copie esse JSON junto com o componente, mantendo a estrutura de pastas. Copie o componente e `public/previews/` para os caminhos equivalentes da aplicação. O primeiro projeto recebe a largura da grade. O vídeo é silencioso e o componente apresenta uma imagem estática quando a pessoa prefere movimento reduzido.

Sem `--site` o script atualiza os sete destaques do portfólio web. Os seis projetos anteriores conservam a geração de WebP animado para compatibilidade. O README não depende dessas animações.
