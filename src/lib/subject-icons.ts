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
  Landmark,
  Languages,
  MapPin,
  MapPinned,
  Leaf,
  Lightbulb,
  Palette,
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
import type { GeneralCategory, ImageTopic, MapTopic } from "./types.ts";

/** Bust with a necktie — Politics. Lucide has no stock user-tie. */
const UserTie = createLucideIcon("user-tie", [
  ["circle", { cx: "12", cy: "7", r: "4", key: "head" }],
  ["path", { d: "M4 21v-1a6 6 0 0 1 5.2-5.96", key: "lshoulder" }],
  ["path", { d: "M20 21v-1a6 6 0 0 0-5.2-5.96", key: "rshoulder" }],
  ["path", { d: "M10.4 13.4 12 12.2 13.6 13.4 12 15Z", key: "knot" }],
  ["path", { d: "m12 15 2.4 6.4-2.4-1.5-2.4 1.5Z", key: "blade" }],
]);

export const IMAGE_TOPIC_ICONS: Record<ImageTopic, LucideIcon> = {
  People: UserRound,
  Landmarks: Landmark,
  Flags: Flag,
  "Art pieces": Palette,
  Brands: Tag,
  Languages: Languages,
};

export const MAP_TOPIC_ICONS: Record<MapTopic, LucideIcon> = {
  Countries: Globe,
  Outlines: SquareDashed,
  Capitals: Landmark,
  "Rivers & Lakes": WavesHorizontal,
  "Pin the country": MapPinned,
  "Pin the capital": MapPin,
};

export const CATEGORY_ICONS: Record<GeneralCategory, LucideIcon> = {
  Geography: Earth,
  "History & Treaties": ScrollText,
  Politics: UserTie,
  "Science & Astronomy": Atom,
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
