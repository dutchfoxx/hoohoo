"use client";

import { useEffect, useRef, useState, type ChangeEvent } from "react";
import { Camera } from "lucide-react";
import { cn } from "cn";
import { sanitizeFace } from "@/lib/multiplayer/protocol";

const FACE_PX = 192;
const JPEG_QUALITY = 0.72;

export function PlayerFace({
  face,
  className = "size-7",
}: {
  face?: string | null;
  className?: string;
}) {
  if (!face) return null;
  return <img src={face} alt="" className={cn("rounded-full object-cover", className)} />;
}

export function HoohooFaceCapture({
  value,
  onChange,
}: {
  value: string | null;
  onChange: (face: string | null) => void;
}) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const fileRef = useRef<HTMLInputElement>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const [live, setLive] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!live) return;
    let cancelled = false;

    async function start() {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: { facingMode: "user", width: { ideal: 480 }, height: { ideal: 480 } },
          audio: false,
        });
        if (cancelled) {
          stopTracks(stream);
          return;
        }
        streamRef.current = stream;
        const video = videoRef.current;
        if (!video) {
          stopTracks(stream);
          return;
        }
        video.srcObject = stream;
        await video.play();
      } catch {
        if (cancelled) return;
        setLive(false);
        fileRef.current?.click();
      }
    }

    void start();
    return () => {
      cancelled = true;
      stopTracks(streamRef.current);
      streamRef.current = null;
      const video = videoRef.current;
      if (video) video.srcObject = null;
    };
  }, [live]);

  function closeCamera() {
    stopTracks(streamRef.current);
    streamRef.current = null;
    setLive(false);
  }

  function snap() {
    const video = videoRef.current;
    if (!video) return;
    const face = squareJpegFromVideo(video);
    closeCamera();
    if (!face) {
      setError("Could not take that picture.");
      return;
    }
    setError(null);
    onChange(face);
  }

  async function onFile(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;
    try {
      const face = await squareJpegFromFile(file);
      if (!face) {
        setError("Could not take that picture.");
        return;
      }
      setError(null);
      onChange(face);
    } catch {
      setError("Could not take that picture.");
    }
  }

  function onCircle() {
    if (live) {
      snap();
      return;
    }
    setError(null);
    if (!navigator.mediaDevices?.getUserMedia) {
      fileRef.current?.click();
      return;
    }
    setLive(true);
  }

  return (
    <div className="mt-5 flex flex-col items-center">
      <button
        type="button"
        onClick={onCircle}
        aria-label={live ? "Snap photo" : value ? "Retake photo" : "Take your nicest hoohoo face"}
        className={cn(
          "relative size-36 overflow-hidden rounded-full border-2 bg-white/50 shadow-inner",
          live ? "border-brass" : value ? "border-paper-edge" : "border-dashed border-paper-edge",
        )}
      >
        {live ? (
          <video
            ref={videoRef}
            autoPlay
            muted
            playsInline
            className="size-full scale-x-[-1] object-cover"
          />
        ) : value ? (
          <img src={value} alt="" className="size-full object-cover" />
        ) : (
          <span className="flex size-full flex-col items-center justify-center gap-1 text-ink-soft">
            <Camera className="size-8" strokeWidth={1.6} />
          </span>
        )}
      </button>
      <p className="mt-2.5 text-center text-sm text-ink-soft">Take your nicest hoohoo face</p>
      <p className="mt-1 max-w-[16rem] text-center text-[0.7rem] leading-snug text-ink-soft/80">
        Shown only to this table. Cleared when the table packs up, or within 12 hours.
      </p>
      {live ? (
        <div className="mt-2 flex items-center gap-3">
          <button
            type="button"
            onClick={snap}
            className="rounded-full bg-ink px-4 py-1.5 text-sm font-medium text-chalk"
          >
            Snap
          </button>
          <button type="button" onClick={closeCamera} className="text-sm text-ink-soft">
            Cancel
          </button>
        </div>
      ) : null}
      {error ? <p className="mt-2 text-sm text-claret">{error}</p> : null}
      <input
        ref={fileRef}
        type="file"
        accept="image/*"
        capture="user"
        className="sr-only"
        onChange={(event) => void onFile(event)}
      />
    </div>
  );
}

function stopTracks(stream: MediaStream | null) {
  stream?.getTracks().forEach((track) => track.stop());
}

function squareJpegFromVideo(video: HTMLVideoElement): string | null {
  const width = video.videoWidth;
  const height = video.videoHeight;
  if (!width || !height) return null;
  return drawSquare(video, width, height, true);
}

async function squareJpegFromFile(file: File): Promise<string | null> {
  const bitmap = await createImageBitmap(file);
  try {
    return drawSquare(bitmap, bitmap.width, bitmap.height, false);
  } finally {
    bitmap.close();
  }
}

function drawSquare(
  source: CanvasImageSource,
  width: number,
  height: number,
  mirror: boolean,
): string | null {
  const side = Math.min(width, height);
  const sx = (width - side) / 2;
  const sy = (height - side) / 2;
  const canvas = document.createElement("canvas");
  canvas.width = FACE_PX;
  canvas.height = FACE_PX;
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  if (mirror) {
    ctx.translate(FACE_PX, 0);
    ctx.scale(-1, 1);
  }
  ctx.drawImage(source, sx, sy, side, side, 0, 0, FACE_PX, FACE_PX);
  return sanitizeFace(canvas.toDataURL("image/jpeg", JPEG_QUALITY));
}
