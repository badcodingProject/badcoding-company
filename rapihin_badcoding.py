from pathlib import Path
import shutil
import textwrap

frontend = Path.home() / "badcoding-company" / "frontend"

if not frontend.exists():
    raise SystemExit("Folder frontend tidak ditemukan: ~/badcoding-company/frontend")

WA_NUMBER_DISPLAY = "081271808121"
WA_NUMBER_LINK = "6281271808121"
EMAIL = "badcoding3@gmail.com"
IG_URL = "https://www.instagram.com/badcodingproject?igsh=MWw3MmtzdjIxNm1z&utm_source=qr"
WA_TEXT = "Halo%20BadCoding%20Project%2C%20saya%20mau%20diskusi%20project%20website%20atau%20aplikasi."

def write(rel_path, content):
    path = frontend / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")
    print(f"UPDATED: {path}")

def tpl(content):
    return (
        textwrap.dedent(content)
        .lstrip()
        .replace("__WA_NUMBER_DISPLAY__", WA_NUMBER_DISPLAY)
        .replace("__WA_NUMBER_LINK__", WA_NUMBER_LINK)
        .replace("__WA_TEXT__", WA_TEXT)
        .replace("__EMAIL__", EMAIL)
        .replace("__IG_URL__", IG_URL)
    )

images = frontend / "public" / "images"
images.mkdir(parents=True, exist_ok=True)

target = images / "bambang-python.png"
if not target.exists():
    for name in ["bambang.png", "bambang-badcoding.png"]:
        src = images / name
        if src.exists():
            shutil.copy2(src, target)
            print(f"COPIED: {src} -> {target}")
            break

