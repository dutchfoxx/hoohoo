import { Quiz } from "@/components/quiz";
import type { PoolCard } from "@/lib/quiz";
import type { Question } from "@/lib/types";
import bank from "@/data/questions.json";

const catalog: PoolCard[] = (bank as Question[]).map((question) => ({
  category: question.category,
  difficulty: question.difficulty,
  topic: question.topic,
}));

export default function Home() {
  return <Quiz catalog={catalog} />;
}
