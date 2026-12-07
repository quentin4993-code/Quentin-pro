import { Composition, Still } from "remotion";
import { HelloWorld } from "./HelloWorld";
import { TikTokEdit } from "./tiktok/TikTokEdit";
import { rush1 } from "./tiktok/rush1";
import { jour4, jour4Neutre } from "./tiktok/jour4";
import { Jour5, J5_FRAMES } from "./tiktok/Jour5";
import { CoverJ5 } from "./tiktok/CoverJ5";
import { Jour5Court, J5C_FRAMES } from "./tiktok/Jour5Court";
import { Jour6, J6_FRAMES } from "./tiktok/Jour6";
import { CoverJ6 } from "./tiktok/CoverJ6";
import { CoverJ6Pro, CoverPro } from "./tiktok/CoverJ6Pro";
import { Lent, LT_FRAMES } from "./tiktok/Lent";
import { Semaine, SM_FRAMES } from "./tiktok/Semaine";
import { Genoux, GN_FRAMES } from "./tiktok/Genoux";
import { Run6, R6_FRAMES } from "./tiktok/Run6";
import { J17, J17_FRAMES } from "./tiktok/J17";
import { CoverSimple } from "./tiktok/CoverSimple";
import { Doc, DOC_FRAMES } from "./tiktok/Doc";
import { CarouselJ6 } from "./tiktok/CarouselJ6";
import { CarouselJ6B } from "./tiktok/CarouselJ6B";
import { CarouselJ1 } from "./tiktok/CarouselJ1";
import { Episode, episodeFrames } from "./tiktok/Episode";
import { EP as EP_J16 } from "./tiktok/j16.data";
import { EP as EP_J14 } from "./tiktok/j14.data";
import { EP as EP_J13 } from "./tiktok/j13.data";
import { EP as EP_J12 } from "./tiktok/j12.data";
import { EP as EP_J11 } from "./tiktok/j11.data";
import { EP as EP_J10 } from "./tiktok/j10.data";
import { EP as EP_J9 } from "./tiktok/j9.data";
import { EP as EP_J8 } from "./tiktok/j8.data";
import { EP as EP_J4 } from "./tiktok/j4.data";
import { EP as EP_J2 } from "./tiktok/j2.data";
import { EP as EP_J1 } from "./tiktok/j1.data";
import { J15, J15_FRAMES } from "./tiktok/J15";
import { FPS, totalFrames } from "./tiktok/types";
import { Cover } from "./tiktok/Cover";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Jour3"
        component={TikTokEdit}
        durationInFrames={totalFrames(rush1.clips)}
        fps={FPS}
        width={1080}
        height={1920}
        defaultProps={{ edit: rush1, music: "" }}
      />
      <Composition
        id="Jour4"
        component={TikTokEdit}
        durationInFrames={totalFrames(jour4.clips)}
        fps={FPS}
        width={1080}
        height={1920}
        defaultProps={{ edit: jour4, music: "" }}
      />
      <Composition
        id="Jour4Neutre"
        component={TikTokEdit}
        durationInFrames={totalFrames(jour4Neutre.clips)}
        fps={FPS}
        width={1080}
        height={1920}
        defaultProps={{ edit: jour4Neutre, music: "" }}
      />
      <Composition id="Jour5" component={Jour5} durationInFrames={J5_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      <Composition id="Jour5SansMusique" component={Jour5} durationInFrames={J5_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="Jour5Court" component={Jour5Court} durationInFrames={J5C_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      <Composition id="Jour5CourtSansMusique" component={Jour5Court} durationInFrames={J5C_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="Jour6" component={Jour6} durationInFrames={J6_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="Jour6AvecMusique" component={Jour6} durationInFrames={J6_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      <Composition id="Lent" component={Lent} durationInFrames={LT_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="LentAvecMusique" component={Lent} durationInFrames={LT_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      <Composition id="J15" component={J15} durationInFrames={J15_FRAMES} fps={FPS} width={1080} height={1920} />
      <Composition id="J10" component={Episode} durationInFrames={episodeFrames(EP_J10)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J10 }} />
      <Composition id="J9" component={Episode} durationInFrames={episodeFrames(EP_J9)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J9 }} />
      <Composition id="J8" component={Episode} durationInFrames={episodeFrames(EP_J8)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J8 }} />
      <Composition id="J4" component={Episode} durationInFrames={episodeFrames(EP_J4)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J4 }} />
      <Composition id="J2" component={Episode} durationInFrames={episodeFrames(EP_J2)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J2 }} />
      <Composition id="J1" component={Episode} durationInFrames={episodeFrames(EP_J1)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J1 }} />
      <Composition id="Doc" component={Doc} durationInFrames={DOC_FRAMES} fps={FPS} width={1080} height={1920} />
      <Composition id="DocPaysage" component={Doc} durationInFrames={DOC_FRAMES} fps={FPS} width={1920} height={1080} />
      <Composition id="J11" component={Episode} durationInFrames={episodeFrames(EP_J11)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J11 }} />
      <Composition id="J12" component={Episode} durationInFrames={episodeFrames(EP_J12)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J12 }} />
      <Composition id="J13" component={Episode} durationInFrames={episodeFrames(EP_J13)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J13 }} />
      <Composition id="J14" component={Episode} durationInFrames={episodeFrames(EP_J14)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J14 }} />
      <Composition id="J16" component={Episode} durationInFrames={episodeFrames(EP_J16)} fps={FPS} width={1080} height={1920} defaultProps={{ ep: EP_J16 }} />
      <Still id="CouvJ16Groupe" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j16-groupe.jpg", big: "Renfo en groupe", small: "J-16 · Saint-Paul", top: 420, bigSize: 130 }} />
      <Still id="CouvJ16A" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j16-groupe.jpg", big: "Sport & Co 974", small: "Renfo gratuit · ouvert à tous", top: 420, bigSize: 130 }} />
      <Still id="CouvJ16B" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j16-groupe.jpg", big: "J-16", top: 400, bigSize: 230 }} />
      <Still id="CouvJ16C" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j16-planche.jpg", big: "Viens t’entraîner avec nous", small: "J-16", top: 330, bigSize: 104 }} />
      <Still id="CouvJ15Course" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j15-course.jpg", big: "10 km en 4 blocs", small: "J-15", top: 280, bigSize: 112 }} />
      <Still id="CouvJ15Pique" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j15-pique.jpg", big: "Ça pique !", small: "J-15 · 10 km en 4 blocs", top: 270, bigSize: 140 }} />
      <Still id="CouvJ14Foot" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j14-foot.jpg", big: "Dimanche foot", small: "J-14", top: 300, bigSize: 140 }} />
      <Still id="CouvJ13Tortue" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j13-tortue.jpg", big: "Visite surprise", small: "J-13 · récup à la plage", top: 330, bigSize: 130 }} />
      <Still id="CouvJ12Jungle" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j12-jungle.jpg", big: "Perdu dans la jungle", small: "J-12", top: 270, bigSize: 110 }} />
      <Still id="CouvJ12Sentier" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j12-sentier.jpg", big: "Je me suis perdu", small: "J-12 · rando en forêt", top: 1250, bigSize: 118 }} />
      <Still id="CouvJ11Groupe" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j11-groupe.jpg", big: "Run social #3", small: "J-11 · Cap La Houssaye", top: 300, bigSize: 130 }} />
      <Still id="CouvJ10Cotes" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j10-cotes.jpg", big: "Séance de côtes", small: "J-10 · 11 km", top: 290, bigSize: 124 }} />
      <Still id="CouvJ9Oiseau" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j9-oiseau.jpg", big: "Jour de repos", small: "J-9 · avant la sortie longue", top: 290, bigSize: 124 }} />
      <Still id="CouvJ9Couchant" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j9-couchant.jpg", big: "Jour de repos", small: "J-9 · avant la sortie longue", top: 290, bigSize: 124 }} />
      <Still id="CouvJ8Falaise" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-falaise.jpg", big: "Dernière sortie longue", small: "J-8 · 12 km à 5h30", top: 290, bigSize: 110 }} />
      <Still id="CouvJ8Course" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-course.jpg", big: "Dernière sortie longue", small: "J-8 · 12 km à 5h30", top: 290, bigSize: 110 }} />
      <Still id="CouvJ8Aube" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-aube.jpg", big: "12 km à 5h30", small: "J-8 · dernière sortie longue", top: 250, bigSize: 130 }} />
      <Still id="CouvJ8Portrait" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-portrait.jpg", big: "12 km à 5h30", small: "J-8 · dernière sortie longue", top: 250, bigSize: 130 }} />
      <Still id="CouvJ8Cash" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-cash.jpg", big: "Je l’ai payé cash", small: "J-8 · dernière sortie longue", top: 250, bigSize: 120 }} />
      <Still id="CouvJ8Dur" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-dur.jpg", big: "C’était trop dur", small: "J-8 · 12 km à 5h30", top: 150, bigSize: 120 }} />
      <Still id="CouvJ8Falaise2" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-falaise2.jpg", big: "Plus que 8 jours", small: "dernière sortie longue · 12 km", top: 250, bigSize: 124 }} />
      <Still id="CouvJ8Pont" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j8-pont.jpg", big: "Dernière sortie longue", small: "J-8 avant mon premier trail", top: 250, bigSize: 110 }} />
      <Still id="CouvJ4Piste" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j4-piste.jpg", big: "Reprise après la tempête", small: "J-4 · 5 km sur la piste", top: 230, bigSize: 104 }} />
      <Still id="CouvJ4Ciel" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j4-ciel.jpg", big: "Suis-je prêt ?", small: "J-4 avant mon premier trail", top: 230, bigSize: 124 }} />
      <Still id="CouvJ4PhotoPret" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j4-photo.jpg", big: "Suis-je prêt ?", small: "J-4 avant mon premier trail", top: 260, bigSize: 130 }} />
      <Still id="CouvJ4PhotoTempete" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j4-photo.jpg", big: "Reprise après la tempête", small: "J-4 · 5 km sur la piste", top: 170, bigSize: 104 }} />
      <Still id="CouvJ2Tortue" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j2-tortue.jpg", big: "Une tortue en plein run", small: "J-2 · dernière sortie au Cap", top: 230, bigSize: 104 }} />
      <Still id="CouvJ2Cap" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j2-cap.jpg", big: "Dernière sortie", small: "J-2 avant mon premier trail", top: 230, bigSize: 124 }} />
      <Still id="CouvJ2Tortue2" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j2-tortue2.jpg", big: "Une tortue en plein run", small: "J-2 · Cap La Houssaye", top: 230, bigSize: 104 }} />
      <Still id="CouvJ2Selfie" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j2-selfie.jpg", big: "Dernière sortie", small: "J-2 avant mon premier trail", top: 200, bigSize: 124 }} />
      <Still id="CouvJ2Couchant" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j2-couchant.jpg", big: "Dauphins et tortues", small: "J-2 · ma dernière sortie", top: 200, bigSize: 112 }} />
      <Still id="CouvJ1Dossard" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j1-dossard2.jpg", big: "J’ai mon dossard !", small: "J-1 · demain, 26 km", top: 200, bigSize: 120 }} />
      <Still id="CouvJ1Dossard2" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j1-dossard3.jpg", big: "Demain, c’est le jour J", small: "J-1 · dossard 26184", top: 200, bigSize: 104 }} />
      <Still id="CouvJ0Depart" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j0-depart-v.jpg", big: "Mon premier trail", small: "26 km · le documentaire", top: 230, bigSize: 124 }} />
      <Still id="CouvJ0Arrivee" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j0-arrivee-v.jpg", big: "De 4h30 à l’arrivée", small: "Mon premier trail · 26 km", top: 230, bigSize: 108 }} />
      <Still id="CouvJ0DepartH" component={CoverSimple} width={1920} height={1080} defaultProps={{ img: "covers/j0-depart-h.jpg", big: "Mon premier trail", small: "26 km · le documentaire", top: 90, bigSize: 130 }} />
      <Still id="CouvJ0Medaille" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j0-medaille-v.jpg", big: "Mon premier trail", small: "26 km · le documentaire", top: 200, bigSize: 124 }} />
      <Composition id="CarJ6Insta" component={CarouselJ6} durationInFrames={8} fps={30} width={1080} height={1350} />
      <Composition id="CarJ6TikTok" component={CarouselJ6} durationInFrames={8} fps={30} width={1080} height={1920} />
      <Composition id="CarJ6BInsta" component={CarouselJ6B} durationInFrames={8} fps={30} width={1080} height={1350} />
      <Composition id="CarJ6BTikTok" component={CarouselJ6B} durationInFrames={8} fps={30} width={1080} height={1920} />
      <Composition id="CarJ1Insta" component={CarouselJ1} durationInFrames={5} fps={30} width={1080} height={1350} />
      <Composition id="CarJ1TikTok" component={CarouselJ1} durationInFrames={5} fps={30} width={1080} height={1920} />
      <Still id="CouvJ17Drone" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j17-drone.jpg", big: "Mon premier trail", small: "J-17 · 26 km", top: 330, bigSize: 128 }} />
      <Still id="CouvJ17Chaise" component={CoverSimple} width={1080} height={1920} defaultProps={{ img: "covers/j17-chaise.jpg", big: "De 18 à 26 km", small: "J-17", top: 1300, bigSize: 120 }} />
      <Composition id="J17" component={J17} durationInFrames={J17_FRAMES} fps={FPS} width={1080} height={1920} />
      <Composition id="Run6" component={Run6} durationInFrames={R6_FRAMES} fps={FPS} width={1080} height={1920} />
      <Composition id="Genoux" component={Genoux} durationInFrames={GN_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="GenouxAvecMusique" component={Genoux} durationInFrames={GN_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      <Composition id="GenouxSansTexte" component={Genoux} durationInFrames={GN_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true, texts: false }} />
      <Composition id="GenouxSansTexteMuet" component={Genoux} durationInFrames={GN_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false, texts: false }} />
      <Composition id="Semaine" component={Semaine} durationInFrames={SM_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: false }} />
      <Composition id="SemaineAvecMusique" component={Semaine} durationInFrames={SM_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ music: true }} />
      {/* Couvertures TikTok (images fixes) */}
      <Still id="MiniatureGenouxX" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/genoux-cut-x.png", keyword: "GENOUX", kwSize: 250, kwTop: 170, title: "Mal aux genoux ?", titleSize: 104, sub: "3 exercices sans matériel", imgTop: 180 }} />
      <Still id="MiniatureGenouxFente" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/genoux-cut-fente.png", keyword: "3", kwSize: 700, kwTop: 20, title: "3 exercices genoux", titleSize: 96, sub: "pour courir avec des genoux solides", imgTop: 0 }} />
      <Still id="MiniatureSemaineA" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/sem-cut-a.png", keyword: "2-3×", kwSize: 330, kwTop: 110, title: "Pas tous les jours !", titleSize: 92, sub: "Le conseil pour bien débuter", imgTop: -170 }} />
      <Still id="MiniatureSemaineC" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/sem-cut-c.png", keyword: "2-3×", kwSize: 330, kwTop: 110, title: "Pas tous les jours !", titleSize: 92, sub: "Le conseil pour bien débuter", imgTop: -80 }} />
      <Still id="MiniatureSemaineD" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/sem-cut-d.png", keyword: "REPOS", kwSize: 300, kwTop: 125, title: "Combien par semaine ?", titleSize: 84, sub: "Quand tu débutes la course", imgTop: -80 }} />
      <Still id="MiniatureSemaineB" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/sem-cut-b.png", keyword: "REPOS", kwSize: 300, kwTop: 125, title: "Combien par semaine ?", titleSize: 84, sub: "Quand tu débutes la course", imgTop: -170 }} />
      <Still id="MiniatureLentSurpris" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/lent-cut-surpris.png", keyword: "80/20", kwSize: 380, kwTop: 260, title: "Cours plus lentement", titleSize: 90, sub: "pour progresser plus vite en trail", imgTop: -330 }} />
      <Still id="MiniatureLentExplique" component={CoverPro} width={1080} height={1920} defaultProps={{ cut: "covers/lent-cut-explique.png", keyword: "LENT", kwSize: 420, kwTop: 250, title: "Tu cours trop vite", titleSize: 116, sub: "Le secret des coureurs qui progressent", imgTop: -330 }} />
      <Still id="CoverDeniveleProDoigts" component={CoverJ6Pro} width={1080} height={1920} defaultProps={{ variant: "doigts" as const }} />
      <Still id="CoverDeniveleProQuestion" component={CoverJ6Pro} width={1080} height={1920} defaultProps={{ variant: "question" as const }} />
      <Still id="CoverDeniveleHook" component={CoverJ6} width={1080} height={1920} defaultProps={{ variant: "hook" as const }} />
      <Still id="CoverDeniveleQuestion" component={CoverJ6} width={1080} height={1920} defaultProps={{ variant: "question" as const }} />
      <Still id="CoverJour5Renfo" component={CoverJ5} width={1080} height={1920} defaultProps={{ variant: "renfo" as const }} />
      <Still id="CoverJour5Saut" component={CoverJ5} width={1080} height={1920} defaultProps={{ variant: "saut" as const }} />
      <Still
        id="CoverJour3Course"
        component={Cover}
        width={1080}
        height={1920}
        defaultProps={{ bg: "covers/jour3-41.3.jpg", day: "JOUR 3 / 22", highlight: "PRÉPA 1ER TRAIL", sub: "10 km · déjà mal aux jambes…", position: "bottom" as const }}
      />
      <Still
        id="CoverJour3Visage"
        component={Cover}
        width={1080}
        height={1920}
        defaultProps={{ bg: "covers/jour3-24.5.jpg", day: "JOUR 3 / 22", highlight: "PRÉPA 1ER TRAIL", sub: "10 km · déjà mal aux jambes…", position: "top" as const }}
      />
      <Still
        id="CoverJour4Visage"
        component={Cover}
        width={1080}
        height={1920}
        defaultProps={{ bg: "covers/jour4-visage.jpg", day: "MATOS DE TRAIL", highlight: "INDISPENSABLE ?", sub: "Mon classement honnête", position: "bottom" as const }}
      />
      <Still
        id="CoverJour4Large"
        component={Cover}
        width={1080}
        height={1920}
        defaultProps={{ bg: "covers/jour4-large.jpg", day: "MATOS DE TRAIL", highlight: "INDISPENSABLE ?", sub: "Mon classement honnête", position: "bottom" as const }}
      />
      <Composition
        id="HelloWorld"
        component={HelloWorld}
        durationInFrames={150}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