write("src/styles/global.css", """
@import "tailwindcss";

:root {
  color-scheme: dark;
  --bc-bg: #020617;
  --bc-cyan: #29c5ff;
  --bc-cyan-soft: #8be7ff;
  --bc-orange: #ff934d;
  --bc-text: #f5f8ff;
  --bc-muted: #a5b4cc;
  --bc-line: rgba(255, 255, 255, 0.1);
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  overflow-x: hidden;
  color: var(--bc-text);
  background:
    radial-gradient(circle at 12% 18%, rgba(255, 147, 77, 0.11), transparent 24%),
    radial-gradient(circle at 86% 16%, rgba(41, 197, 255, 0.18), transparent 30%),
    radial-gradient(circle at 48% 110%, rgba(67, 97, 238, 0.16), transparent 34%),
    linear-gradient(135deg, #020617 0%, #050b1d 48%, #071831 100%);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

body::after {
  content: "";
  position: fixed;
  inset: 0;
  z-index: -2;
  pointer-events: none;
  background-image:
    linear-gradient(rgba(255,255,255,.032) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.032) 1px, transparent 1px);
  background-size: 42px 42px;
  mask-image: radial-gradient(circle at center, black, transparent 72%);
}

a {
  color: inherit;
  text-decoration: none;
}

::selection {
  background: var(--bc-cyan);
  color: #03111f;
}

.bc-container {
  width: min(1220px, calc(100% - 2rem));
  margin-inline: auto;
}

.deck {
  scroll-snap-type: y mandatory;
}

.deck-section {
  position: relative;
  min-height: 100svh;
  scroll-snap-align: start;
  display: flex;
  align-items: center;
  overflow: hidden;
  padding: 8.3rem 0 4.2rem;
}

.deck-section::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  opacity: .76;
  background:
    radial-gradient(circle at var(--x, 80%) var(--y, 20%), rgba(41,197,255,.13), transparent 30%),
    radial-gradient(circle at 10% 80%, rgba(255,147,77,.11), transparent 28%);
}

.hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.02fr) minmax(390px, .82fr);
  align-items: center;
  gap: clamp(2rem, 5vw, 4.8rem);
}

.hero-copy {
  max-width: 760px;
}

.hero-title {
  font-size: clamp(3.1rem, 5.9vw, 5.7rem);
  line-height: .96;
  letter-spacing: -0.064em;
  font-weight: 950;
}

.hero-desc,
.slide-text,
.bc-muted {
  color: var(--bc-muted);
  line-height: 1.9;
}

.slide-subtitle {
  font-size: clamp(2rem, 4vw, 4rem);
  line-height: 1.02;
  letter-spacing: -0.055em;
  font-weight: 950;
}

.slide-kicker,
.bc-kicker {
  display: inline-flex;
  align-items: center;
  gap: .65rem;
  border: 1px solid rgba(41, 197, 255, .28);
  color: var(--bc-cyan-soft);
  background: rgba(41, 197, 255, .08);
  border-radius: 999px;
  padding: .72rem 1rem;
  font-size: .86rem;
  font-weight: 850;
}

.hero-visual-card {
  position: relative;
  min-height: 560px;
  border-radius: 2.3rem;
  border: 1px solid rgba(255,255,255,.11);
  background:
    linear-gradient(180deg, rgba(255,255,255,.055), rgba(255,255,255,.015)),
    radial-gradient(circle at 50% 42%, rgba(41,197,255,.22), transparent 44%),
    radial-gradient(circle at 60% 80%, rgba(255,147,77,.13), transparent 36%),
    rgba(5, 15, 34, .66);
  backdrop-filter: blur(18px);
  box-shadow:
    0 28px 80px rgba(0, 0, 0, .32),
    inset 0 1px 0 rgba(255,255,255,.06);
  overflow: hidden;
}

.hero-visual-card::after {
  content: "";
  position: absolute;
  inset: 1rem;
  border-radius: 1.8rem;
  border: 1px solid rgba(255,255,255,.08);
  pointer-events: none;
}

.hero-mascot,
.mascot-img {
  position: absolute;
  inset: 4.8rem 1.2rem 1.2rem;
  background-image: url('/images/bambang-python.png');
  background-size: contain;
  background-position: center bottom;
  background-repeat: no-repeat;
  filter: drop-shadow(0 28px 50px rgba(0,0,0,.42));
}

.mascot-img {
  inset: 0;
}

.hero-mini-card {
  position: absolute;
  z-index: 4;
  border: 1px solid rgba(255,255,255,.11);
  background: rgba(3, 11, 27, .78);
  backdrop-filter: blur(18px);
  border-radius: 1.25rem;
  box-shadow: 0 18px 45px rgba(0,0,0,.28);
}

.hero-mini-card.top {
  left: 1.2rem;
  top: 1.2rem;
  padding: 1rem 1.1rem;
}

.hero-mini-card.bottom {
  right: 1.2rem;
  bottom: 1.2rem;
  max-width: 310px;
  padding: 1rem 1.1rem;
}

.glass-card,
.bc-card {
  border: 1px solid var(--bc-line);
  background:
    linear-gradient(180deg, rgba(255,255,255,.055), rgba(255,255,255,.018)),
    rgba(7, 18, 38, .72);
  backdrop-filter: blur(18px);
  border-radius: 2rem;
  box-shadow:
    0 28px 70px rgba(0, 0, 0, .28),
    inset 0 1px 0 rgba(255,255,255,.06);
}

.bc-card-soft {
  border: 1px solid rgba(255,255,255,.09);
  background: rgba(255,255,255,.035);
  border-radius: 1.4rem;
}

.neon-card {
  position: relative;
  border: 1px solid rgba(255,255,255,.1);
  background: rgba(255,255,255,.035);
  border-radius: 1.6rem;
  overflow: hidden;
  transition: transform .28s ease, border-color .28s ease, background .28s ease;
}

.neon-card:hover {
  transform: translateY(-8px) scale(1.01);
  border-color: rgba(41,197,255,.25);
  background: rgba(255,255,255,.055);
}

.bc-btn-primary,
.bc-btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: .7rem;
  border-radius: 999px;
  font-weight: 900;
  padding: 1rem 1.45rem;
  transition: transform .25s ease;
}

.bc-btn-primary {
  color: #04111e;
  background: linear-gradient(135deg, var(--bc-cyan) 0%, #1ea5ff 100%);
  box-shadow: 0 18px 45px rgba(41, 197, 255, .24);
}

.bc-btn-secondary {
  color: white;
  border: 1px solid rgba(255,255,255,.13);
  background: rgba(255,255,255,.04);
}

.bc-btn-primary:hover,
.bc-btn-secondary:hover {
  transform: translateY(-3px);
}

.bc-tag {
  display: inline-flex;
  align-items: center;
  border-radius: 999px;
  border: 1px solid rgba(255,255,255,.09);
  background: rgba(255,255,255,.04);
  padding: .78rem 1rem;
  font-size: .87rem;
  font-weight: 800;
  color: #dce9ff;
}

.progress-line {
  position: fixed;
  left: 0;
  top: 0;
  z-index: 100;
  width: 100%;
  height: 3px;
  background: rgba(255,255,255,.06);
}

.progress-line span {
  display: block;
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, var(--bc-orange), var(--bc-cyan));
  box-shadow: 0 0 24px rgba(41,197,255,.55);
}

.slide-dots {
  position: fixed;
  right: 1.25rem;
  top: 50%;
  transform: translateY(-50%);
  z-index: 80;
  display: grid;
  gap: .75rem;
}

.slide-dot {
  width: .72rem;
  height: .72rem;
  border-radius: 999px;
  border: 1px solid rgba(255,255,255,.28);
  background: rgba(255,255,255,.12);
  transition: .25s ease;
}

.slide-dot.is-active {
  height: 2rem;
  background: linear-gradient(180deg, var(--bc-cyan), var(--bc-orange));
  border-color: transparent;
  box-shadow: 0 0 22px rgba(41,197,255,.36);
}

.mascot-stage {
  position: relative;
  min-height: 520px;
}

.mascot-glow {
  position: absolute;
  inset: 7%;
  border-radius: 999px;
  background:
    radial-gradient(circle, rgba(41,197,255,.22), transparent 58%),
    radial-gradient(circle at 30% 70%, rgba(255,147,77,.16), transparent 42%);
  filter: blur(18px);
}

.orb {
  position: absolute;
  border-radius: 999px;
  filter: blur(60px);
  pointer-events: none;
}

.orb-cyan {
  background: rgba(41,197,255,.18);
}

.orb-orange {
  background: rgba(255,147,77,.15);
}

.float-a {
  animation: floatA 7s ease-in-out infinite;
}

.float-b {
  animation: floatB 9s ease-in-out infinite;
}

@keyframes floatA {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  50% { transform: translateY(-18px) rotate(1.5deg); }
}

@keyframes floatB {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  50% { transform: translateY(18px) rotate(-1.5deg); }
}

.marquee {
  display: flex;
  overflow: hidden;
  user-select: none;
  gap: 1rem;
  mask-image: linear-gradient(90deg, transparent, black 12%, black 88%, transparent);
}

.marquee-track {
  display: flex;
  min-width: 100%;
  shrink: 0;
  align-items: center;
  gap: 1rem;
  animation: marquee 24s linear infinite;
}

@keyframes marquee {
  to {
    transform: translateX(calc(-100% - 1rem));
  }
}

@media (max-width: 1120px) {
  .hero-grid {
    grid-template-columns: 1fr;
  }

  .hero-copy {
    max-width: 920px;
  }

  .hero-visual-card {
    min-height: 500px;
  }
}

@media (max-width: 1023px) {
  .deck {
    scroll-snap-type: none;
  }

  .deck-section {
    min-height: auto;
    scroll-snap-align: none;
    padding: 6.5rem 0 3.5rem;
  }

  .slide-dots {
    display: none;
  }

  .hero-title {
    font-size: clamp(2.8rem, 11vw, 4.4rem);
  }

  .slide-subtitle {
    font-size: clamp(2rem, 8vw, 3.5rem);
  }

  .mascot-stage {
    min-height: 420px;
  }
}

@media (max-width: 640px) {
  .bc-container {
    width: min(100% - 1.1rem, 1220px);
  }

  .hero-visual-card {
    min-height: 430px;
    border-radius: 1.5rem;
  }

  .hero-mascot {
    inset: 4.5rem .6rem .6rem;
  }

  .hero-mini-card.bottom {
    left: .8rem;
    right: .8rem;
    bottom: .8rem;
    max-width: none;
  }

  .hero-mini-card.top {
    left: .8rem;
    top: .8rem;
  }

  .glass-card,
  .bc-card {
    border-radius: 1.4rem;
  }

  .neon-card {
    border-radius: 1.2rem;
  }
}
""")

