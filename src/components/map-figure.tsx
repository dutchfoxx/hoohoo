"use client";

import { useEffect, useRef, useState } from "react";

const MAX_LOAD_ATTEMPTS = 4;
const RETRY_DELAY_MS = 350;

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
  const [ticket, setTicket] = useState(0);
  const ticketRef = useRef(ticket);
  const retryTimer = useRef<number | null>(null);

  ticketRef.current = ticket;

  const cacheBust =
    attempt > 0 ? `${src}${src.includes("?") ? "&" : "?"}retry=${attempt}` : src;

  useEffect(() => {
    setTicket((value) => value + 1);
    setLoaded(false);
    setFailed(false);
    setAttempt(0);
    if (retryTimer.current !== null) {
      window.clearTimeout(retryTimer.current);
      retryTimer.current = null;
    }
    return () => {
      if (retryTimer.current !== null) window.clearTimeout(retryTimer.current);
    };
  }, [src]);

  const isCurrent = (seen: number) => seen === ticketRef.current;

  const handleLoad = (seen: number) => {
    if (!isCurrent(seen)) return;
    setLoaded(true);
    setFailed(false);
  };

  const handleError = (seen: number) => {
    if (!isCurrent(seen)) return;
    setAttempt((value) => {
      if (value + 1 >= MAX_LOAD_ATTEMPTS) {
        setFailed(true);
        return value;
      }
      retryTimer.current = window.setTimeout(() => {
        if (!isCurrent(seen)) return;
        setLoaded(false);
        setFailed(false);
        setAttempt(value + 1);
      }, RETRY_DELAY_MS);
      return value;
    });
  };

  return (
    <figure
      className={`picture-frame overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
        compact ? "picture-frame-compact mt-3" : "mt-4"
      }`}
    >
      <div className="picture-frame-inner relative flex w-full items-center justify-center bg-paper-edge/20">
        {!loaded && !failed ? (
          <span className="absolute inset-0 flex items-center justify-center py-8 text-xs text-ink-soft">
            Loading picture…
          </span>
        ) : null}
        {failed ? (
          <span className="flex min-h-[5.5rem] w-full items-center justify-center px-4 py-6 text-center text-sm text-ink-soft">
            Picture didn&apos;t load.
          </span>
        ) : null}
        {!failed ? (
          /* eslint-disable-next-line @next/next/no-img-element */
          <img
            key={`${src}-${attempt}`}
            src={cacheBust}
            alt=""
            aria-hidden
            decoding="async"
            referrerPolicy="no-referrer"
            onLoad={() => handleLoad(ticketRef.current)}
            onError={() => handleError(ticketRef.current)}
            className={`picture-frame-img transition-opacity duration-200 ${
              loaded ? "opacity-100" : "opacity-0"
            }`}
          />
        ) : null}
      </div>
    </figure>
  );
}

export function MediaCredit({ text }: { text?: string }) {
  if (!text) return null;
  return (
    <p className="picture-credit mt-1.5 text-right text-[0.6875rem] leading-snug tracking-wide text-ink-soft">
      {text}
    </p>
  );
}

export function preloadPicture(src: string): void {
  const img = new Image();
  img.decoding = "async";
  img.referrerPolicy = "no-referrer";
  img.src = src;
}