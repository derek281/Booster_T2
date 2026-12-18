import type { ButtonHTMLAttributes } from "react";

interface KeyCapProps {
  label: string;
  caption?: string;
  sub?: string;
  active?: boolean;
  disabled?: boolean;
  button?: ButtonHTMLAttributes<HTMLButtonElement>;
  variant?: "normal" | "stop" | "small";
}

/** Keyboard key with caption; lights up while the key is held. */
export function KeyCap({ label, caption, sub, active, disabled, button, variant = "normal" }: KeyCapProps) {
  const className = `keycap keycap--${variant} ${active ? "keycap--active" : ""} ${disabled ? "keycap--disabled" : ""}`;
  const content = <>
    <kbd className="keycap__key">{label}</kbd>
    {caption && <span className="keycap__caption">{caption}</span>}
    {sub && <span className="keycap__sub">{sub}</span>}
  </>;
  return button
    ? <button type="button" className={className} disabled={disabled} {...button}>{content}</button>
    : <div className={className}>{content}</div>;
}
