export function MapFigure({
  src,
  alt,
  credit,
  compact = false,
}: {
  src: string;
  alt?: string;
  credit?: string;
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
      {credit ? (
        <figcaption className="px-3 py-2 text-center text-xs text-ink-soft">{credit}</figcaption>
      ) : null}
    </figure>
  );
}
