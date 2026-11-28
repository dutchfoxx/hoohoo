import type { LucideIcon } from "lucide-react";

export function SubjectChip({
  icon: Icon,
  label,
  pressed,
  onClick,
}: {
  icon?: LucideIcon;
  label: string;
  pressed: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      aria-pressed={pressed}
      onClick={onClick}
      className={`inline-flex min-h-11 items-center gap-2 rounded-full border px-3.5 text-sm transition-colors ${
        pressed
          ? "border-ink bg-ink text-paper"
          : "border-paper-edge bg-white/40 text-ink-soft hover:border-brass-deep"
      }`}
    >
      {Icon ? <Icon aria-hidden className="size-4 shrink-0" strokeWidth={1.75} /> : null}
      {label}
    </button>
  );
}
