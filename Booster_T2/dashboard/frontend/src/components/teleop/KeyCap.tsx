interface KeyCapProps {
  label: string;
  caption?: string;
  sub?: string;
  active?: boolean;
  disabled?: boolean;
  variant?: "normal" | "stop" | "small";
}

/** Keyboard key with caption; lights up while the key is held. */
export function KeyCap({ label, caption, sub, active, disabled, variant = "normal" }: KeyCapProps) {
  return (
    <div className={`keycap keycap--${variant} ${active ? "keycap--active" : ""} ${disabled ? "keycap--disabled" : ""}`}>
      <kbd className="keycap__key">{label}</kbd>
      {caption && <span className="keycap__caption">{caption}</span>}
      {sub && <span className="keycap__sub">{sub}</span>}
    </div>
  );
}
