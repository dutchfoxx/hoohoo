"use client";

import { useEffect, useState } from "react";

/** Compact QR via a single SVG using the qr-server API is avoided; we draw with a tiny matrix from `qrcode` if present, else a fallback link. */
export function QrCode({ value, label }: { value: string; label: string }) {
  const [svg, setSvg] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    import("qrcode")
      .then((mod) => mod.default.toString(value, { type: "svg", margin: 1, color: { dark: "#1d1a15", light: "#f3ead8" } }))
      .then((markup) => {
        if (!cancelled) setSvg(markup);
      })
      .catch(() => {
        if (!cancelled) setSvg(null);
      });
    return () => {
      cancelled = true;
    };
  }, [value]);

  if (!svg) {
    return (
      <a href={value} className="block rounded-xl border border-paper-edge bg-white/50 p-3 text-center text-xs text-ink-soft">
        Open {label}
      </a>
    );
  }

  return (
    <div
      className="overflow-hidden rounded-xl border border-paper-edge bg-paper p-1.5"
      aria-label={label}
      dangerouslySetInnerHTML={{ __html: svg }}
    />
  );
}
