# Como o portfólio funciona

[Visitar a galeria](https://pagueseguro.github.io/PAGUESEGURO/) · [Voltar ao perfil](https://github.com/PAGUESEGURO)

## Os sete sites

[projects.json](../portfolio/projects.json) define os nomes, as URLs, a ordem e as cores do ConcursoPro, Cyber Security, Estágio Pro, FinControlX, Prof. Matemática, Teacher Letícia e Zakan Fit. A lista alimenta o gerador do perfil, a página interativa, o componente para Next.js e a [captura de prévias](previews.md). A publicação só usa essa seleção explícita.

O README combina imagens estáticas e links individuais. O site oferece controles de vídeo e carrega a física 3D e os efeitos em pixel art apenas quando solicitados.

## A assinatura de Wesley

[assinatura.py](../scripts/assinatura.py) calcula os pontos da curva de `f(x) = (x² − 1)²`. Os mínimos em −1 e 1 tocam o eixo horizontal. O máximo local em 0 forma o meio do W. O SVG usa a mesma escala nos dois eixos e mostra a curva inteira mesmo sem animação. Os contornos das letras usam Space Grotesk e Manrope, instaladas com o portfólio.

Para regenerar a assinatura, instale as dependências de `portfolio/` com `npm ci` e as de `scripts/requirements-visuals.txt` no ambiente Python. Na raiz, rode `python scripts/assinatura.py`. O calendário e o cabeçalho respeitam a preferência por movimento reduzido.

## Atividade

- [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) gera os dois cartões. Ajuste a constante `THEME` em [cards.py](../scripts/cards.py) para trocar o fundo, as bordas, os ícones e o texto diretamente pela URL. O [painel](../scripts/painel.py) usa os valores desses cartões para desenhar duas áreas de largura e altura idênticas. Até 540 px, as áreas são empilhadas. A cada execução, o script verifica se as métricas estão presentes no SVG. Em caso de falha do serviço externo, mantém a última versão válida publicada em `output`.
- [Platane/snk](https://github.com/Platane/snk) fornece o calendário de contribuições. O script [board.py](../scripts/board.py) lê as intensidades originais e calcula uma rota que volta ao ponto de partida sem cruzar o próprio corpo. As semanas parciais têm casas neutras nas extremidades para completar o tabuleiro. Os SVGs claro e escuro usam o mesmo fundo azul-marinho, com contornos diferentes para cada tema. O [workflow](../.github/workflows/snake.yml) publica na branch `output` a cada 12 horas.
- [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme) serviu de referência para a organização dos destaques e das estatísticas.

## Bastidores e estúdio

As visualizações históricas retratam apenas o repositório público do perfil até a [revisão 8240a99](https://github.com/PAGUESEGURO/PAGUESEGURO/commit/8240a9990d4ff3646b110d04a70d838339959841). São 28 commits e 95 alterações em arquivos. Um mesmo arquivo pode aparecer mais de uma vez. Os dados do filme e da tabela usam dias UTC. Datas exibidas por outros serviços podem seguir outro fuso.

- [Git-Sim](https://github.com/initialcommit-com/git-sim) gerou o [diagrama da branch](../portfolio/public/media/git-branch.svg) com `git-sim --img-format svg branch proxima-versao`. A referência é simulada.
- [Gource](https://github.com/acaudwell/Gource) desenhou a árvore de arquivos em vídeo. A versão para web usa H.264 sem áudio em 1280 × 720, acelerada em 2×.
- [PyGWalker](https://github.com/Kanaries/pygwalker) transforma os dados públicos em uma visualização explorável no navegador. A tabela inclui apenas dia, hash curto, pasta, formato, operação e contagem. O arquivo [CSV](../portfolio/public/media/atividade.csv) acompanha a página.
- O filme **O ritmo dos commits** tem desenho original em Canvas e usa o estilo [Data Storytelling de Lemo-Opuscar, por Lemomo (LemoLab)](https://github.com/lemomo-ai/lemo-opuscar/tree/main/styles/dataviz). A adaptação usa a série do perfil, rótulos em português e eixos por dia ativo. [Licença da referência](https://creativecommons.org/licenses/by/4.0/).
- **Sete peças** usa [React Three Fiber](https://github.com/pmndrs/react-three-fiber) com [React Three Rapier](https://github.com/pmndrs/react-three-rapier) para simular colisões e impulsos. Cada cor corresponde a um projeto. A cena requer WebGL.
- **Aurora** usa o efeito [PixelFX](https://github.com/patch-gg/pixelfx) com uma segunda paleta dourada. [Licença MIT de Patch e Hugo Duprez](../portfolio/public/PixelFX-LICENSE.txt).

## Atualizar e testar

Use Node.js 22.12+ ou 24. Dentro de `portfolio/` execute os comandos abaixo.

```sh
npm ci
npm run catalog
npm run build
npm run preview
```

`npm run catalog` regenera o README e copia os pôsteres e vídeos selecionados. O build recusa divergências entre o README e os dados. A pasta `portfolio/dist` contém os artefatos estáticos que vão para a raiz da branch `gh-pages`, mantendo o histórico de publicações. A branch `output` é exclusiva do gráfico de contribuições.

Na raiz do repositório, com Python e o Chromium do Playwright instalados, rode `python scripts/test_gallery.py`. Os testes verificam os endereços, as sete prévias, as quatro larguras, as cenas e o carregamento do PyGWalker.

Para regenerar a série histórica, instale [as dependências de visualização](../scripts/requirements-visuals.txt) em um ambiente Python 3.12 isolado. Execute `python scripts/activity.py` na raiz e `node film.mjs` dentro de `portfolio/` com o FFmpeg no PATH. Para mudar o período, atualize também as datas, os números e as referências da página. Os vídeos e o explorador representam o recorte documentado. A geração automática é reservada aos cartões e à animação de contribuições.
