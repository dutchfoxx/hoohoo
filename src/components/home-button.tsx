"use client";

import { Home } from "lucide-react";

export function HomeButton({ onClick }: { onClick: () => void }) {
  return (
    <button type="button" aria-label="Home" onClick={onClick} className="chrome-circle">
      <Home className="size-6" strokeWidth={2} />
    </button>
  );
}
