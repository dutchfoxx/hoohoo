export function FunFact({ text }: { text?: string }) {
  const note = text?.trim();
  if (!note) return null;

  return (
    <aside className="mt-3 flex gap-3 rounded-xl border border-paper-edge bg-white/45 p-3 sm:p-3.5">
      <span
        className="mt-0.5 flex size-7 shrink-0 items-center justify-center rounded-full border border-brass-deep/50 font-display text-sm leading-none text-brass-deep"
        aria-hidden
      >
        i
      </span>
      <div>
        <p className="text-xs tracking-[0.16em] text-brass-deep uppercase">Fun fact</p>
        <p className="mt-1 text-sm leading-relaxed text-ink">{note}</p>
      </div>
    </aside>
  );
}
