import {
  Atom,
  AudioLines,
  BookOpen,
  Calculator,
  Clapperboard,
  Cpu,
  createLucideIcon,
  Earth,
  Flag,
  Gamepad2,
  Globe,
  Headphones,
  HeartPulse,
  Landmark,
  Languages,
  MessageCircle,
  Mountain,
  MapPinned,
  Leaf,
  Lightbulb,
  Palette,
  PawPrint,
  SquareDashed,
  Tag,
  ScrollText,
  Sparkles,
  Trophy,
  UserRound,
  UtensilsCrossed,
  WavesHorizontal,
  type LucideIcon,
} from "lucide-react";
import type { AudioTopic, GeneralCategory, ImageTopic, MapTopic } from "./types.ts";

/** Bust with a necktie — Politics. Lucide has no stock user-tie. */
const UserTie = createLucideIcon("user-tie", [
  ["circle", { cx: "12", cy: "7", r: "4", key: "head" }],
  ["path", { d: "M4 21v-1a6 6 0 0 1 5.2-5.96", key: "lshoulder" }],
  ["path", { d: "M20 21v-1a6 6 0 0 0-5.2-5.96", key: "rshoulder" }],
  ["path", { d: "M10.4 13.4 12 12.2 13.6 13.4 12 15Z", key: "knot" }],
  ["path", { d: "m12 15 2.4 6.4-2.4-1.5-2.4 1.5Z", key: "blade" }],
]);

/** Map pin with a capital star — Pin the capital. */
const CapitalPin = createLucideIcon("capital-pin", [
  ["path", { d: "M12 22s7-6.8 7-12a7 7 0 1 0-14 0c0 5.2 7 12 7 12z", key: "drop" }],
  [
    "path",
    {
      d: "m12 6.15 1.02 2.08 2.3.33-1.66 1.62.39 2.28L12 11.4l-2.05 1.06.39-2.28-1.66-1.62 2.3-.33z",
      key: "star",
    },
  ],
]);

export const IMAGE_TOPIC_ICONS: Record<ImageTopic, LucideIcon> = {
  People: UserRound,
  Landmarks: Landmark,
  Animals: PawPrint,
  Flags: Flag,
  "Art pieces": Palette,
  Brands: Tag,
  Languages: Languages,
};

export const AUDIO_TOPIC_ICONS: Record<AudioTopic, LucideIcon> = {
  Languages: MessageCircle,
};

export const MAP_TOPIC_ICONS: Record<MapTopic, LucideIcon> = {
  Countries: Globe,
  Outlines: SquareDashed,
  Capitals: Landmark,
  "Rivers & Lakes": WavesHorizontal,
  "Geographic features": Mountain,
  "Pin the country": MapPinned,
  "Pin the capital": CapitalPin,
};

export const CATEGORY_ICONS: Record<GeneralCategory, LucideIcon> = {
  Geography: Earth,
  "History & Treaties": ScrollText,
  Politics: UserTie,
  "Science & Astronomy": Atom,
  "Medicine & Human body": HeartPulse,
  Nature: Leaf,
  Literature: BookOpen,
  "Film & Television": Clapperboard,
  Music: AudioLines,
  Art: Palette,
  Sports: Trophy,
  Gaming: Gamepad2,
  "Food & Drink": UtensilsCrossed,
  Linguistics: Languages,
  Mythology: Sparkles,
  Technology: Cpu,
  Mathematics: Calculator,
  Miscellaneous: Lightbulb,
};

export function subjectIcon(question: { category: string; topic?: string }): LucideIcon {
  if (question.category === "Maps") {
    return question.topic && question.topic in MAP_TOPIC_ICONS
      ? MAP_TOPIC_ICONS[question.topic as MapTopic]
      : Globe;
  }
  if (question.category === "Images") {
    return question.topic && question.topic in IMAGE_TOPIC_ICONS
      ? IMAGE_TOPIC_ICONS[question.topic as ImageTopic]
      : Palette;
  }
  if (question.category === "Audio") {
    return question.topic && question.topic in AUDIO_TOPIC_ICONS
      ? AUDIO_TOPIC_ICONS[question.topic as AudioTopic]
      : Headphones;
  }
  return CATEGORY_ICONS[question.category as GeneralCategory] ?? Lightbulb;
}
