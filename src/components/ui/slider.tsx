import { Slider as SliderPrimitive } from "@base-ui/react/slider"
import { cn } from "cn"

type SliderProps = SliderPrimitive.Root.Props & {
  /** Render the numeric value centered under each thumb handle. */
  thumbLabels?: boolean;
};

function Slider({
  className,
  defaultValue,
  value,
  min = 0,
  max = 100,
  thumbLabels = false,
  ...props
}: SliderProps) {
  const _values = Array.isArray(value)
    ? value
    : Array.isArray(defaultValue)
      ? defaultValue
      : [min, max]

  return (
    <SliderPrimitive.Root
      className={cn("data-horizontal:w-full data-vertical:h-full", className)}
      data-slot="slider"
      defaultValue={defaultValue}
      value={value}
      min={min}
      max={max}
      thumbAlignment="center"
      {...props}
    >
      <SliderPrimitive.Control
        className={cn(
          "relative flex w-full touch-none items-center px-2 select-none data-disabled:opacity-50 data-vertical:h-full data-vertical:min-h-40 data-vertical:w-auto data-vertical:flex-col data-vertical:px-0",
          thumbLabels ? "py-1.5 pb-5" : "py-1.5",
        )}
      >
        <SliderPrimitive.Track
          data-slot="slider-track"
          className="relative h-1 w-full grow overflow-visible rounded-full bg-muted select-none data-vertical:h-full data-vertical:w-1"
        >
          <SliderPrimitive.Indicator
            data-slot="slider-range"
            className="bg-primary select-none data-horizontal:h-full data-vertical:w-full"
          />
          {Array.from({ length: _values.length }, (_, index) => {
            const thumbValue = _values[index];
            const showLabel =
              thumbLabels &&
              thumbValue !== undefined &&
              !(_values.length > 1 && index > 0 && thumbValue === _values[index - 1]);
            return (
              <SliderPrimitive.Thumb
                data-slot="slider-thumb"
                key={index}
                index={index}
                className="size-4 shrink-0 rounded-full border-2 border-brass-deep bg-paper ring-brass/40 transition-[color,box-shadow] select-none after:absolute after:-inset-2.5 hover:ring-3 focus-visible:ring-3 focus-visible:outline-hidden active:ring-3 disabled:pointer-events-none disabled:opacity-50"
              >
                {showLabel ? (
                  <span
                    className="pointer-events-none absolute top-[calc(100%+0.4rem)] left-1/2 -translate-x-1/2 whitespace-nowrap text-[0.6875rem] font-medium leading-none tabular-nums text-ink"
                    aria-hidden
                  >
                    {thumbValue}
                  </span>
                ) : null}
              </SliderPrimitive.Thumb>
            );
          })}
        </SliderPrimitive.Track>
      </SliderPrimitive.Control>
    </SliderPrimitive.Root>
  )
}

export { Slider }