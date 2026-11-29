export function BrandTitle({ className = "" }: { className?: string }) {
  return (
    <h1 className={`brand-title ${className}`.trim()}>
      <span className="brand-title-lead">Who’s the</span>
      <span className="brand-title-hoos">
        <span className="brand-title-hoo is-up">Hoo</span>
        <span className="brand-title-hoo is-down">Hoo</span>
      </span>
    </h1>
  );
}
