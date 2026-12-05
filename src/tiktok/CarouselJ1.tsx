// Carrousel J-1 « Mon sac pour demain » : les 3 photos de matériel de Quentin (tenue, eau/énergie, accessoires).
// Même style que le carrousel J-6 B (Inter, petit trait orange) : photo entière en haut, liste simple en bas.
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { NEUTRE } from "./neutre";

const ORANGE = "#FC5200";
const BG = "#14110F";
const T = { fontFamily: NEUTRE.font, color: "white" };
const img = (n: string) => staticFile(`car-j1/${n}.jpg`);
const N = 5;

const Page: React.FC<{ i: number; tall: boolean }> = ({ i, tall }) => (
  <AbsoluteFill style={{ alignItems: "flex-end", padding: tall ? "250px 50px" : "36px 44px" }}>
    <div style={{ ...T, fontWeight: 700, fontSize: 28, opacity: 0.85, textShadow: "0 1px 6px rgba(0,0,0,0.6)" }}>{i + 1}/{N}</div>
  </AbsoluteFill>
);

// photo entière (sans recadrage) sur fond flouté de la même photo
const Photo: React.FC<{ src: string; h: number }> = ({ src, h }) => (
  <div style={{ position: "relative", height: h, width: "100%", overflow: "hidden" }}>
    <Img src={img(src)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "blur(24px) brightness(0.6)", transform: "scale(1.15)" }} />
    <Img src={img(src)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "contain" }} />
  </div>
);

const Detail: React.FC<{ photo: string; kicker: string; title: string; items: string[]; tall: boolean; i: number }> = ({ photo, kicker, title, items, tall, i }) => {
  const { height } = useVideoConfig();
  const ph = tall ? 1240 : 860;
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Photo src={photo} h={ph} />
      <div style={{ height: height - ph, padding: tall ? "44px 64px 0" : "30px 56px 0", display: "flex", flexDirection: "column" }}>
        <div style={{ width: 80, height: 9, borderRadius: 5, backgroundColor: ORANGE, marginBottom: 16 }} />
        <div style={{ ...T, fontWeight: 600, fontSize: 34, opacity: 0.85 }}>{kicker}</div>
        <div style={{ ...T, fontWeight: 800, fontSize: tall ? 84 : 70, lineHeight: 1.05, margin: "4px 0 18px" }}>{title}</div>
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", columnGap: 30, rowGap: tall ? 14 : 8 }}>
          {items.map((t, k) => (
            <div key={k} style={{ ...T, fontWeight: 500, fontSize: tall ? 36 : 31, lineHeight: 1.2, display: "flex", gap: 12 }}>
              <span style={{ color: ORANGE, fontWeight: 800 }}>•</span>
              <span>{t}</span>
            </div>
          ))}
        </div>
      </div>
      <Page i={i} tall={tall} />
    </AbsoluteFill>
  );
};

export const CarouselJ1: React.FC = () => {
  const i = useCurrentFrame();
  const { height } = useVideoConfig();
  const tall = height > 1500;

  if (i === 0) {
    // couverture : les 3 photos côte à côte + titre
    return (
      <AbsoluteFill style={{ backgroundColor: BG }}>
        <div style={{ display: "flex", height: "100%", gap: 6 }}>
          {["tenue", "nutrition", "accessoires"].map((p) => (
            <div key={p} style={{ flex: 1, overflow: "hidden" }}>
              <Img src={img(p)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
            </div>
          ))}
        </div>
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0.55) 30%, rgba(0,0,0,0.05) 55%, rgba(0,0,0,0.1) 80%, rgba(0,0,0,0.5) 100%)" }} />
        <AbsoluteFill style={{ padding: tall ? "250px 70px" : "90px 70px" }}>
          <div style={{ width: 90, height: 10, borderRadius: 5, backgroundColor: ORANGE, marginBottom: 24 }} />
          <div style={{ ...T, fontWeight: 600, fontSize: 46, textShadow: "0 2px 12px rgba(0,0,0,0.6)" }}>J-1 · 26 km · 560 m D+</div>
          <div style={{ ...T, fontWeight: 800, fontSize: 128, lineHeight: 1, letterSpacing: -2, marginTop: 10, textShadow: "0 3px 20px rgba(0,0,0,0.6)" }}>Mon sac pour demain</div>
        </AbsoluteFill>
        <Page i={i} tall={tall} />
      </AbsoluteFill>
    );
  }
  if (i === 1)
    return <Detail i={i} tall={tall} photo="tenue" kicker="1 · La tenue" title="Prêt à porter le 26184" items={["T-shirt officiel du trail", "Casquette CTO", "Short Kiprun", "Dossard 26184"]} />;
  if (i === 2)
    return <Detail i={i} tall={tall} photo="nutrition" kicker="2 · L’eau et l’énergie" title="De quoi tenir 26 km" items={["Gilet de trail", "3 flasques de 500 ml", "Électrolytes", "Gels énergétiques", "2 compotes", "Créatine"]} />;
  if (i === 3)
    return <Detail i={i} tall={tall} photo="accessoires" kicker="3 · Les accessoires" title="Rien laissé au hasard" items={["Crème anti-frottement", "Montre GPS", "Caméra pour filmer la course", "Écouteurs", "Gobelet", "Couverture de survie", "Tour de cou"]} />;

  // fin : le dossard
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Img src={img("tenue")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "blur(26px) brightness(0.45)", transform: "scale(1.15)" }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: tall ? 60 : 40 }}>
        <Img src={img("dossard")} style={{ width: 900, borderRadius: 16, boxShadow: "0 16px 50px rgba(0,0,0,0.6)" }} />
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
          <div style={{ width: 90, height: 10, borderRadius: 5, backgroundColor: ORANGE, marginBottom: 22 }} />
          <div style={{ ...T, fontWeight: 800, fontSize: 92, textAlign: "center", lineHeight: 1.05 }}>Rendez-vous demain</div>
          <div style={{ ...T, fontWeight: 600, fontSize: 42, marginTop: 14, opacity: 0.9 }}>Leu Trail des Musées · Saint-Leu</div>
        </div>
      </AbsoluteFill>
      <Page i={i} tall={tall} />
    </AbsoluteFill>
  );
};
