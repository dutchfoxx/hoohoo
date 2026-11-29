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
      className={`inline-flex min-h-9 items-center gap-1.5 rounded-full border px-2.5 text-xs transition-colors sm:gap-2 sm:px-3 sm:text-sm ${
        pressed
          ? "border-walnut bg-walnut text-chalk"
          : "border-paper-edge bg-white/40 text-ink-soft hover:border-brass-deep"
      }`}
    >
      {Icon ? <Icon aria-hidden className="size-4 shrink-0" strokeWidth={1.75} /> : null}
      {label}
    </button>
  );
}
