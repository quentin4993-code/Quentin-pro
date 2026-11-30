// Carrousel J-6 « Ma prépa en chiffres » (Instagram 1080×1350 et TikTok photo 1080×1920).
// Une diapositive par image (frame = numéro de diapo). Vraies photos + texte blanc simple, rien d'animé.
// Chiffres : captures Strava semaine par semaine (19 oct → 29 nov 2026), totaux calculés.
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { NEUTRE } from "./neutre";

const shadow = "0 0 4px rgba(0,0,0,0.85), 0 3px 16px rgba(0,0,0,0.55)";
const T = { fontFamily: NEUTRE.font, color: "white", textShadow: shadow, textAlign: "center" as const };
const cover = { width: "100%", height: "100%", objectFit: "cover" as const };
const img = (n: string) => staticFile(`car-j6/${n}.jpg`);

const WEEKS: [string, number, string, string, string][] = [
  ["19-25 oct", 38.73, "38,7 km", "1 319 m", "6 h 19"],
  ["26 oct-1 nov", 41.13, "41,1 km", "1 469 m", "8 h 31"],
  ["2-8 nov", 37.71, "37,7 km", "998 m", "5 h 16"],
  ["9-15 nov", 38.51, "38,5 km", "764 m", "4 h 38"],
  ["16-22 nov", 33.92, "33,9 km", "508 m", "5 h 23"],
  ["23-29 nov", 37.62, "37,6 km", "990 m", "5 h 48"],
];

const Grad: React.FC<{ top?: number; bottom?: number }> = ({ top = 0.5, bottom = 0 }) => (
  <AbsoluteFill
    style={{
      background: `linear-gradient(180deg, rgba(0,0,0,${top}) 0%, rgba(0,0,0,0) 45%, rgba(0,0,0,0) 60%, rgba(0,0,0,${bottom}) 100%)`,
    }}
  />
);

const Page: React.FC<{ n: number }> = ({ n }) => (
  <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "flex-end", padding: 40 }}>
    <div style={{ ...T, fontWeight: 600, fontSize: 30, opacity: 0.9 }}>{n}/8</div>
  </AbsoluteFill>
);

