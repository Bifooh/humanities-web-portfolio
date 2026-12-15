import { CitedImage } from '../components/CitedImage'
import { modernReferences, modernWorks, overview } from '../data/twentiethCentury'

export function TwentiethCentury() {
  return <>
    <div className="period-heading modern-heading"><p>03 / 20TH CENTURY</p><h1>A world in motion.</h1><span>Conflict, freedom, art, and the Information Revolution.</span></div>
    <section className="section modern-overview" aria-labelledby="modern-overview-title">
      <div className="page-grid"><div className="section-intro"><p className="section-kicker">CULTURAL OVERVIEW</p><h2 id="modern-overview-title">A century that changed how we see</h2><p className="section-description">Five paragraphs on conflict, political change, modern art, mass media, and the Information Revolution.</p></div>
        <article className="essay-longform"><p>{overview.opening} <u>{overview.thesis}</u></p>
          {overview.paragraphs.map((paragraph, index) => <div key={index}><p>{paragraph}</p>{index === 0 && <CitedImage src="/images/cold-war-map.png" alt="Map showing Cold War alliances and nonaligned areas in 1959" caption="Cold War alliances in 1959 · Sémhur / FocalPoint · CC BY-SA 3.0" href="https://commons.wikimedia.org/wiki/File:Cold_War_Map_1959.png" />}{index === 2 && <CitedImage src="/images/berlin-wall.jpg" alt="Construction workers building the Berlin Wall in 1961" caption="Berlin Wall construction, 20 November 1961 · National Archives · public domain" href="https://commons.wikimedia.org/wiki/File:Berlin_Wall_1961-11-20.jpg" />}</div>)}</article></div>
    </section>
    <div className="section-transition"><span>FROM CONTEXT TO WORKS</span><p>Four works show how artists and composers challenged old forms and reimagined modern experience.</p></div>
    <section className="section modern-works" aria-labelledby="modern-works-title"><div className="wide-heading"><p className="section-kicker">ART & MUSIC</p><h2 id="modern-works-title">Four close readings</h2><p>Explore the museum, concert hall, and composer records linked with each analysis.</p></div><div className="modern-work-grid">{modernWorks.map((work, index) => <article className="modern-work-card" key={work.title}><span className="mini-label">0{index + 1} / {work.type}</span><h3>{work.title}</h3><p className="modern-work-meta">{work.maker} · {work.date}</p><p>{work.analysis}</p><a className="text-link" href={work.source} target="_blank" rel="noreferrer">View {work.venue} ↗</a></article>)}</div></section>
    <section className="section century-references"><div className="wide-heading"><p className="section-kicker">SOURCES</p><h2>Research and credits</h2></div><ul>{modernReferences.map((source) => <li key={source.url}><a href={source.url} target="_blank" rel="noreferrer">{source.label} ↗</a></li>)}</ul></section>
  </>
}
