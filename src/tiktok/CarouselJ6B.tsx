// Carrousel J-6 — version B « un chiffre par photo » : grand chiffre en bas à gauche,
// petit trait orange Strava, légende courte. Même photos et mêmes chiffres que la version A.
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { NEUTRE } from "./neutre";

const shadow = "0 0 4px rgba(0,0,0,0.6), 0 4px 22px rgba(0,0,0,0.5)";
const T = { fontFamily: NEUTRE.font, color: "white", textShadow: shadow };
const cover = { width: "100%", height: "100%", objectFit: "cover" as const };
const img = (n: string) => staticFile(`car-j6/${n}.jpg`);
const ORANGE = "#FC5200";
const N = 8;

type Slide = { photo: string; pos?: string; filter?: string; kicker: string; big: string; bigSize?: number; caption?: string; top?: boolean };
const SLIDES: Slide[] = [
  { photo: "sommet", pos: "50% 55%", kicker: "J-6", big: "Il me reste 6 jours pour être capable de courir 26 km", bigSize: 92, caption: "Ma prépa en chiffres", top: true },
  { photo: "piste-dos", pos: "50% 45%", kicker: "En 6 semaines, j’ai couru", big: "227 km", bigSize: 220, caption: "soit 8 fois la distance de la course" },
  { photo: "nuages", pos: "50% 70%", kicker: "J’ai grimpé", big: "6 048 m", bigSize: 220, caption: "de D+ : 10 fois le dénivelé de la course" },
  { photo: "epuise", pos: "50% 25%", kicker: "Je me suis entraîné", big: "36 h", bigSize: 240, caption: "et certains jours, j’en pouvais plus" },
  { photo: "cascade", pos: "50% 55%", filter: "contrast(1.25) saturate(1.2) brightness(0.9)", kicker: "Ma plus grosse semaine", big: "41 km", bigSize: 220, caption: "8 h 31 d’effort, du 26 octobre au 1er novembre" },
  { photo: "groupe-mer", pos: "50% 55%", kicker: "Et surtout", big: "jamais tout seul", bigSize: 120, caption: "merci à tous ceux qui ont couru avec moi" },
  { photo: "casquette", pos: "50% 55%", kicker: "Il reste", big: "6 jours", bigSize: 200, caption: "repos, étirements, bonne nutrition" },
  { photo: "affiche", pos: "50% 30%", kicker: "Rendez-vous le 6 décembre", big: "26 km", bigSize: 200, caption: "560 m de D+ · Leu Trail des Musées · Saint-Leu" },
];

export const CarouselJ6B: React.FC = () => {
  const i = useCurrentFrame();
  const { height } = useVideoConfig();
  const tall = height > 1500;
  const s = SLIDES[i] ?? SLIDES[0];
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <Img src={img(s.photo)} style={{ ...cover, objectPosition: s.pos, filter: s.filter }} />
      <AbsoluteFill style={{ background: s.top ? "linear-gradient(180deg, rgba(0,0,0,0.45) 0%, rgba(0,0,0,0) 45%)" : "linear-gradient(180deg, rgba(0,0,0,0) 40%, rgba(0,0,0,0.25) 60%, rgba(0,0,0,0.78) 100%)" }} />
      <AbsoluteFill style={{ justifyContent: s.top ? "flex-start" : "flex-end", padding: s.top ? `${tall ? 240 : 90}px 70px 0 70px` : `0 70px ${tall ? 330 : 110}px 70px` }}>
        <div style={{ width: 90, height: 10, borderRadius: 5, backgroundColor: ORANGE, marginBottom: 26 }} />
        <div style={{ ...T, fontWeight: 600, fontSize: 46 }}>{s.kicker}</div>
        <div style={{ ...T, fontWeight: 800, fontSize: s.bigSize ?? 160, lineHeight: 1, letterSpacing: -3, margin: "8px 0 14px" }}>{s.big}</div>
        {s.caption ? <div style={{ ...T, fontWeight: 500, fontSize: 40, lineHeight: 1.25, maxWidth: 900, opacity: 0.95 }}>{s.caption}</div> : null}
      </AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "flex-end", padding: tall ? "250px 60px" : "50px 60px" }}>
        <div style={{ ...T, fontWeight: 700, fontSize: 30, opacity: 0.9 }}>{i + 1}/{N}</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
