import React, {
  Component,
  Suspense,
  lazy,
  useEffect,
  useRef,
  useState,
} from "react";
import { createRoot } from "react-dom/client";
import {
  ArrowLeft,
  ArrowRight,
  ArrowUpRight,
  Pause,
  Play,
  RotateCcw,
  ExternalLink,
  Mail,
  GitBranch,
  BarChart3,
  Box,
  Film,
  Sparkles,
} from "lucide-react";
import projects from "../projects.json";
import "@fontsource-variable/manrope/index.css";
import "@fontsource-variable/space-grotesk/index.css";
import "./style.css";

const PhysicsStage = lazy(() => import("./PhysicsStage"));
const Aurora = lazy(() => import("./Aurora"));
const pages = {
  projetos: "Projetos",
  bastidores: "Bastidores",
  estudio: "Estúdio",
};
const github = "https://github.com/PAGUESEGURO";
const num = (i) => String(i).padStart(2, "0");

function Showcase({ selected }) {
  const [playing, setPlaying] = useState(false);
  const video = useRef(null);
  const p = projects[selected];
  const move = (step) => {
    location.hash =
      projects[(selected + step + projects.length) % projects.length].id;
  };
  async function toggle() {
    const player = video.current;
    if (player.paused) {
      try {
        await player.play();
      } catch {
        window.open(player.src, "_blank", "noopener");
      }
    } else player.pause();
  }
  return (
    <section aria-label="Seleção de projetos" style={{ "--tone": p.color }}>
      <div className="showcase">
        <div className="intro enter">
          <div className="eyebrow">
            <i /> {p.category} <span>/</span> {num(selected + 1)} de{" "}
            {num(projects.length)}
          </div>
          <h1 aria-live="polite">{p.name}</h1>
          <p>{p.description}</p>
          <div className="buttons">
            <a className="action" href={p.url} target="_blank" rel="noreferrer">
              Abrir site <ArrowUpRight />
            </a>
            <button onClick={toggle} className="ghost">
              {playing ? <Pause /> : <Play />}{" "}
              {playing ? "Pausar vídeo" : "Ver prévia"}
            </button>
          </div>
          <div className="arrows">
            <button onClick={() => move(-1)} aria-label="Projeto anterior">
              <ArrowLeft />
            </button>
            <div className="measure">
              {projects.map((x, i) => (
                <b key={x.id} className={i === selected ? "active" : ""} />
              ))}
            </div>
            <button onClick={() => move(1)} aria-label="Próximo projeto">
              <ArrowRight />
            </button>
          </div>
        </div>
        <div className="browser enter">
          <div className="chrome">
            <span className="dots">● ● ●</span>
            <a href={p.url} rel="noreferrer" target="_blank">
              {new URL(p.url).hostname}
            </a>
            <ExternalLink size={14} />
          </div>
          <video
            ref={video}
            aria-label={`Prévia sem som de ${p.name}`}
            muted
            playsInline
            preload="none"
            src={`./sites/${p.id}.mp4`}
            poster={`./sites/${p.id}.jpg`}
            onPlay={() => setPlaying(true)}
            onPause={() => setPlaying(false)}
            onEnded={() => setPlaying(false)}
            onClick={toggle}
          />
        </div>
      </div>
      <div className="section-label">
        <h2>Todos os projetos</h2>
        <span>01 — 07</span>
      </div>
      <nav className="index" aria-label="Todos os projetos">
        {projects.map((item, i) => (
          <a
            key={item.id}
            href={"#" + item.id}
            aria-current={i === selected ? "true" : undefined}
            style={{ "--swatch": item.color }}
          >
            <img src={`./sites/${item.id}.jpg`} alt="" />
            <div>
              <i />
              {item.name}
            </div>
          </a>
        ))}
      </nav>
    </section>
  );
}

function Behind() {
  return (
    <section className="subpage enter">
      <div className="eyebrow">
        <GitBranch /> GitHub / PAGUESEGURO
      </div>
      <h1>Como o perfil evoluiu</h1>
      <p>
        28 commits no repositório público do perfil entre agosto e dezembro de
        2026. O recorte termina na{" "}
        <a
          href={
            github +
            "/PAGUESEGURO/commit/8240a9990d4ff3646b110d04a70d838339959841"
          }
        >
          revisão 8240a99
        </a>
        .
      </p>
      <div className="grid">
        <article>
          <video
            muted
            playsInline
            controls
            preload="none"
            aria-label="Evolução dos arquivos do perfil, sem áudio"
            src="./media/gource.mp4"
            poster="./media/gource.jpg"
          />
          <div>
            <span>Gource / 21 s</span>
            <h2>A árvore de arquivos</h2>
            <p>
              Os pontos representam arquivos. Cada ramo aparece conforme o
              histórico do perfil ganha pastas, prévias e documentação.
            </p>
          </div>
        </article>
        <article>
          <a
            className="graph"
            href="./media/git-branch.svg"
            target="_blank"
            rel="noreferrer"
          >
            <img
              src="./media/git-branch.svg"
              alt="Cinco commits e a simulação da nova branch proxima-versao"
            />
          </a>
          <div>
            <span>Git-Sim / SVG</span>
            <h2>Uma nova branch</h2>
            <p>
              Veja onde o comando <code>git branch proxima-versao</code> criaria
              uma referência. A simulação mantém o histórico original.
            </p>
          </div>
        </article>
      </div>
      <aside className="data">
        <div>
          <h2>95 alterações em arquivos</h2>
          <p>
            Compare pastas, datas e formatos com o PyGWalker. Os dados também
            estão disponíveis em{" "}
            <a href="./media/atividade.csv" download>
              CSV
            </a>
            .
          </p>
        </div>
        <a href="./media/dados.html" className="action">
          <BarChart3 /> Explorar dados
        </a>
      </aside>
    </section>
  );
}

