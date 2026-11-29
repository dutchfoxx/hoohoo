import bank from "@/data/questions.json";
import { dealRound, type RoundSettings } from "@/lib/quiz";
import type { Question } from "@/lib/types";

const QUESTIONS = bank as Question[];

/** Deal on the client so start does not depend on a server action on publish. */
export function dealQuestions(settings: RoundSettings): Question[] {
  return dealRound(QUESTIONS, settings);
}