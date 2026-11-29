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

export function CategoryPill({
  icon: Icon,
  label,
}: {
  icon?: LucideIcon;
  label: string;
}) {
  return (
    <span className="category-pill inline-flex h-7 max-w-full items-center gap-1 rounded-full bg-walnut px-2.5 text-xs font-medium leading-none text-chalk shadow-[inset_0_1px_0_rgba(255,255,255,0.12),0_4px_10px_rgba(74,64,52,0.22)]">
      {Icon ? <Icon aria-hidden className="size-3.5 shrink-0" strokeWidth={1.75} /> : null}
      {label}
    </span>
  );
}