class Boundary extends Component {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  render() {
    return this.state.failed ? (
      <p role="status">
        O navegador não conseguiu abrir a cena. Experimente a animação de dados.
      </p>
    ) : (
      this.props.children
    );
  }
}

const demos = [
  {
    title: "O ritmo dos commits",
    tool: "Lemo-Opuscar",
    icon: Film,
    info: "Cada ponto mostra um dia com atividade. A linha soma os commits do perfil por data em UTC, até a revisão 8240a99.",
  },
  {
    title: "Sete peças",
    tool: "React Three Rapier",
    icon: Box,
    info: "Cada peça tem a cor de um projeto. Clique em uma delas para dar um impulso ou use o botão abaixo.",
  },
  {
    title: "Aurora",
    tool: "PixelFX",
    icon: Sparkles,
    info: "Uma aurora em pixel art desenhada no navegador. Alterne entre a paleta original e a dourada.",
  },
];
function Studio() {
  const [active, setActive] = useState(0);
  const [run, setRun] = useState(false);
  const [round, setRound] = useState(0);
  const demo = demos[active];
  return (
    <section className="subpage enter">
      <div className="eyebrow">Experimentos visuais</div>
      <h1>Estúdio</h1>
      <div className="tabs">
        {demos.map(({ title, icon: Icon }, i) => (
          <button
            className="ghost"
            key={title}
            aria-pressed={active === i}
            onClick={() => {
              setActive(i);
              setRun(false);
            }}
          >
            <Icon />
            {title}
          </button>
        ))}
      </div>
      <div className="stage">
        <div className="screen">
          {active === 0 ? (
            <video
              preload="none"
              aria-label="Gráfico animado dos commits acumulados do perfil, sem áudio"
              controls
              playsInline
              muted
              src="./media/ritmo.mp4"
              poster="./media/ritmo.jpg"
            />
          ) : !run ? (
            <button className="action" onClick={() => setRun(true)}>
              <Play />
              Iniciar {active === 1 ? "cena 3D" : "aurora"}
            </button>
          ) : (
            <Boundary key={active + "-" + round}>
              <Suspense fallback={<p role="status">Carregando a cena…</p>}>
                {active === 1 ? <PhysicsStage /> : <Aurora />}
              </Suspense>
            </Boundary>
          )}
        </div>
        <div className="notes">
          <span>{demo.tool}</span>
          <h2>{demo.title}</h2>
          <p>{demo.info}</p>
          {run && (
            <div className="buttons">
              <button className="ghost" onClick={() => setRound((v) => v + 1)}>
                <RotateCcw />
                Reiniciar
              </button>
              <button className="ghost" onClick={() => setRun(false)}>
                Encerrar
              </button>
            </div>
          )}
          {active === 0 && <a href="#bastidores">Ver dados de origem ↗</a>}
        </div>
      </div>
    </section>
  );
}

function App() {
  const [hash, setHash] = useState(location.hash.slice(1));
  useEffect(() => {
    function change() {
      setHash(location.hash.slice(1));
      window.scrollTo({ top: 0, behavior: "instant" });
    }
    window.addEventListener("hashchange", change);
    return () => window.removeEventListener("hashchange", change);
  }, []);
  const selected = Math.max(
    0,
    projects.findIndex((p) => p.id === hash),
  );
  const page = Object.hasOwn(pages, hash) ? hash : "projetos";
  useEffect(() => {
    document.title = `${page === "projetos" ? projects[selected].name : pages[page]} · Wesley de Carvalho`;
  }, [selected, page]);
  return (
    <div className="wrap">
      <a
        href="#conteudo"
        className="skip"
        onClick={(e) => {
          e.preventDefault();
          document.querySelector("main").focus();
        }}
      >
        Pular para o conteúdo
      </a>
      <header>
        <a href="#projetos" className="brand">
          <img src="./wc.svg" alt="" /> Wesley de Carvalho
        </a>
        <nav aria-label="Seções">
          {Object.entries(pages).map(([key, label]) => (
            <a
              key={key}
              href={"#" + key}
              aria-current={key === page ? "page" : undefined}
            >
              {label}
            </a>
          ))}
        </nav>
        <a href={github} className="git">
          GitHub <ArrowUpRight />
        </a>
      </header>
      <main id="conteudo" tabIndex="-1">
        {page === "estudio" ? (
          <Studio />
        ) : page === "bastidores" ? (
          <Behind />
        ) : (
          <Showcase key={selected} selected={selected} />
        )}
      </main>
      <footer>
        <span>Wesley de Carvalho · Desenvolvedor Full Stack</span>
        <a href="mailto:wesleyccs24@gmail.com">
          <Mail /> E-mail
        </a>
        <a href="https://www.linkedin.com/in/wesleyccs">
          LinkedIn <ArrowUpRight />
        </a>
        <a href={github + "/PAGUESEGURO/blob/main/docs/visuais.md"}>Créditos</a>
      </footer>
    </div>
  );
}
createRoot(document.getElementById("root")).render(<App />);
