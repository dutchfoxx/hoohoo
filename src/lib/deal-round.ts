"use server";

import bank from "@/data/questions.json";
import { dealRound, type RoundSettings } from "@/lib/quiz";
import type { Question } from "@/lib/types";

const QUESTIONS = bank as Question[];

export async function dealQuestions(settings: RoundSettings): Promise<Question[]> {
  return dealRound(QUESTIONS, settings);
}