write("src/components/Navbar.astro", tpl("""
---
const currentPath = Astro.url.pathname;
const whatsappUrl = 'https://wa.me/__WA_NUMBER_LINK__?text=__WA_TEXT__';

const menus = [
  { label: 'Beranda', href: '/' },
  { label: 'Layanan', href: '/layanan' },
  { label: 'Portofolio', href: '/portofolio' },
  { label: 'Proses Kerja', href: '/proses-kerja' },
  { label: 'Tentang Kami', href: '/tentang-kami' },
  { label: 'Blog', href: '/blog' },
  { label: 'Kontak', href: '/kontak' },
];
---

<header class="fixed left-0 right-0 top-0 z-50 border-b border-white/8 bg-slate-950/55 backdrop-blur-2xl">
  <nav class="bc-container flex items-center justify-between py-4">
    <a href="/" class="flex items-center gap-3">
      <span class="inline-flex h-11 w-11 items-center justify-center rounded-2xl border border-white/10 bg-white/5 text-lg font-black text-cyan-300">
        BC
      </span>

      <div class="leading-tight">
        <div class="text-lg font-black tracking-tight">
          <span class="text-orange-400">Bad</span><span class="text-cyan-300">Coding</span><span class="text-white">Project</span>
        </div>
        <div class="hidden text-[10px] uppercase tracking-[0.28em] text-slate-400 sm:block">Web & App Development</div>
      </div>
    </a>

    <div class="hidden items-center gap-6 lg:flex">
      {menus.map((menu) => {
        const active = currentPath === menu.href;
        return (
          <a
            href={menu.href}
            class:list={[
              "text-sm font-semibold transition",
              active ? "text-white" : "text-slate-300 hover:text-white"
            ]}
          >
            {menu.label}
          </a>
        );
      })}
    </div>

    <div class="hidden lg:block">
      <a href={whatsappUrl} target="_blank" rel="noreferrer" class="bc-btn-primary px-6 py-3 text-sm">
        Diskusikan Project
      </a>
    </div>

    <button
      id="mobile-menu-button"
      class="inline-flex h-11 w-11 items-center justify-center rounded-2xl border border-white/10 bg-white/5 text-white lg:hidden"
      aria-label="Toggle menu"
    >
      ☰
    </button>
  </nav>

  <div id="mobile-menu" class="hidden border-t border-white/8 bg-slate-950/95 lg:hidden">
    <div class="bc-container grid gap-4 py-5">
      {menus.map((menu) => {
        const active = currentPath === menu.href;
        return (
          <a
            href={menu.href}
            class:list={[
              "rounded-2xl px-4 py-3 text-sm font-semibold transition",
              active ? "bg-white/10 text-white" : "bg-white/[0.03] text-slate-300 hover:bg-white/[0.06] hover:text-white"
            ]}
          >
            {menu.label}
          </a>
        );
      })}
      <a href={whatsappUrl} target="_blank" rel="noreferrer" class="bc-btn-primary mt-1 px-5 py-3 text-sm">
        Diskusikan Project
      </a>
    </div>
  </div>
</header>

<script>
  const button = document.querySelector('#mobile-menu-button');
  const menu = document.querySelector('#mobile-menu');

  button?.addEventListener('click', () => {
    menu?.classList.toggle('hidden');
  });
</script>
"""))

