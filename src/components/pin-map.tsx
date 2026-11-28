"use client";

import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent, type WheelEvent } from "react";
import { Minus, Plus } from "lucide-react";
import { pinCapitalPoints } from "@/lib/scoring";

type PinPath = {
  code: string;
  name: string;
  d: string;
  kind: "path" | "circle";
  cx?: number;
  cy?: number;
  r?: number;
};

const MIN_ZOOM = 1;
const MAX_ZOOM = 8;

const pinCache = new Map<string, Promise<ReturnType<typeof parseSvg>>>();

function parseSvg(markup: string): {
  viewBox: string;
  land: string[];
  pins: PinPath[];
  capital?: { x: number; y: number; maxR: number };
} {
  const doc = new DOMParser().parseFromString(markup, "image/svg+xml");
  const root = doc.documentElement;
  const viewBox = root.getAttribute("viewBox") || "0 0 900 640";
  const land: string[] = [];
  const pins: PinPath[] = [];
  const capX = Number(root.getAttribute("data-capital-x") || "");
  const capY = Number(root.getAttribute("data-capital-y") || "");
  const maxR = Number(root.getAttribute("data-max-r") || "");
  const capital =
    Number.isFinite(capX) && Number.isFinite(capY) && Number.isFinite(maxR) && maxR > 0
      ? { x: capX, y: capY, maxR }
      : undefined;
  for (const node of Array.from(root.querySelectorAll("path, circle"))) {
    const code = node.getAttribute("data-code") || "";
    const name = node.getAttribute("data-name") || code;
    if (node.tagName.toLowerCase() === "circle" && code) {
      pins.push({
        code,
        name,
        d: "",
        kind: "circle",
        cx: Number(node.getAttribute("cx") || 0),
        cy: Number(node.getAttribute("cy") || 0),
        r: Number(node.getAttribute("r") || 8),
      });
      continue;
    }
    const d = node.getAttribute("d") || "";
    if (!d) continue;
    if (code) pins.push({ code, name, d, kind: "path" });
    else land.push(d);
  }
  return { viewBox, land, pins, capital };
}

function loadPinSvg(src: string): Promise<ReturnType<typeof parseSvg>> {
  let pending = pinCache.get(src);
  if (!pending) {
    pending = fetch(src)
      .then((response) => {
        if (!response.ok) throw new Error(String(response.status));
        return response.text();
      })
      .then(parseSvg)
      .catch((error) => {
        pinCache.delete(src);
        throw error;
      });
    pinCache.set(src, pending);
  }
  return pending;
}

export function preloadPinMap(src: string): void {
  void loadPinSvg(src);
}

function svgPoint(svg: SVGSVGElement, clientX: number, clientY: number): { x: number; y: number } | null {
  const ctm = svg.getScreenCTM();
  if (!ctm) return null;
  const point = svg.createSVGPoint();
  point.x = clientX;
  point.y = clientY;
  const mapped = point.matrixTransform(ctm.inverse());
  return { x: mapped.x, y: mapped.y };
}

function starPoints(cx: number, cy: number, outer: number, inner: number): string {
  const pts: string[] = [];
  for (let i = 0; i < 5; i++) {
    const a = -Math.PI / 2 + (i * 2 * Math.PI) / 5;
    const b = a + Math.PI / 5;
    pts.push(`${cx + outer * Math.cos(a)},${cy + outer * Math.sin(a)}`);
    pts.push(`${cx + inner * Math.cos(b)},${cy + inner * Math.sin(b)}`);
  }
  return pts.join(" ");
}

function offsetMid(
  ax: number,
  ay: number,
  bx: number,
  by: number,
  away = 22,
): { x: number; y: number } {
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2;
  const dx = bx - ax;
  const dy = by - ay;
  const len = Math.hypot(dx, dy) || 1;
  return { x: mx - (dy / len) * away, y: my + (dx / len) * away };
}

