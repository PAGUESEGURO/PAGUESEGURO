import { readFileSync, writeFileSync, copyFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";
import assert from "node:assert/strict";

const root = fileURLToPath(new URL("../", import.meta.url));
const path = (name) => resolve(root, name);
const projects = JSON.parse(
  readFileSync(path("portfolio/projects.json"), "utf8"),
);
const profile = "https://github.com/PAGUESEGURO";
const media = "https://raw.githubusercontent.com/PAGUESEGURO/PAGUESEGURO";
const site = "https://pagueseguro.github.io/PAGUESEGURO/";
const gallery = site + "#projetos";
const fincontrolx = projects.find((project) => project.id === "fincontrolx");
assert.ok(fincontrolx, "O rodapé precisa do link do FinControlX.");
const stats = "https://github-readme-stats.vercel.app/api";
const theme =
  "username=PAGUESEGURO&locale=pt-br&bg_color=0B1423&title_color=FFD893&text_color=EEF3FD&icon_color=62E6C3&border_color=293D58&border_radius=14&disable_animations=true";
const statCard =
  stats +
  "?" +
  theme +
  "&show_icons=true&hide_rank=true&hide=stars,issues,prs,contribs&include_all_commits=true&cache_seconds=43200&custom_title=Atividade%20p%C3%BAblica&card_width=360&line_height=37";
const languages =
  stats +
  "/top-langs/?" +
  theme +
  "&layout=compact&card_width=360&custom_title=Linguagens%20p%C3%BAblicas";
const esc = (value) => value.replaceAll("&", "&amp;");
const poster = (p) => media + "/main/public/previews/" + p.id + ".jpg";

assert.equal(projects.length, 7);
assert.equal(new Set(projects.map((p) => p.url)).size, projects.length);
assert.equal(new Set(projects.map((p) => p.id)).size, projects.length);
mkdirSync(path("portfolio/public/sites"), { recursive: true });
for (const p of projects) {
  assert.match(p.id, /^[a-z0-9-]+$/);
  assert.match(p.url, /^https:\/\/([a-z0-9-]+\.)?fincontrolx\.com\.br\/$/);
  for (const ext of ["jpg", "mp4"]) {
    const file = p.id + "." + ext;
    copyFileSync(
      path("public/previews/" + file),
      path("portfolio/public/sites/" + file),
    );
  }
}
const [first, ...others] = projects;
function card(p) {
  return `<td width="50%" valign="top">
      <a href="${p.url}"><img src="${poster(p)}" width="100%" alt="Página inicial de ${p.name}" /></a>
      <br /><strong><a href="${p.url}">${p.name} ↗</a></strong><br />
      ${p.summary}<br /><sub><a href="${site}#${p.id}">Ver demonstração</a></sub>
    </td>`;
}
const pairs = [];
for (let i = 0; i < others.length; i += 2) {
  pairs.push(
    `  <tr>\n    ${card(others[i])}\n    ${card(others[i + 1])}\n  </tr>`,
  );
}
const readme = `<!-- Gerado por scripts/catalog.mjs a partir de portfolio/projects.json -->
<img src="${media}/main/assets/assinatura.svg" alt="Olá, eu sou Wesley de Carvalho. Desenvolvedor full stack e professor de matemática. O W de Wesley é o gráfico da função f(x) = (x² − 1)²." width="100%" />

Dou aulas de **matemática** em Porto Feliz (SP) e crio aplicações web com **TypeScript, React, Next.js e PostgreSQL**.

Na lousa, a curva de \`f(x) = (x² − 1)²\` desenha o **W** de Wesley. Aqui, [usei Python e SVG para dar movimento ao traço](${profile}/PAGUESEGURO/blob/main/scripts/assinatura.py).

**[Ver os sete projetos em movimento ↗](${gallery})** &nbsp; · &nbsp; [LinkedIn](https://www.linkedin.com/in/wesleyccs) &nbsp; · &nbsp; [WhatsApp](https://wa.me/5511999397997) &nbsp; · &nbsp; [E-mail](mailto:wesleyccs24@gmail.com)

## [${first.name} ↗](${first.url})

**${first.summary}** ${first.description}

<a href="${first.url}"><img src="${poster(first)}" alt="Busca com filtros de formação e cidade, lista de concursos e mapa de deslocamento" width="100%" /></a>

[Buscar concursos](${first.url}) · [Assistir à prévia](${site}#${first.id})

<details>
<summary>Como construí o ConcursoPro</summary>

- O Next.js entrega a primeira lista no HTML. Os filtros ficam na URL e o React cancela as consultas antigas.
- No celular, a lista abre primeiro. O mapa em Leaflet carrega sob demanda e agrupa os editais por município.
- O Supabase reúne os dados no PostgreSQL. No painel, uma visualização e um favorito representam ações diferentes.
- Os testes com TypeScript e Playwright cobrem a busca, os filtros, a navegação pelo teclado e as falhas de consulta.

</details>

## Mais projetos

<table>
${pairs.join("\n")}
</table>

## Atividade no GitHub

<p align="center">
  <a href="${profile}?tab=overview"><img src="${esc(statCard)}" width="48%" alt="Commits públicos no GitHub" /></a>
  <a href="${profile}?tab=repositories"><img src="${esc(languages)}" width="48%" alt="Linguagens dos repositórios públicos" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="${media}/output/contribuicoes-noite.svg" />
  <img src="${media}/output/contribuicoes.svg" alt="Animação das contribuições de Wesley no GitHub" width="100%" />
</picture>

<sub>Os cartões usam dados públicos. O gráfico de contribuições é atualizado duas vezes por dia.</sub>

## Bastidores do perfil

<a href="${site}#bastidores"><img src="${media}/main/portfolio/public/media/gource.jpg" width="48%" alt="Vídeo da árvore de arquivos com Gource" /></a>
<a href="${site}#estudio"><img src="${media}/main/portfolio/public/media/ritmo.jpg" width="48%" alt="Animação do ritmo dos commits" /></a>

- **[Histórico do perfil](${site}#bastidores)** · Assista à evolução dos arquivos no Gource ou veja a simulação de uma branch com Git-Sim.
- **[Explorar os dados](${site}media/dados.html)** · Compare datas, pastas e formatos de arquivo no PyGWalker.
- **[Estúdio visual](${site}#estudio)** · Assista ao gráfico animado, movimente sete peças em 3D ou experimente uma aurora em pixel art.

[Como foram feitos os visuais](${profile}/PAGUESEGURO/blob/main/docs/visuais.md) · [Falar comigo](mailto:wesleyccs24@gmail.com)

<a href="${fincontrolx.url}"><img src="${media}/main/assets/fincontrolx.svg" width="100%" alt="FinControlX" /></a>
`;
if (process.argv.includes("--check")) {
  assert.equal(
    readFileSync(path("README.md"), "utf8").replaceAll("\r", ""),
    readme,
    "README desatualizado. Execute npm run catalog.",
  );
} else {
  writeFileSync(path("README.md"), readme);
}
console.log(
  "OK ·",
  projects.length,
  "projetos e",
  projects.length * 2,
  "mídias",
);
