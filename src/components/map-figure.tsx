"use client";

import { useEffect, useState } from "react";

const MAX_LOAD_ATTEMPTS = 3;

export function MapFigure({
  src,
  compact = false,
}: {
  src: string;
  compact?: boolean;
}) {
  const [loaded, setLoaded] = useState(false);
  const [failed, setFailed] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const frameClass = `overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
    compact ? "mt-3" : "mt-5"
  }`;
  const maxHeightClass = compact ? "max-h-36" : "max-h-52 sm:max-h-60";
  const maxWidthClass = compact ? "max-w-full" : "max-w-lg";
  const cacheBust =
    attempt > 0 ? `${src}${src.includes("?") ? "&" : "?"}retry=${attempt}` : src;

  useEffect(() => {
    setLoaded(false);
    setFailed(false);
    setAttempt(0);
  }, [src]);

  const handleError = () => {
    if (attempt + 1 < MAX_LOAD_ATTEMPTS) {
      setLoaded(false);
      setAttempt((value) => value + 1);
      return;
    }
    setFailed(true);
  };

  return (
    <figure className={frameClass}>
      <div
        className={`relative mx-auto flex w-full justify-center bg-paper-edge/25 px-3 py-2.5 sm:px-4 sm:py-3 ${maxWidthClass} ${
          !loaded && !failed ? "min-h-[6.5rem]" : ""
        }`}
      >
        {!loaded && !failed ? (
          <span className="absolute inset-0 flex items-center justify-center text-xs text-ink-soft">
            Loading picture…
          </span>
        ) : null}
        {failed ? (
          <span className="flex min-h-[8rem] w-full items-center justify-center text-sm text-ink-soft">
            Picture didn&apos;t load.
          </span>
        ) : null}
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          key={`${src}-${attempt}`}
          src={cacheBust}
          alt=""
          aria-hidden
          decoding="async"
          referrerPolicy="no-referrer"
          onLoad={() => {
            setLoaded(true);
            setFailed(false);
          }}
          onError={handleError}
          className={`block h-auto w-auto max-w-full object-contain transition-opacity duration-200 ${maxHeightClass} ${maxWidthClass} ${
            loaded && !failed ? "opacity-100" : failed ? "hidden" : "opacity-0"
          }`}
        />
      </div>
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