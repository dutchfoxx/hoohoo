import {
  AudioLines,
  BookOpen,
  Calculator,
  Clapperboard,
  Cpu,
  Droplets,
  Earth,
  FlaskConical,
  Globe,
  Handshake,
  Landmark,
  Languages,
  LayoutGrid,
  Leaf,
  Lightbulb,
  Map,
  Palette,
  SquareDashed,
  ScrollText,
  Sparkles,
  Trophy,
  UtensilsCrossed,
  WavesHorizontal,
  type LucideIcon,
} from "lucide-react";
import type { GeneralCategory, MapTopic } from "./types.ts";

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
  Language: Languages,
  Mythology: Sparkles,
  Technology: Cpu,
  Mathematics: Calculator,
  Miscellaneous: Lightbulb,
};

export const ALL_MAPS_ICON = Map;
export const ALL_SUBJECTS_ICON = LayoutGrid;