function CapitalReveal({
  capital,
  guess,
  points,
  animate,
}: {
  capital: { x: number; y: number };
  guess: { x: number; y: number };
  points: number;
  animate: boolean;
}) {
  const [shown, setShown] = useState(animate ? 0 : points);
  const gap = Math.hypot(guess.x - capital.x, guess.y - capital.y);
  const scoreAt = offsetMid(guess.x, guess.y, capital.x, capital.y, gap < 36 ? 28 : 20);
  const guessLabelY = guess.y + (guess.y >= capital.y ? 22 : -16);
  const targetLabelY = capital.y + (capital.y > guess.y ? 22 : -16);

  useEffect(() => {
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!animate || reduced || points === 0) {
      const id = window.setTimeout(() => setShown(points), 0);
      return () => window.clearTimeout(id);
    }
    let frame = 0;
    const started = performance.now();
    const tick = (now: number) => {
      const t = Math.min(1, (now - started) / 720);
      const eased = 1 - (1 - t) ** 3;
      setShown(Math.round(points * eased));
      if (t < 1) frame = requestAnimationFrame(tick);
      else setShown(points);
    };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [animate, points, guess.x, guess.y]);

  return (
    <g className="pin-reveal" aria-hidden="true">
      {gap > 10 ? (
        <line
          className={`pin-link${animate ? " is-live" : ""}`}
          x1={guess.x}
          y1={guess.y}
          x2={capital.x}
          y2={capital.y}
        />
      ) : null}
      <CapitalStar capital={capital} labelY={targetLabelY} />
      <circle className="pin-mark-guess-dot" cx={guess.x} cy={guess.y} r={5.5} />
      <path
        className="pin-mark pin-mark-guess"
        d={`M${guess.x - 9} ${guess.y - 9} L${guess.x + 9} ${guess.y + 9} M${guess.x + 9} ${guess.y - 9} L${guess.x - 9} ${guess.y + 9}`}
      />
      <text className="pin-mark-label" x={guess.x} y={guessLabelY}>
        You
      </text>
      <text
        className={`pin-mark-score${points <= 0 ? " is-zero" : ""}`}
        x={scoreAt.x}
        y={scoreAt.y}
      >
        {points > 0 ? `+${shown}` : "0"}
      </text>
    </g>
  );
}

function CapitalStar({ capital, labelY }: { capital: { x: number; y: number }; labelY: number }) {
  return (
    <>
      <circle className="pin-mark-target-ring" cx={capital.x} cy={capital.y} r={16} />
      <polygon
        className="pin-mark pin-mark-target"
        points={starPoints(capital.x, capital.y, 11, 4.6)}
      />
      <text className="pin-mark-label" x={capital.x} y={labelY}>
        Capital
      </text>
    </>
  );
}