write("src/components/Footer.astro", tpl("""
---
const whatsappUrl = 'https://wa.me/__WA_NUMBER_LINK__?text=__WA_TEXT__';
const email = '__EMAIL__';
const instagramUrl = '__IG_URL__';
---

<footer class="border-t border-white/8 bg-slate-950/70 py-14">
  <div class="bc-container grid gap-10 md:grid-cols-2 lg:grid-cols-4">
    <div>
      <div class="flex items-center gap-3">
        <span class="inline-flex h-10 w-10 items-center justify-center rounded-2xl border border-white/10 bg-white/5 text-lg font-black text-cyan-300">
          BC
        </span>
        <div class="text-lg font-black tracking-tight">
          <span class="text-orange-400">Bad</span><span class="text-cyan-300">Coding</span><span class="text-white">Project</span>
        </div>
      </div>

      <p class="bc-muted mt-4 text-sm">
        Berawal dari kelompok skripsi, berkembang menjadi tim web & app development
        yang dibangun untuk jangka panjang.
      </p>
    </div>

    <div>
      <h4 class="text-sm font-black uppercase tracking-[0.25em] text-slate-300">BadCoding Project</h4>
      <div class="mt-4 grid gap-3 text-sm text-slate-400">
        <a href="/tentang-kami" class="hover:text-white">Tentang Kami</a>
        <a href="/portofolio" class="hover:text-white">Portofolio</a>
        <a href="/blog" class="hover:text-white">Blog</a>
        <a href="/kontak" class="hover:text-white">Kontak</a>
      </div>
    </div>

    <div>
      <h4 class="text-sm font-black uppercase tracking-[0.25em] text-slate-300">Layanan</h4>
      <div class="mt-4 grid gap-3 text-sm text-slate-400">
        <a href="/layanan" class="hover:text-white">Website Development</a>
        <a href="/layanan" class="hover:text-white">Web App Development</a>
        <a href="/layanan" class="hover:text-white">Mobile App Development</a>
        <a href="/layanan" class="hover:text-white">UI/UX Design</a>
        <a href="/layanan" class="hover:text-white">Maintenance</a>
      </div>
    </div>

    <div>
      <h4 class="text-sm font-black uppercase tracking-[0.25em] text-slate-300">Kontak & Sosial</h4>
      <div class="mt-4 grid gap-3 text-sm text-slate-400">
        <a href={whatsappUrl} target="_blank" rel="noreferrer" class="hover:text-white">
          WhatsApp Business: __WA_NUMBER_DISPLAY__
        </a>
        <a href={`mailto:${email}`} class="hover:text-white">
          Email: {email}
        </a>
        <a href={instagramUrl} target="_blank" rel="noreferrer" class="hover:text-white">
          Instagram BadCoding Project
        </a>
        <span>GitHub: menyusul</span>
        <span>LinkedIn: menyusul</span>
      </div>
    </div>
  </div>

  <div class="bc-container mt-10">
    <div class="h-px bg-gradient-to-r from-transparent via-white/10 to-transparent"></div>
    <div class="mt-6 flex flex-col gap-3 text-sm text-slate-500 md:flex-row md:items-center md:justify-between">
      <p>© 2026 BadCoding Project. Built for long-term growth.</p>
      <p>“Bad” di nama, bagus di hasil.</p>
    </div>
  </div>
</footer>
"""))

