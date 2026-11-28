import {
  AudioLines,
  BookOpen,
  Calculator,
  Clapperboard,
  Cpu,
  Droplets,
  Earth,
  Flag,
  FlaskConical,
  Globe,
  Handshake,
  Landmark,
  Languages,
  Leaf,
  Lightbulb,
  Palette,
  SquareDashed,
  ScrollText,
  Sparkles,
  Trophy,
  UserRound,
  UtensilsCrossed,
  WavesHorizontal,
  type LucideIcon,
} from "lucide-react";
import type { GeneralCategory, ImageTopic, MapTopic } from "./types.ts";

export const IMAGE_TOPIC_ICONS: Record<ImageTopic, LucideIcon> = {
  People: UserRound,
  Landmarks: Landmark,
  Flags: Flag,
  "Art pieces": Palette,
  Languages: Languages,
};

export const MAP_TOPIC_ICONS: Record<MapTopic, LucideIcon> = {
  Countries: Globe,
  Outlines: SquareDashed,
  Capitals: Landmark,
  Rivers: WavesHorizontal,
  Lakes: Droplets,
};

export const CATEGORY_ICONS: Record<GeneralCategory, LucideIcon> = {
  Geography: Earth,
  History: ScrollText,
  Treaties: Handshake,
  Science: FlaskConical,
  Nature: Leaf,
  Literature: BookOpen,
  "Film & Television": Clapperboard,
  Music: AudioLines,
  Art: Palette,
  Sports: Trophy,
  "Food & Drink": UtensilsCrossed,
  Linguistics: Languages,
  Mythology: Sparkles,
  Technology: Cpu,
  Mathematics: Calculator,
  Miscellaneous: Lightbulb,
};