export function PinMap({
  src,
  target,
  pickedCode,
  disabled = false,
  compact = false,
  preview = false,
  mode = "country",
  guess,
  points,
  onPick,
  onDrop,
}: {
  src: string;
  target: string;
  pickedCode?: string;
  disabled?: boolean;
  compact?: boolean;
  preview?: boolean;
  mode?: "country" | "capital";
  guess?: { x: number; y: number };
  points?: number;
  onPick?: (code: string, name: string) => void;
  onDrop?: (point: { x: number; y: number; points: number }) => void;
}) {
  const locked = compact || preview;
  const stageRef = useRef<HTMLDivElement>(null);
  const drag = useRef<{
    pointer: number;
    startX: number;
    startY: number;
    originX: number;
    originY: number;
    moved: boolean;
  } | null>(null);
  const svgRef = useRef<SVGSVGElement>(null);
  const [ready, setReady] = useState<ReturnType<typeof parseSvg> | null>(null);
  const [failed, setFailed] = useState(false);
  const [zoom, setZoom] = useState(1);
  const [pan, setPan] = useState({ x: 0, y: 0 });

  useEffect(() => {
    let cancelled = false;
    const reset = window.setTimeout(() => {
      setFailed(false);
      setZoom(1);
      setPan({ x: 0, y: 0 });
    }, 0);
    loadPinSvg(src)
      .then((parsed) => {
        if (!cancelled) setReady(parsed);
      })
      .catch(() => {
        if (!cancelled) setFailed(true);
      });
    return () => {
      cancelled = true;
      window.clearTimeout(reset);
    };
  }, [src]);

  function clampPan(next: { x: number; y: number }, nextZoom = zoom) {
    const node = stageRef.current;
    if (!node) return next;
    const limitX = (node.clientWidth * (nextZoom - 1)) / 2 + 24;
    const limitY = (node.clientHeight * (nextZoom - 1)) / 2 + 24;
    return {
      x: Math.min(limitX, Math.max(-limitX, next.x)),
      y: Math.min(limitY, Math.max(-limitY, next.y)),
    };
  }

  function changeZoom(direction: 1 | -1) {
    setZoom((current) => {
      const factor = direction > 0 ? 1.4 : 1 / 1.4;
      const next = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, Number((current * factor).toFixed(2))));
      setPan((value) => clampPan(value, next));
      return next;
    });
  }

  function onPointerDown(event: ReactPointerEvent<HTMLDivElement>) {
    if (locked) return;
    if (event.target instanceof Element && event.target.closest(".pin-zoom")) return;
    event.currentTarget.setPointerCapture(event.pointerId);
    drag.current = {
      pointer: event.pointerId,
      startX: event.clientX,
      startY: event.clientY,
      originX: pan.x,
      originY: pan.y,
      moved: false,
    };
  }

  function onPointerMove(event: ReactPointerEvent<HTMLDivElement>) {
    const active = drag.current;
    if (!active || active.pointer !== event.pointerId) return;
    const dx = event.clientX - active.startX;
    const dy = event.clientY - active.startY;
    if (Math.hypot(dx, dy) > 6) active.moved = true;
    if (active.moved) {
      setPan(clampPan({ x: active.originX + dx, y: active.originY + dy }));
    }
  }

  function endDrag(event: ReactPointerEvent<HTMLDivElement>) {
    const active = drag.current;
    if (!active || active.pointer !== event.pointerId) return;
    const moved = active.moved;
    drag.current = null;
    if (event.currentTarget.hasPointerCapture(event.pointerId)) {
      event.currentTarget.releasePointerCapture(event.pointerId);
    }
    if (moved || disabled || locked) return;
    if (mode === "capital") {
      const svg = svgRef.current;
      const capital = ready?.capital;
      if (!svg || !capital) return;
      const point = svgPoint(svg, event.clientX, event.clientY);
      if (!point) return;
      const distance = Math.hypot(point.x - capital.x, point.y - capital.y);
      onDrop?.({ x: point.x, y: point.y, points: pinCapitalPoints(distance, capital.maxR) });
      return;
    }
    const node = document.elementFromPoint(event.clientX, event.clientY);
    const host = node instanceof Element ? node.closest("[data-code]") : null;
    const code = host?.getAttribute("data-code");
    const name = host?.getAttribute("data-name");
    if (code) onPick?.(code, name || code);
  }

  function onWheel(event: WheelEvent<HTMLDivElement>) {
    if (locked) return;
    event.preventDefault();
    changeZoom(event.deltaY < 0 ? 1 : -1);
  }

  const wanted = target.toUpperCase();
  const picked = (pickedCode ?? "").toUpperCase();

  return (
    <div className={`pin-map${compact ? " pin-map-compact" : ""}${preview ? " answer-preview" : ""}`}>
      <div
        ref={stageRef}
        className={`pin-stage${mode === "capital" ? " pin-stage-aim" : ""}`}
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUp={endDrag}
        onPointerCancel={endDrag}
        onWheel={onWheel}
      >
        {failed ? (
          <p className="pin-status">Map didn’t load.</p>
        ) : !ready ? (
          <p className="pin-status">Loading map…</p>
        ) : (
          <svg
            ref={svgRef}
            viewBox={ready.viewBox}
            className="pin-svg"
            role="img"
            aria-label={mode === "capital" ? "Country map" : "Continent map"}
            style={{ transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})` }}
          >
            {ready.land.map((d) => (
              <path key={d.slice(0, 24)} d={d} className="pin-land" />
            ))}
            {ready.pins.map((pin) => {
              const code = pin.code.toUpperCase();
              const state =
                disabled && code === wanted
                  ? "target"
                  : disabled && picked && code === picked
                    ? "wrong"
                    : "";
              const className = `pin-country${state ? ` is-${state}` : ""}`;
              if (pin.kind === "circle") {
                return (
                  <circle
                    key={`hit-${pin.code}`}
                    className={`${className} pin-hit`}
                    data-code={pin.code}
                    data-name={pin.name}
                    cx={pin.cx}
                    cy={pin.cy}
                    r={pin.r}
                  />
                );
              }
              return (
                <path
                  key={pin.code}
                  className={className}
                  data-code={pin.code}
                  data-name={pin.name}
                  d={pin.d}
                />
              );
            })}
            {mode === "capital" && ready.capital && guess ? (
              <CapitalReveal
                capital={ready.capital}
                guess={guess}
                points={points ?? 0}
                animate={preview || !compact}
              />
            ) : mode === "capital" && ready.capital && (disabled || preview) ? (
              <g className="pin-reveal" aria-hidden="true">
                <CapitalStar capital={ready.capital} labelY={ready.capital.y < 36 ? ready.capital.y + 28 : ready.capital.y - 22} />
              </g>
            ) : null}
          </svg>
        )}
        {locked ? null : (
          <div className="pin-zoom" role="group" aria-label="Map zoom">
            <button
              type="button"
              aria-label="Zoom in"
              onPointerDown={(event) => event.stopPropagation()}
              onClick={(event) => {
                event.stopPropagation();
                changeZoom(1);
              }}
            >
              <Plus className="size-4" strokeWidth={2.2} />
            </button>
            <button
              type="button"
              aria-label="Zoom out"
              onPointerDown={(event) => event.stopPropagation()}
              onClick={(event) => {
                event.stopPropagation();
                changeZoom(-1);
              }}
              disabled={zoom <= MIN_ZOOM}
            >
              <Minus className="size-4" strokeWidth={2.2} />
            </button>
          </div>
        )}
      </div>
      {locked ? null : (
        <p className="pin-hint">
          {mode === "capital"
            ? "Tap the capital · drag to move · pinch or use + − to zoom"
            : "Tap the country · drag to move · pinch or use + − to zoom"}
        </p>
      )}
    </div>
  );
}
