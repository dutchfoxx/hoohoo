"use client";

import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Brain } from "lucide-react";
import { normalizeRoomCode } from "@/lib/multiplayer/protocol";

export default function JoinIndexPage() {
  const router = useRouter();
  const [code, setCode] = useState("");

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    const next = normalizeRoomCode(code);
    if (next) router.push(`/join/${next}`);
  }

  return (
    <main className="mx-auto flex min-h-full w-full max-w-md flex-1 flex-col px-4 py-8">
      <Link href="/" className="brand-mark self-start" aria-label="Home">
        <span className="brand-icon">
          <Brain className="size-5" strokeWidth={1.9} />
        </span>
      </Link>
      <p className="mt-6 text-[0.65rem] font-semibold tracking-[0.28em] text-brass uppercase">Who’s the hoohoo?</p>
      <h1 className="font-display mt-2 text-4xl text-chalk">Pull up a stool</h1>
      <form onSubmit={onSubmit} className="paper mt-6 rounded-2xl p-5">
        <label htmlFor="code" className="text-xs font-semibold tracking-[0.12em] text-ink-soft uppercase">
          Table code
        </label>
        <input
          id="code"
          value={code}
          maxLength={4}
          autoCapitalize="characters"
          autoCorrect="off"
          spellCheck={false}
          autoComplete="off"
          onChange={(event) => setCode(event.target.value.toUpperCase())}
          className="mt-2 h-12 w-full rounded-lg border border-paper-edge bg-white/60 px-3 font-display text-2xl tracking-[0.3em] text-ink"
        />
        <button type="submit" className="mt-4 h-11 w-full rounded-lg bg-ink text-paper">
          Find the table
        </button>
      </form>
    </main>
  );
}
