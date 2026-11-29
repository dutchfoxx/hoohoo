"use client";

import type { ReactNode } from "react";
import { Popover } from "@base-ui/react/popover";

function FlagFrame({
  children,
  label,
  size = "md",
}: {
  children: ReactNode;
  label: string;
  size?: "md" | "lg";
}) {
  return (
    <span
      className={`relative block overflow-hidden rounded-[4px] ring-1 ring-black/20 ${
        size === "lg" ? "h-6 w-[1.85rem]" : "h-5 w-7"
      }`}
      role="img"
      aria-label={label}
    >
      {children}
    </span>
  );
}

function FlagGb() {
  return (
    <FlagFrame label="United Kingdom">
      <svg viewBox="0 0 60 30" className="h-full w-full" aria-hidden>
        <rect width="60" height="30" fill="#012169" />
        <path d="M0 0 L60 30 M60 0 L0 30" stroke="#fff" strokeWidth="10" />
        <path d="M0 0 L60 30 M60 0 L0 30" stroke="#C8102E" strokeWidth="6" />
        <path d="M30 0 V30 M0 15 H60" stroke="#fff" strokeWidth="16" />
        <path d="M30 0 V30 M0 15 H60" stroke="#C8102E" strokeWidth="10" />
      </svg>
    </FlagFrame>
  );
}

function FlagFr() {
  return (
    <FlagFrame label="France">
      <svg viewBox="0 0 60 30" className="h-full w-full" aria-hidden>
        <rect width="20" height="30" fill="#002395" />
        <rect x="20" width="20" height="30" fill="#fff" />
        <rect x="40" width="20" height="30" fill="#ED2939" />
      </svg>
    </FlagFrame>
  );
}

function FlagDe() {
  return (
    <FlagFrame label="Germany">
      <svg viewBox="0 0 60 30" className="h-full w-full" aria-hidden>
        <rect width="60" height="10" fill="#000" />
        <rect y="10" width="60" height="10" fill="#DD0000" />
        <rect y="20" width="60" height="10" fill="#FFCE00" />
      </svg>
    </FlagFrame>
  );
}

function FlagGr() {
  return (
    <FlagFrame label="Greece">
      <svg viewBox="0 0 60 30" className="h-full w-full" aria-hidden>
        <rect width="60" height="30" fill="#0D5EAF" />
        <rect y="3.33" width="60" height="3.33" fill="#fff" />
        <rect y="10" width="60" height="3.33" fill="#fff" />
        <rect y="16.67" width="60" height="3.33" fill="#fff" />
        <rect y="23.33" width="60" height="3.33" fill="#fff" />
        <rect width="16" height="16.67" fill="#0D5EAF" />
        <rect x="6.5" width="3" height="16.67" fill="#fff" />
        <rect y="6.83" width="16" height="3" fill="#fff" />
      </svg>
    </FlagFrame>
  );
}

const OPTIONS = [
  { id: "en", label: "English", flag: <FlagGb />, current: true },
  { id: "fr", label: "Français", flag: <FlagFr />, current: false },
  { id: "de", label: "Deutsch", flag: <FlagDe />, current: false },
  { id: "el", label: "Ελληνικά", flag: <FlagGr />, current: false },
] as const;

export function LanguageMenu() {
  return (
    <Popover.Root>
      <Popover.Trigger aria-label="Language, English" className="chrome-circle">
        <FlagFrame label="United Kingdom" size="lg">
          <svg viewBox="0 0 60 30" className="h-full w-full" aria-hidden>
            <rect width="60" height="30" fill="#012169" />
            <path d="M0 0 L60 30 M60 0 L0 30" stroke="#fff" strokeWidth="10" />
            <path d="M0 0 L60 30 M60 0 L0 30" stroke="#C8102E" strokeWidth="6" />
            <path d="M30 0 V30 M0 15 H60" stroke="#fff" strokeWidth="16" />
            <path d="M30 0 V30 M0 15 H60" stroke="#C8102E" strokeWidth="10" />
          </svg>
        </FlagFrame>
      </Popover.Trigger>
      <Popover.Portal>
        <Popover.Positioner align="end" side="bottom" sideOffset={8} className="z-50">
          <Popover.Popup className="paper w-48 rounded-2xl p-2 shadow-lg outline-none">
            <Popover.Title className="px-2 pt-1 pb-2 text-xs tracking-[0.16em] text-brass-deep uppercase">
              Language
            </Popover.Title>
            <ul className="flex flex-col">
              {OPTIONS.map((option) => (
                <li key={option.id}>
                  <button
                    type="button"
                    disabled={!option.current}
                    aria-current={option.current ? "true" : undefined}
                    className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-sm ${
                      option.current
                        ? "bg-walnut text-chalk"
                        : "cursor-not-allowed text-ink-soft opacity-55"
                    }`}
                  >
                    {option.flag}
                    <span>{option.label}</span>
                  </button>
                </li>
              ))}
            </ul>
          </Popover.Popup>
        </Popover.Positioner>
      </Popover.Portal>
    </Popover.Root>
  );
}
