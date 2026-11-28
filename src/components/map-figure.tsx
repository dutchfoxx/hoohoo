"use client";

import { useEffect, useState } from "react";

export function MapFigure({
  src,
  compact = false,
}: {
  src: string;
  compact?: boolean;
}) {
  const [loaded, setLoaded] = useState(false);
  const [failed, setFailed] = useState(false);
  const frameClass = `relative overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
    compact ? "mt-3" : "mt-5"
  }`;
  const mediaClass = compact ? "max-h-40" : "max-h-80";

  useEffect(() => {
    setLoaded(false);
    setFailed(false);
  }, [src]);

  return (
    <figure className={frameClass}>
      <div
        className={`flex items-center justify-center bg-paper-edge/30 ${mediaClass} min-h-[8rem] w-full`}
        aria-hidden={loaded || failed}
      >
        {!loaded && !failed ? (
          <span className="text-xs text-ink-soft">Loading picture…</span>
        ) : null}
        {failed ? (
          <span className="px-4 py-6 text-sm text-ink-soft">Picture didn&apos;t load.</span>
        ) : null}
      </div>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src={src}
        alt=""
        aria-hidden
        decoding="async"
        onLoad={() => setLoaded(true)}
        onError={() => setFailed(true)}
        className={`mx-auto h-auto w-full ${mediaClass} object-contain transition-opacity duration-200 ${
          loaded ? "opacity-100" : "pointer-events-none absolute inset-0 opacity-0"
        }`}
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

export function preloadPicture(src: string): void {
  const img = new Image();
  img.decoding = "async";
  img.src = src;
}