export const CarouselJ6: React.FC = () => {
  const i = useCurrentFrame();
  const { height } = useVideoConfig();
  const tall = height > 1500;
  const pad = tall ? 260 : 110;

  if (i === 0)
    return (
      <AbsoluteFill>
        <Img src={img("sommet")} style={{ ...cover, objectPosition: "50% 55%" }} />
        <Grad top={0.55} />
        <AbsoluteFill style={{ alignItems: "center", paddingTop: pad, gap: 18 }}>
          <div style={{ ...T, fontWeight: 800, fontSize: 118, lineHeight: 1.02, maxWidth: 940 }}>Ma prépa en chiffres</div>
          <div style={{ ...T, fontWeight: 600, fontSize: 48 }}>J-6 avant mon premier trail</div>
        </AbsoluteFill>
        <Page n={1} />
      </AbsoluteFill>
    );

  if (i === 1)
    return (
      <AbsoluteFill>
        <Img src={img("piste-dos")} style={{ ...cover, objectPosition: "50% 60%" }} />
        <Grad top={0.45} />
        <AbsoluteFill style={{ alignItems: "center", paddingTop: tall ? pad - 20 : 60, gap: 4 }}>
          <div style={{ ...T, fontWeight: 600, fontSize: 50, marginBottom: 10 }}>En 6 semaines</div>
          <div style={{ ...T, fontWeight: 800, fontSize: tall ? 150 : 124, lineHeight: 1.05 }}>227 km</div>
          <div style={{ ...T, fontWeight: 800, fontSize: tall ? 104 : 86, lineHeight: 1.1 }}>6 048 m de D+</div>
          <div style={{ ...T, fontWeight: 800, fontSize: tall ? 84 : 66, lineHeight: 1.15 }}>36 h d’entraînement</div>
        </AbsoluteFill>
        <Page n={2} />
      </AbsoluteFill>
    );

  if (i === 2) {
    const max = Math.max(...WEEKS.map((w) => w[1]));
    return (
      <AbsoluteFill style={{ backgroundColor: "black" }}>
        <Img src={img("groupe-mer")} style={{ ...cover, filter: "blur(18px) brightness(0.45)", transform: "scale(1.1)" }} />
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: tall ? 46 : 30 }}>
          <div style={{ ...T, fontWeight: 800, fontSize: 84 }}>Semaine par semaine</div>
          <div style={{ display: "flex", flexDirection: "column", gap: tall ? 34 : 22, width: 940 }}>
            {WEEKS.map(([label, km, kms, dp, h], k) => (
              <div key={k} style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", fontVariantNumeric: "tabular-nums" }}>
                  <div style={{ ...T, textAlign: "left", fontWeight: 600, fontSize: 36, width: 290 }}>{label}</div>
                  <div style={{ ...T, fontWeight: 800, fontSize: 44, width: 230 }}>{kms}</div>
                  <div style={{ ...T, fontWeight: 600, fontSize: 36, width: 200 }}>{dp}</div>
                  <div style={{ ...T, textAlign: "right", fontWeight: 600, fontSize: 36, width: 180 }}>{h}</div>
                </div>
                <div style={{ height: 12, borderRadius: 6, backgroundColor: "rgba(255,255,255,0.18)" }}>
                  <div style={{ height: 12, borderRadius: 6, width: `${(km / max) * 100}%`, backgroundColor: k === 1 ? "#FC5200" : "rgba(255,255,255,0.85)" }} />
                </div>
              </div>
            ))}
          </div>
          <div style={{ ...T, fontWeight: 600, fontSize: 36, opacity: 0.95 }}>Plus grosse semaine : 41 km et 8 h 31</div>
        </AbsoluteFill>
        <Page n={3} />
      </AbsoluteFill>
    );
  }

  if (i === 3)
    return (
      <AbsoluteFill>
        <Img src={img("nuages")} style={{ ...cover, objectPosition: "50% 85%" }} />
        <Grad top={0.35} />
        <AbsoluteFill style={{ alignItems: "center", paddingTop: pad - 20, gap: 10 }}>
          <div style={{ ...T, fontWeight: 600, fontSize: 50 }}>Ça fait</div>
          <div style={{ ...T, fontWeight: 800, fontSize: 82, lineHeight: 1.1, maxWidth: 960 }}>8 fois la distance de la course</div>
          <div style={{ ...T, fontWeight: 800, fontSize: 82, lineHeight: 1.1, maxWidth: 960 }}>10 fois son dénivelé</div>
        </AbsoluteFill>
        <Page n={4} />
      </AbsoluteFill>
    );

  if (i === 4)
    return (
      <AbsoluteFill style={{ backgroundColor: "black", gap: 6 }}>
        <div style={{ flex: 1, overflow: "hidden" }}>
          <Img src={img("cascade")} style={{ ...cover, objectPosition: "50% 62%", filter: "contrast(1.25) saturate(1.2) brightness(0.92)" }} />
        </div>
        <div style={{ flex: 1, overflow: "hidden" }}>
          <Img src={img("casquette")} style={{ ...cover, objectPosition: "50% 55%" }} />
        </div>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ backgroundColor: "rgba(0,0,0,0.5)", padding: "24px 44px", borderRadius: 28 }}>
            <div style={{ ...T, fontWeight: 800, fontSize: 76, lineHeight: 1.1, maxWidth: 900 }}>La Réunion comme terrain de jeu</div>
          </div>
        </AbsoluteFill>
        <Page n={5} />
      </AbsoluteFill>
    );

  if (i === 5) {
    const cell = (n: string, pos = "50% 50%") => (
      <div style={{ flex: 1, overflow: "hidden" }}>
        <Img src={img(n)} style={{ ...cover, objectPosition: pos }} />
      </div>
    );
    return (
      <AbsoluteFill style={{ backgroundColor: "black", gap: 6 }}>
        <div style={{ flex: 1, display: "flex", gap: 6 }}>
          {cell("groupe-coucher", "50% 55%")}
          {cell("piste-groupe", "50% 70%")}
        </div>
        <div style={{ flex: 1, display: "flex", gap: 6 }}>
          {cell("foot", "50% 50%")}
          {cell("groupe-mer", "50% 60%")}
        </div>
        <div style={{ flex: 1, display: "flex", gap: 6 }}>{cell("trio", "50% 70%")}</div>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ backgroundColor: "rgba(0,0,0,0.55)", padding: "26px 44px", borderRadius: 28, display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
            <div style={{ ...T, fontWeight: 800, fontSize: 84 }}>Jamais tout seul</div>
            <div style={{ ...T, fontWeight: 600, fontSize: 38 }}>Merci à tous ceux qui ont couru avec moi</div>
          </div>
        </AbsoluteFill>
        <Page n={6} />
      </AbsoluteFill>
    );
  }

  if (i === 6)
    return (
      <AbsoluteFill>
        <Img src={img("epuise")} style={{ ...cover, objectPosition: "50% 30%" }} />
        <Grad top={0} bottom={0.65} />
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: tall ? 300 : 120 }}>
          <div style={{ ...T, fontWeight: 800, fontSize: 84, lineHeight: 1.1, maxWidth: 940 }}>Et des jours où j’en pouvais plus</div>
        </AbsoluteFill>
        <Page n={7} />
      </AbsoluteFill>
    );

  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <Img src={img("affiche")} style={{ ...cover, filter: "blur(20px) brightness(0.5)", transform: "scale(1.15)" }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: tall ? 40 : 26 }}>
        <div style={{ ...T, fontWeight: 800, fontSize: 80 }}>Rendez-vous le 6 décembre</div>
        <Img src={img("affiche-seule")} style={{ height: tall ? 1150 : 860, borderRadius: 18, boxShadow: "0 12px 40px rgba(0,0,0,0.5)" }} />
        <div style={{ ...T, fontWeight: 600, fontSize: 44 }}>26 km · 560 m D+ · Saint-Leu</div>
      </AbsoluteFill>
      <Page n={8} />
    </AbsoluteFill>
  );
};