write("src/pages/index.astro", tpl("""
---
import BaseLayout from '../layouts/BaseLayout.astro';
import Navbar from '../components/Navbar.astro';
import Footer from '../components/Footer.astro';

const whatsappUrl = 'https://wa.me/__WA_NUMBER_LINK__?text=__WA_TEXT__';
const email = '__EMAIL__';
const instagramUrl = '__IG_URL__';

const services = [
  ['Website Development', 'Company profile, landing page, dan website bisnis dengan visual kuat.'],
  ['Web App Development', 'Dashboard, booking system, admin panel, dan sistem internal custom.'],
  ['Mobile App Development', 'Aplikasi mobile untuk memperluas pengalaman digital bisnis.'],
  ['UI/UX Design', 'Flow, wireframe, dan tampilan yang enak dipakai.'],
  ['Maintenance', 'Support teknis, update fitur, perbaikan bug, dan optimasi.'],
  ['IT Consultation', 'Bantu susun arah digital sebelum project dibangun.'],
];

const team = [
  ['Ahmad Khalifah Al Fath', 'Al / Junettt', 'Founder · Vision & Direction'],
  ['Henri Ardianto', 'Hento / Henri Cilacap', 'Co-Founder · Development'],
  ['Rafli Andrias Saputra', 'Kiwil', 'Co-Founder · Collaboration'],
];

const stacks = ['Astro', 'TypeScript', 'Tailwind CSS', 'GSAP', 'Laravel', 'Filament', 'PostgreSQL', 'PHP', 'JavaScript'];

const works = [
  ['NaturaBook', 'Booking Platform', 'Sistem booking digital untuk wisata, tiket, dan layanan berbasis web.'],
  ['Huacheng Building Materials', 'Company Profile', 'Website profil perusahaan bilingual dengan katalog dan admin panel.'],
  ['Business Website', 'Custom Website', 'Website bisnis yang dibangun sesuai kebutuhan brand dan tujuan usaha.'],
];

const process = [
  ['01', 'Discovery', 'Ngobrol santai tapi jelas untuk memahami masalah dan tujuan project.'],
  ['02', 'Planning', 'Susun struktur, fitur, flow, dan prioritas supaya project tidak asal jalan.'],
  ['03', 'Design', 'Bikin tampilan modern, responsive, dan punya karakter sesuai brand.'],
  ['04', 'Development', 'Bangun sistem dengan stack yang kuat dan enak dikembangkan.'],
  ['05', 'Testing', 'Cek bug, responsif, performa, dan pengalaman penggunaan.'],
  ['06', 'Launch', 'Deploy, online-kan, lalu lanjut maintenance dan improvement.'],
];
---

<BaseLayout title="BadCoding Project - Web & App Development">
  <div class="progress-line"><span id="progress-bar"></span></div>

  <div class="slide-dots" aria-label="Slide navigation">
    <a class="slide-dot" href="#hero"></a>
    <a class="slide-dot" href="#about"></a>
    <a class="slide-dot" href="#team"></a>
    <a class="slide-dot" href="#services"></a>
    <a class="slide-dot" href="#portfolio"></a>
    <a class="slide-dot" href="#process"></a>
    <a class="slide-dot" href="#cta"></a>
  </div>

  <Navbar />

  <main class="deck">
    <section id="hero" class="deck-section">
      <div class="orb orb-cyan right-[4%] top-[10%] h-72 w-72"></div>
      <div class="orb orb-orange left-[4%] bottom-[8%] h-60 w-60"></div>

      <div class="bc-container hero-grid">
        <div class="hero-copy slide-content">
          <span class="slide-kicker">⚡ Web & App Development Partner</span>

          <h1 class="hero-title mt-6">
            Website & aplikasi modern buat bisnis yang ingin
            <span class="text-cyan-300"> tampil beda</span>.
          </h1>

          <p class="hero-desc mt-7">
            BadCoding Project membantu membangun company profile, web app, dashboard admin,
            sistem booking, dan solusi digital custom dengan desain atraktif, rapi, dan siap dikembangkan.
          </p>

          <div class="mt-8 flex flex-wrap gap-4">
            <a href={whatsappUrl} target="_blank" rel="noreferrer" class="bc-btn-primary magnet">
              Diskusikan Project
              <span>↗</span>
            </a>
            <a href="#about" class="bc-btn-secondary magnet">
              Lihat Cerita
              <span>↓</span>
            </a>
          </div>

          <div class="mt-8 grid gap-3 sm:grid-cols-3">
            <div class="bc-card-soft p-4">
              <div class="text-2xl font-black text-cyan-300">3</div>
              <div class="mt-1 text-xs font-bold uppercase tracking-[.2em] text-slate-400">Founding Team</div>
            </div>
            <div class="bc-card-soft p-4">
              <div class="text-2xl font-black text-orange-300">Web</div>
              <div class="mt-1 text-xs font-bold uppercase tracking-[.2em] text-slate-400">Development</div>
            </div>
            <div class="bc-card-soft p-4">
              <div class="text-2xl font-black text-white">App</div>
              <div class="mt-1 text-xs font-bold uppercase tracking-[.2em] text-slate-400">Custom System</div>
            </div>
          </div>

          <div class="mt-8 marquee max-w-2xl">
            <div class="marquee-track">
              {stacks.map((stack) => <span class="bc-tag">{stack}</span>)}
            </div>
            <div class="marquee-track" aria-hidden="true">
              {stacks.map((stack) => <span class="bc-tag">{stack}</span>)}
            </div>
          </div>
        </div>

        <div class="hero-visual-card slide-visual">
          <div class="hero-mini-card top">
            <div class="text-xs font-black uppercase tracking-[.25em] text-orange-300">Mascot</div>
            <div class="mt-1 text-xl font-black text-white">Bambang Python</div>
          </div>

          <div class="hero-mascot float-b"></div>

          <div class="hero-mini-card bottom">
            <div class="text-xs font-black uppercase tracking-[.25em] text-cyan-300">Kontak Cepat</div>
            <div class="mt-2 grid gap-1 text-sm font-bold text-white">
              <a href={whatsappUrl} target="_blank" rel="noreferrer" class="hover:text-cyan-300">WA: __WA_NUMBER_DISPLAY__</a>
              <a href={`mailto:${email}`} class="hover:text-cyan-300">Email: {email}</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="about" class="deck-section">
      <div class="bc-container grid items-center gap-10 lg:grid-cols-[.9fr_1.1fr]">
        <div class="slide-visual">
          <div class="glass-card p-5">
            <div class="relative min-h-[500px] overflow-hidden rounded-[1.6rem] border border-white/10 bg-[linear-gradient(135deg,rgba(41,197,255,.18),rgba(255,147,77,.10))]">
              <div class="mascot-img"></div>

              <div class="absolute bottom-5 left-5 right-5 rounded-3xl border border-white/10 bg-slate-950/75 p-5 backdrop-blur-xl">
                <div class="text-xs font-black uppercase tracking-[.25em] text-cyan-300">Origin Story</div>
                <div class="mt-2 text-2xl font-black">Dari skripsi, lanjut jadi visi.</div>
              </div>
            </div>
          </div>
        </div>

        <div class="slide-content">
          <span class="slide-kicker">📖 Tentang BadCoding</span>
          <h2 class="slide-subtitle mt-6">
            Ini bukan cuma nama kelompok. Ini rencana yang sudah lama dipikirin.
          </h2>

          <div class="slide-text mt-7 space-y-4">
            <p>
              BadCoding Project berawal dari ide Ahmad Khalifah Al Fath atau Al,
              yang di internet dikenal sebagai Junettt. Ide ini sudah ada dari sekitar
              dua tahun sebelumnya, tapi waktu itu belum jelas siapa yang akan diajak jalan bareng.
            </p>
            <p>
              Saat skripsi kelompok dimulai, Al mengajak Henri Ardianto atau Hento,
              yang biasa dikenal sebagai Henri Cilacap. Ketika tim masih kurang satu orang,
              Rafli Andrias Saputra alias Kiwil akhirnya ikut bergabung.
            </p>
            <p>
              Nama BadCoding lahir dari teori kebalikan: pakai kata “Bad” biar hasilnya harus bagus.
              Simpel, aneh dikit, tapi gampang diingat.
            </p>
          </div>
        </div>
      </div>
    </section>

    <section id="team" class="deck-section">
      <div class="bc-container">
        <div class="slide-content max-w-4xl">
          <span class="slide-kicker">👥 Founding Team</span>
          <h2 class="slide-subtitle mt-6">Tiga orang, tiga karakter, satu arah yang sama.</h2>
          <p class="slide-text mt-5 max-w-2xl">
            BadCoding sekarang dibangun pelan-pelan sebagai sampingan dulu. Kalau nanti sudah besar,
            ramai, dan stabil, baru bisa di-all in sebagai perusahaan digital yang serius.
          </p>
        </div>

        <div class="mt-10 grid gap-5 lg:grid-cols-3">
          {team.map(([name, alias, role], index) => (
            <div class="neon-card tilt-card p-7">
              <div class="text-6xl font-black text-white/10">0{index + 1}</div>
              <div class="mt-6 text-xs font-black uppercase tracking-[.25em] text-cyan-300">{role}</div>
              <h3 class="mt-4 text-2xl font-black text-white">{name}</h3>
              <p class="mt-3 text-lg font-bold text-orange-300">{alias}</p>
              <p class="slide-text mt-5 text-sm">
                Bagian dari pondasi awal BadCoding Project dan perjalanan menuju web & app development yang lebih serius.
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>

    <section id="services" class="deck-section">
      <div class="bc-container">
        <div class="grid items-end gap-8 lg:grid-cols-[.9fr_1.1fr]">
          <div class="slide-content">
            <span class="slide-kicker">🛠 Layanan Utama</span>
            <h2 class="slide-subtitle mt-6">Yang kami bangun untuk bantu bisnis masuk ke digital.</h2>
          </div>

          <p class="slide-text">
            Fokus kami bukan sekadar bikin tampilan, tapi membangun website dan aplikasi
            yang bisa dipakai, dikembangkan, dan mendukung kebutuhan bisnis nyata.
          </p>
        </div>

        <div class="mt-10 grid gap-5 md:grid-cols-2 xl:grid-cols-3">
          {services.map(([title, desc]) => (
            <div class="neon-card tilt-card p-6">
              <div class="mb-5 inline-flex rounded-2xl bg-cyan-400/10 px-3 py-2 text-sm font-black text-cyan-300">{title}</div>
              <p class="slide-text text-sm">{desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>

    <section id="portfolio" class="deck-section">
      <div class="bc-container">
        <div class="slide-content">
          <span class="slide-kicker">💼 Portofolio</span>
          <h2 class="slide-subtitle mt-6 max-w-4xl">Project sebagai bukti arah, bukan cuma omongan.</h2>
        </div>

        <div class="mt-10 grid gap-5 lg:grid-cols-3">
          {works.map(([title, type, desc]) => (
            <article class="neon-card tilt-card overflow-hidden">
              <div class="relative h-48 bg-[linear-gradient(135deg,rgba(41,197,255,.26),rgba(255,147,77,.16))]">
                <div class="absolute inset-6 rounded-3xl border border-white/10 bg-slate-950/30"></div>
                <div class="absolute bottom-5 left-5 rounded-2xl bg-slate-950/70 px-4 py-3 backdrop-blur-xl">
                  <div class="text-xs font-black uppercase tracking-[.25em] text-orange-300">{type}</div>
                </div>
              </div>

              <div class="p-6">
                <h3 class="text-2xl font-black">{title}</h3>
                <p class="slide-text mt-3 text-sm">{desc}</p>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section id="process" class="deck-section">
      <div class="bc-container">
        <div class="slide-content max-w-4xl">
          <span class="slide-kicker">⚙ Proses Kerja</span>
          <h2 class="slide-subtitle mt-6">Alurnya jelas dari ngobrol, desain, development, sampai launch.</h2>
        </div>

        <div class="mt-10 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {process.map(([num, title, desc]) => (
            <div class="neon-card p-6">
              <div class="text-5xl font-black text-cyan-300">{num}</div>
              <h3 class="mt-4 text-2xl font-black">{title}</h3>
              <p class="slide-text mt-3 text-sm">{desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>

    <section id="cta" class="deck-section">
      <div class="bc-container">
        <div class="glass-card relative overflow-hidden p-8 md:p-12">
          <div class="orb orb-cyan -right-10 -top-10 h-72 w-72"></div>
          <div class="orb orb-orange -bottom-20 left-20 h-72 w-72"></div>

          <div class="relative grid items-center gap-10 lg:grid-cols-[1fr_.85fr]">
            <div class="slide-content">
              <span class="slide-kicker">📩 Final Slide</span>
              <h2 class="slide-subtitle mt-6">Punya ide website atau aplikasi? Kita bahas dulu.</h2>
              <p class="slide-text mt-6 max-w-2xl">
                Hubungi BadCoding Project lewat WhatsApp Business atau email.
                Kita mulai dari diskusi santai, lalu susun arah project yang jelas.
              </p>

              <div class="mt-8 grid gap-3 sm:grid-cols-2">
                <a href={whatsappUrl} target="_blank" rel="noreferrer" class="bc-btn-primary magnet">
                  WhatsApp Business
                </a>
                <a href={`mailto:${email}`} class="bc-btn-secondary magnet">
                  Email BadCoding
                </a>
              </div>

              <div class="mt-6 flex flex-wrap gap-3">
                <span class="bc-tag">WA: __WA_NUMBER_DISPLAY__</span>
                <span class="bc-tag">Email: {email}</span>
                <a href={instagramUrl} target="_blank" rel="noreferrer" class="bc-tag">Instagram</a>
              </div>
            </div>

            <div class="mascot-stage min-h-[420px]">
              <div class="mascot-glow float-a"></div>
              <div class="mascot-img float-b"></div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <Footer />

  <script>
    import gsap from 'gsap';
    import { ScrollTrigger } from 'gsap/ScrollTrigger';
    import Lenis from 'lenis';

    gsap.registerPlugin(ScrollTrigger);

    const lenis = new Lenis({
      lerp: 0.08,
      smoothWheel: true,
      wheelMultiplier: 0.9,
    });

    lenis.on('scroll', ScrollTrigger.update);

    gsap.ticker.add((time) => {
      lenis.raf(time * 1000);
    });

    gsap.ticker.lagSmoothing(0);

    const sections = Array.from(document.querySelectorAll('.deck-section'));
    const dots = Array.from(document.querySelectorAll('.slide-dot'));
    const progressBar = document.querySelector('#progress-bar');

    sections.forEach((section, index) => {
      const content = section.querySelectorAll('.slide-content > *');
      const visual = section.querySelectorAll('.slide-visual, .neon-card, .glass-card, .bc-tag, .hero-visual-card');

      gsap.set(content, { opacity: 0, y: 54 });
      gsap.set(visual, { opacity: 0, y: 64, scale: 0.97 });

      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: section,
          start: 'top 70%',
          end: 'bottom 30%',
          toggleActions: 'play none none reverse',
          onEnter: () => activateDot(index),
          onEnterBack: () => activateDot(index),
        },
      });

      tl.to(content, {
        opacity: 1,
        y: 0,
        duration: 0.85,
        stagger: 0.1,
        ease: 'power3.out',
      })
      .to(visual, {
        opacity: 1,
        y: 0,
        scale: 1,
        duration: 0.85,
        stagger: 0.08,
        ease: 'power3.out',
      }, '-=0.5');
    });

    function activateDot(index) {
      dots.forEach((dot, dotIndex) => {
        dot.classList.toggle('is-active', dotIndex === index);
      });
    }

    activateDot(0);

    ScrollTrigger.create({
      start: 0,
      end: 'max',
      onUpdate: (self) => {
        if (progressBar) {
          progressBar.style.width = `${self.progress * 100}%`;
        }
      },
    });

    sections.forEach((section) => {
      section.addEventListener('mousemove', (event) => {
        const rect = section.getBoundingClientRect();
        const x = ((event.clientX - rect.left) / rect.width) * 100;
        const y = ((event.clientY - rect.top) / rect.height) * 100;
        section.style.setProperty('--x', `${x}%`);
        section.style.setProperty('--y', `${y}%`);
      });
    });

    document.querySelectorAll('.tilt-card').forEach((card) => {
      card.addEventListener('mousemove', (event) => {
        const rect = card.getBoundingClientRect();
        const x = event.clientX - rect.left;
        const y = event.clientY - rect.top;
        const rotateY = ((x / rect.width) - 0.5) * 10;
        const rotateX = ((y / rect.height) - 0.5) * -10;

        gsap.to(card, {
          rotateX,
          rotateY,
          transformPerspective: 900,
          transformOrigin: 'center',
          duration: 0.25,
          ease: 'power2.out',
        });
      });

      card.addEventListener('mouseleave', () => {
        gsap.to(card, {
          rotateX: 0,
          rotateY: 0,
          duration: 0.45,
          ease: 'elastic.out(1, 0.45)',
        });
      });
    });

    document.querySelectorAll('.magnet').forEach((button) => {
      button.addEventListener('mousemove', (event) => {
        const rect = button.getBoundingClientRect();
        const x = event.clientX - rect.left - rect.width / 2;
        const y = event.clientY - rect.top - rect.height / 2;

        gsap.to(button, {
          x: x * 0.15,
          y: y * 0.15,
          duration: 0.25,
          ease: 'power2.out',
        });
      });

      button.addEventListener('mouseleave', () => {
        gsap.to(button, {
          x: 0,
          y: 0,
          duration: 0.45,
          ease: 'elastic.out(1, 0.45)',
        });
      });
    });

    gsap.to('.orb-cyan', {
      x: 35,
      y: -25,
      duration: 6,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut',
    });

    gsap.to('.orb-orange', {
      x: -30,
      y: 30,
      duration: 7,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut',
    });
  </script>
</BaseLayout>
"""))

