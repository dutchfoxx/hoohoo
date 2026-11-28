"use client";

import NextImage from "next/image";
import { useEffect, useRef, useState } from "react";

const MAX_LOAD_ATTEMPTS = 6;
const RETRY_DELAY_MS = 400;

function markLoaded(img: HTMLImageElement, onOk: () => void): void {
  if (img.complete && img.naturalWidth > 0) onOk();
}

function imageSrc(src: string, attempt: number): string {
  if (attempt === 0 || src.startsWith("/")) return src;
  return `${src}${src.includes("?") ? "&" : "?"}retry=${attempt}`;
}

export function QuestionFigure({
  src,
  compact = false,
  badge = false,
  preview = false,
}: {
  src: string;
  compact?: boolean;
  badge?: boolean;
  preview?: boolean;
}) {
  const [loaded, setLoaded] = useState(false);
  const [failed, setFailed] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [ticket, setTicket] = useState(0);
  const [slow, setSlow] = useState(false);
  const ticketRef = useRef(ticket);
  const retryTimer = useRef<number | null>(null);

  const resolvedSrc = imageSrc(src, attempt);

  useEffect(() => {
    if (loaded || failed) return;
    const wait = window.setTimeout(() => setSlow(true), 160);
    return () => window.clearTimeout(wait);
  }, [loaded, failed, src, attempt]);

  useEffect(() => {
    let alive = true;
    queueMicrotask(() => {
      if (!alive) return;
      setTicket((value) => value + 1);
      setLoaded(false);
      setFailed(false);
      setAttempt(0);
      setSlow(false);
    });
    if (retryTimer.current !== null) {
      window.clearTimeout(retryTimer.current);
      retryTimer.current = null;
    }
    return () => {
      alive = false;
      if (retryTimer.current !== null) window.clearTimeout(retryTimer.current);
    };
  }, [src]);

  const isCurrent = (seen: number) => seen === ticketRef.current;

  const handleLoad = (seen: number) => {
    if (!isCurrent(seen)) return;
    setLoaded(true);
    setFailed(false);
  };

  const scheduleRetry = (seen: number, value: number) => {
    if (!isCurrent(seen)) return;
    if (value + 1 >= MAX_LOAD_ATTEMPTS) {
      setFailed(true);
      return;
    }
    retryTimer.current = window.setTimeout(() => {
      if (!isCurrent(seen)) return;
      setLoaded(false);
      setFailed(false);
      setAttempt(value + 1);
    }, RETRY_DELAY_MS);
  };

  const handleError = (seen: number) => {
    if (!isCurrent(seen)) return;
    setAttempt((value) => {
      scheduleRetry(seen, value);
      return value;
    });
  };

  const bindImage = (img: HTMLImageElement | null, seen: number) => {
    if (!img) return;
    ticketRef.current = seen;
    markLoaded(img, () => handleLoad(seen));
  };

  return (
    <figure
      className={`picture-frame overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
        preview ? "picture-frame-preview mt-0" : compact ? "picture-frame-compact mt-3" : "mt-4"
      }${badge ? " picture-frame-badge" : ""}`}
    >
      <div className="picture-frame-inner relative flex w-full items-center justify-center bg-paper-edge/20">
        {!loaded && !failed && slow ? (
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
          src.startsWith("http://") || src.startsWith("https://") ? (
            <NextImage
              key={`${src}-${attempt}`}
              src={resolvedSrc}
              alt=""
              aria-hidden
              width={800}
              height={600}
              referrerPolicy="no-referrer"
              onLoad={() => handleLoad(ticketRef.current)}
              onError={() => handleError(ticketRef.current)}
              className={`picture-frame-img transition-opacity duration-200 ${
                loaded ? "opacity-100" : "opacity-0"
              }`}
            />
          ) : (
            /* Local maps are SVGs; Next Image is a poor fit for those, and local clues already live under /images. */
            /* eslint-disable-next-line @next/next/no-img-element */
            <img
              key={`${src}-${attempt}`}
              ref={(img) => bindImage(img, ticketRef.current)}
              src={resolvedSrc}
              alt=""
              aria-hidden
              decoding="async"
              onLoad={() => handleLoad(ticketRef.current)}
              onError={() => handleError(ticketRef.current)}
              className={`picture-frame-img transition-opacity duration-200 ${
                loaded ? "opacity-100" : "opacity-0"
              }`}
            />
          )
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