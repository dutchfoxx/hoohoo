export function MapFigure({
  src,
  alt,
  compact = false,
}: {
  src: string;
  alt?: string;
  compact?: boolean;
}) {
  return (
    <figure
      className={`overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
        compact ? "mt-3" : "mt-5"
      }`}
    >
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src={src}
        alt={alt || "Picture for this question"}
        className={`mx-auto h-auto w-full ${compact ? "max-h-40" : "max-h-80"} object-contain`}
      />
    </figure>
  );
}

export function MediaCredit({ text }: { text?: string }) {
  if (!text) return null;
  return (
    <p className="mt-2 text-right text-[0.6875rem] leading-snug tracking-wide text-ink-soft">
      {text}
    </p>
  );
}