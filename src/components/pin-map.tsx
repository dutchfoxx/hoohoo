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

function svgPoint(svg: SVGSVGElement, clientX: number, clientY: number): { x: number; y: number } | null {
  const ctm = svg.getScreenCTM();
  if (!ctm) return null;
  const point = svg.createSVGPoint();
  point.x = clientX;
  point.y = clientY;
  const mapped = point.matrixTransform(ctm.inverse());
  return { x: mapped.x, y: mapped.y };
}

export function PinMap({
  src,
  target,
  pickedCode,
  disabled = false,
  compact = false,
  mode = "country",
  guess,
  onPick,
  onDrop,
}: {
  src: string;
  target: string;
  pickedCode?: string;
  disabled?: boolean;
  compact?: boolean;
  mode?: "country" | "capital";
  guess?: { x: number; y: number };
  onPick?: (code: string, name: string) => void;
  onDrop?: (point: { x: number; y: number; points: number }) => void;
}) {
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
    setReady(null);
    setFailed(false);
    setZoom(1);
    setPan({ x: 0, y: 0 });
    fetch(src)
      .then((response) => {
        if (!response.ok) throw new Error(String(response.status));
        return response.text();
      })
      .then((markup) => {
        if (!cancelled) setReady(parseSvg(markup));
      })
      .catch(() => {
        if (!cancelled) setFailed(true);
      });
    return () => {
      cancelled = true;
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
    if (compact) return;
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
    if (moved || disabled || compact) return;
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
    if (compact) return;
    event.preventDefault();
    changeZoom(event.deltaY < 0 ? 1 : -1);
  }

  const wanted = target.toUpperCase();
  const picked = (pickedCode ?? "").toUpperCase();

  return (
    <div className={`pin-map ${compact ? "pin-map-compact" : ""}`}>
      <div
        ref={stageRef}
        className="pin-stage"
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
            {mode === "capital" && ready.capital && disabled ? (
              <circle
                className="pin-mark pin-mark-target"
                cx={ready.capital.x}
                cy={ready.capital.y}
                r={7}
              />
            ) : null}
            {mode === "capital" && guess ? (
              <circle className="pin-mark pin-mark-guess" cx={guess.x} cy={guess.y} r={6} />
            ) : null}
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
          </svg>
        )}
        {compact ? null : (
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
      {compact ? null : (
        <p className="pin-hint">
          {mode === "capital"
            ? "Tap the capital · drag to move · pinch or use + − to zoom"
            : "Tap the country · drag to move · pinch or use + − to zoom"}
        </p>
      )}
    </div>
  );
}