write("src/pages/kontak.astro", tpl("""
---
import BaseLayout from '../layouts/BaseLayout.astro';
import Navbar from '../components/Navbar.astro';
import Footer from '../components/Footer.astro';

const whatsappUrl = 'https://wa.me/__WA_NUMBER_LINK__?text=__WA_TEXT__';
const email = '__EMAIL__';
const instagramUrl = '__IG_URL__';
---

<BaseLayout title="Kontak - BadCoding Project">
  <Navbar />

  <main class="py-24 md:py-28">
    <section class="bc-container">
      <span class="bc-kicker">📩 Kontak</span>
      <h1 class="hero-title mt-6 max-w-4xl">Mari ngobrolin ide, project, atau kolaborasi bareng BadCoding Project.</h1>
      <p class="bc-muted mt-6 max-w-2xl">
        Hubungi kami lewat WhatsApp Business, email, atau Instagram BadCoding Project.
      </p>

      <div class="mt-10 grid gap-5 lg:grid-cols-[1fr_.9fr]">
        <div class="bc-card p-7">
          <div class="text-xs font-black uppercase tracking-[0.25em] text-cyan-300">Channel Utama</div>
          <h2 class="mt-3 text-3xl font-black text-white">WhatsApp Business</h2>
          <p class="bc-muted mt-4 text-sm">
            Cocok untuk tanya-tanya awal, diskusi kebutuhan, atau mulai pembicaraan project.
          </p>

          <div class="mt-7 flex flex-wrap gap-3">
            <a href={whatsappUrl} target="_blank" rel="noreferrer" class="bc-btn-primary">
              Chat WhatsApp
            </a>
            <a href={`mailto:${email}`} class="bc-btn-secondary">
              Kirim Email
            </a>
          </div>

          <div class="mt-6 grid gap-3 text-sm text-slate-300">
            <div class="bc-card-soft p-4">
              <div class="font-black text-white">WhatsApp</div>
              <a href={whatsappUrl} target="_blank" rel="noreferrer" class="mt-1 block text-cyan-300">
                __WA_NUMBER_DISPLAY__
              </a>
            </div>
            <div class="bc-card-soft p-4">
              <div class="font-black text-white">Email</div>
              <a href={`mailto:${email}`} class="mt-1 block text-cyan-300">
                {email}
              </a>
            </div>
          </div>
        </div>

        <div class="bc-card p-7">
          <div class="text-xs font-black uppercase tracking-[0.25em] text-orange-300">Sosial Media</div>
          <h2 class="mt-3 text-3xl font-black text-white">BadCoding Project</h2>
          <p class="bc-muted mt-4 text-sm">
            Instagram digunakan untuk update brand, karya, proses, dan komunikasi awal.
          </p>

          <div class="mt-7">
            <a
              href={instagramUrl}
              target="_blank"
              rel="noreferrer"
              class="bc-btn-secondary"
            >
              Buka Instagram
            </a>
          </div>

          <div class="mt-6 grid gap-4">
            <div class="bc-card-soft p-4">
              <div class="font-black text-white">Instagram</div>
              <div class="mt-1 text-sm text-slate-400">BadCoding Project</div>
            </div>
            <div class="bc-card-soft p-4">
              <div class="font-black text-white">GitHub</div>
              <div class="mt-1 text-sm text-slate-400">Menyusul</div>
            </div>
            <div class="bc-card-soft p-4">
              <div class="font-black text-white">LinkedIn</div>
              <div class="mt-1 text-sm text-slate-400">Menyusul</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <Footer />
</BaseLayout>
"""))

print("\nSELESAI PATCH RAPIH.")
print("Jalankan:")
print("cd ~/badcoding-company/frontend && npm run dev")
