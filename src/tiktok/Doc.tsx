// Documentaire « Jour J » : le Leu Trail des Musées de Quentin (6 déc. 2026), de 4h30 au frigo jusqu'à l'arrivée.
// Plans verticaux découpés dans la 4K (pas de zoom), son coupé sauf paroles et moments forts (compte à rebours,
// encouragements). En haut à gauche : la date, et l'heure qui apparaît quand le frigo s'ouvre ; puis des repères
// sobres (heure / kilomètre) au fil de la journée. Sous-titres simples quand on parle.
import { AbsoluteFill, Audio, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { NEUTRE } from "./neutre";
import { DOC } from "./j0.data";

const FPS = 30;
const f = (s: number) => Math.round(s * FPS);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const DOC_FRAMES = f(DOC.total);
const shadow = "0 0 4px rgba(0,0,0,0.75), 0 2px 14px rgba(0,0,0,0.55)";
const T = { fontFamily: NEUTRE.font, color: "white", textShadow: shadow };
const ORANGE = "#FC5200";

const useLand = () => { const { width, height } = useVideoConfig(); return width > height; };

const Appear: React.FC<{ children: React.ReactNode; dur?: number }> = ({ children, dur = 12 }) => {
  const fr = useCurrentFrame();
  const o = interpolate(fr, [0, dur], [0, 1], clamp);
  return <div style={{ opacity: o, transform: `translateY(${(1 - o) * 10}px)` }}>{children}</div>;
};

// date + heure du frigo (plan 1)
const Fridge: React.FC = () => {
  const len = f(DOC.segs[1].start);
  const fr = useCurrentFrame();
  const out = interpolate(fr, [len - 8, len], [1, 0], clamp);
  const land = useLand();
  return (
    <AbsoluteFill style={{ padding: land ? "56px 72px" : "230px 64px", opacity: out }}>
      <Appear dur={15}>
        <div style={{ ...T, fontWeight: 600, fontSize: 38, letterSpacing: 0.5 }}>{DOC.date}</div>
      </Appear>
      <Sequence from={f(DOC.fridgeOpen)} layout="none">
        <Appear dur={10}>
          <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 6 }}>
            <div style={{ ...T, fontWeight: 800, fontSize: land ? 96 : 118, lineHeight: 1 }}>{DOC.fridgeTime}</div>
            <div style={{ ...T, fontWeight: 600, fontSize: 40 }}>{DOC.fridgePlace}</div>
          </div>
        </Appear>
      </Sequence>
    </AbsoluteFill>
  );
};

// repère sobre en haut à gauche (heure ou kilomètre), visible ~3 s
const Stamp: React.FC<{ big: string; small: string | null; len: number }> = ({ big, small, len }) => {
  const fr = useCurrentFrame();
  const out = interpolate(fr, [len - 10, len], [1, 0], clamp);
  const land = useLand();
  return (
    <AbsoluteFill style={{ padding: land ? "56px 72px" : "230px 64px", opacity: out }}>
      <Appear>
        <div style={{ width: 64, height: 8, borderRadius: 4, backgroundColor: ORANGE, marginBottom: 14 }} />
        <div style={{ ...T, fontWeight: 800, fontSize: land ? 76 : 92, lineHeight: 1 }}>{big}</div>
        {small ? <div style={{ ...T, fontWeight: 600, fontSize: 40, marginTop: 8 }}>{small}</div> : null}
      </Appear>
    </AbsoluteFill>
  );
};

const FollowBadge: React.FC = () => {
  const fr = useCurrentFrame();
  const p = interpolate(fr, [0, 8], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const land = useLand();
  return (
    <AbsoluteFill style={{ alignItems: land ? "flex-end" : "center", paddingTop: land ? 56 : 330, paddingRight: land ? 72 : 0 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 18, backgroundColor: "rgba(255,255,255,0.95)", borderRadius: 999, padding: "14px 34px 14px 16px", boxShadow: "0 8px 26px rgba(0,0,0,0.3)", opacity: p, transform: `scale(${0.85 + 0.15 * p})` }}>
        <div style={{ width: 64, height: 64, borderRadius: 32, backgroundColor: "#FE2C55", color: "white", fontFamily: NEUTRE.font, fontWeight: 800, fontSize: 52, lineHeight: "64px", textAlign: "center" }}>+</div>
        <div style={{ fontFamily: NEUTRE.font, fontWeight: 700, fontSize: 44, color: "#161823" }}>S’abonner</div>
      </div>
    </AbsoluteFill>
  );
};

export const Doc: React.FC = () => {
  const fr = useCurrentFrame();
  const fadeOut = interpolate(fr, [DOC_FRAMES - 15, DOC_FRAMES], [0, 1], clamp);
  const land = useLand();
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      {DOC.segs.map((s, i) => {
        const from = f(s.start);
        const to = i + 1 < DOC.segs.length ? f(DOC.segs[i + 1].start) : DOC_FRAMES;
        return (
          <Sequence key={i} from={from} durationInFrames={Math.max(1, to - from)} premountFor={30}>
            <OffthreadVideo src={staticFile(land ? s.src.replace(".mp4", "_h.mp4") : s.src)} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          </Sequence>
        );
      })}
      <Audio src={staticFile(DOC.voice)} />

      <Sequence from={0} durationInFrames={f(DOC.segs[1].start)}>
        <Fridge />
      </Sequence>
      {DOC.stamps.map(([at, big, small], i) => (
        <Sequence key={`st${i}`} from={f(at)} durationInFrames={f(3.2)}>
          <Stamp big={big} small={small} len={f(3.2)} />
        </Sequence>
      ))}

      {DOC.subs.map(([a, b, t], i) => {
        const isNumber = /^\d+$/.test(t);
        return (
          <Sequence key={`t${i}`} from={f(a)} durationInFrames={Math.max(1, f(b) - f(a))}>
            <AbsoluteFill style={{ justifyContent: isNumber ? "center" : "flex-end", alignItems: "center", paddingBottom: isNumber ? 0 : land ? 70 : 380 }}>
              <div style={{ ...T, textAlign: "center", maxWidth: land ? 1500 : 920, fontWeight: isNumber ? 800 : 700, fontSize: isNumber ? (land ? 180 : 220) : land ? 50 : 54, lineHeight: 1.2 }}>{t}</div>
            </AbsoluteFill>
          </Sequence>
        );
      })}

      <Sequence from={f(DOC.badgeAt)} durationInFrames={DOC_FRAMES - f(DOC.badgeAt)}>
        <FollowBadge />
      </Sequence>
      <AbsoluteFill style={{ backgroundColor: "black", opacity: fadeOut }} />
    </AbsoluteFill>
  );
};
