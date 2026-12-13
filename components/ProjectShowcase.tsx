"use client";

const projects = [
  { name: "ConcursoPro", slug: "concursopro", url: "https://concursopro.fincontrolx.com.br/", description: "Concursos por formação, cidade e tempo estimado de viagem." },
  { name: "Zakan Fit", slug: "zakanfit", url: "https://zakanfit.fincontrolx.com.br/", description: "Tecnologia e experiências para o universo fitness." },
  { name: "Cyber Security", slug: "cyber-security", url: "https://cyber-security.fincontrolx.com.br/", description: "Segurança da informação e continuidade para empresas." },
  { name: "Estágio Pro", slug: "estagiopro", url: "https://estagiopro.fincontrolx.com.br/", description: "Ferramentas e orientação para a jornada acadêmica." },
  { name: "Prof. Matemática", slug: "prof-matematica", url: "https://prof-matematica.fincontrolx.com.br/", description: "Aulas particulares e diagnóstico de matemática." },
  { name: "Teacher Letícia", slug: "teacherleticia", url: "https://teacherleticia.fincontrolx.com.br/", description: "Conteúdo e recursos para alunos de inglês." },
  { name: "FinControlX", slug: "fincontrolx", url: "https://fincontrolx.com.br/", description: "Plataforma de controle e inteligência financeira." },
] as const;

/** Copy public/previews to the consuming Next.js app's public/previews directory. */
export function ProjectShowcase() {
  return (
    <section aria-labelledby="portfolio-title" className="bg-[#09090B] px-6 py-16 text-white">
      <div className="mx-auto max-w-7xl">
        <p className="text-xs font-semibold uppercase tracking-[0.2em] text-[#D4AF37]">Projetos selecionados</p>
        <h2 id="portfolio-title" className="mt-3 text-3xl font-semibold sm:text-4xl">Experiências em movimento</h2>
        <div className="mt-8 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {projects.map((project) => (
            <a key={project.slug} href={project.url} target="_blank" rel="noopener noreferrer"
              className="group first:sm:col-span-2 first:lg:col-span-3 overflow-hidden rounded-2xl border border-zinc-800 bg-[#121215] transition-colors hover:border-[#D4AF37] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-[#FACC15]">
              <div className={project.slug === "concursopro" ? "relative aspect-[32/25] overflow-hidden bg-black" : "relative aspect-[16/10] overflow-hidden bg-black"}>
                <video src={`/previews/${project.slug}.mp4`} poster={`/previews/${project.slug}.jpg`} autoPlay loop muted playsInline preload="none" aria-hidden="true"
                  className="h-full w-full object-cover object-top transition-transform duration-500 motion-reduce:hidden group-hover:scale-[1.03]" />
                <img src={`/previews/${project.slug}.jpg`} alt="" className="hidden h-full w-full object-cover object-top motion-reduce:block" />
                <span className="absolute bottom-3 left-3 rounded-full border border-[#D4AF37] bg-[#09090B] px-3 py-1.5 text-xs font-semibold text-[#FACC15]">Abrir site ↗</span>
              </div>
              <div className="p-4">
                <div className="flex items-center gap-2"><span aria-hidden="true" className="h-2 w-2 rounded-full bg-[#D4AF37]" /><h3 className="font-semibold">{project.name}</h3><span className="rounded border border-[#D4AF37]/40 px-1.5 py-0.5 text-[10px] uppercase text-[#FDE68A]">Web</span></div>
                <p className="mt-2 text-sm text-zinc-400">{project.description}</p>
                <span className="sr-only"> (abre em nova aba)</span>
              </div>
            </a>
          ))}
        </div>
      </div>
    </section>
  );
}
