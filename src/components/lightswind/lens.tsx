"use client";
/** Lens — original Lightswind UI component. (c) Lightswind Labs. */

import React, { useCallback, useEffect, useRef, useState } from "react";
import { cn } from "@/lib/utils";

export interface LensProps {
  children: React.ReactNode;
  /** Magnification inside the loupe. */
  zoom?: number;
  /** Loupe diameter (or height for "bar") in px. */
  size?: number;
  /** Loupe outline: a round glass, a rounded square, or a wide reading bar. */
  shape?: "circle" | "rounded" | "bar";
  /** Park the loupe at a point (px from the content's top-left) instead of following the pointer. */
  pinned?: { x: number; y: number };
  /** Scroll over the content to change the zoom (this captures the wheel, so page scroll stops over it). */
  wheelZoom?: boolean;
  minZoom?: number;
  maxZoom?: number;
  /** How quickly the loupe catches the pointer, 0.05 (lazy) to 1 (instant). */
  follow?: number;
  /** Thin crosshair in the middle of the loupe. */
  reticle?: boolean;
  /** Small chip on the rim showing the zoom, e.g. "2.5x". */
  readout?: boolean;
  /** Called when the wheel changes the zoom. */
  onZoomChange?: (zoom: number) => void;
  /** Classes for the outer frame (size, padding, rounding). */
  className?: string;
  /** Classes for the layout of the children (flex, gap...); used for the magnified copy too. */
  contentClassName?: string;
  /** Extra classes for the loupe rim. */
  lensClassName?: string;
}

function useReducedMotion() {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia?.("(prefers-reduced-motion: reduce)");
    if (!mq) return;
    const on = () => setReduced(mq.matches);
    on();
    mq.addEventListener("change", on);
    return () => mq.removeEventListener("change", on);
  }, []);
  return reduced;
}

export function Lens({
  children,
  zoom = 2,
  size = 160,
  shape = "circle",
  pinned,
  wheelZoom = false,
  minZoom = 1.25,
  maxZoom = 6,
  follow = 0.28,
  reticle = false,
  readout = true,
  onZoomChange,
  className,
  contentClassName,
  lensClassName,
}: LensProps) {
  const reduced = useReducedMotion();
  const stageRef = useRef<HTMLDivElement | null>(null);
  const copyRef = useRef<HTMLDivElement | null>(null);
  const scaleRef = useRef<HTMLDivElement | null>(null);
  const rimRef = useRef<HTMLDivElement | null>(null);
  const target = useRef({ x: 0, y: 0 });
  const pos = useRef({ x: 0, y: 0 });
  const raf = useRef<number | null>(null);
  const [hovering, setHovering] = useState(false);
  const [level, setLevel] = useState(zoom);
  const levelRef = useRef(zoom);

  useEffect(() => {
    setLevel(zoom);
  }, [zoom]);
  levelRef.current = level;

  const shown = hovering || !!pinned;
  // Mount the magnified copy on first use and keep it, so it can fade out with the rim.
  const [armed, setArmed] = useState(false);
  useEffect(() => {
    if (shown) setArmed(true);
  }, [shown]);
  const w = shape === "bar" ? size * 2.4 : size;
  const h = shape === "bar" ? size * 0.62 : size;
  const corner = shape === "circle" ? h / 2 : shape === "bar" ? h / 2.6 : size * 0.22;

  /* Write the loupe position straight to the DOM: clip the magnified copy to the loupe and
     scale it about the loupe centre, so the point under the centre stays put. */
  const paint = useCallback(() => {
    const { x, y } = pos.current;
    const z = levelRef.current;
    const copy = copyRef.current;
    const scaled = scaleRef.current;
    const rim = rimRef.current;
    if (copy) {
      const top = y - h / 2;
      const left = x - w / 2;
      const sw = copy.clientWidth;
      const sh = copy.clientHeight;
      copy.style.clipPath = `inset(${top}px ${sw - left - w}px ${sh - top - h}px ${left}px round ${corner}px)`;
    }
    if (scaled) scaled.style.transform = `translate(${x * (1 - z)}px, ${y * (1 - z)}px) scale(${z})`;
    if (rim) rim.style.transform = `translate(${x - w / 2}px, ${y - h / 2}px)`;
  }, [w, h, corner]);

  const tick = useCallback(() => {
    const k = reduced ? 1 : Math.min(1, Math.max(0.05, follow));
    const p = pos.current;
    const t = target.current;
    p.x += (t.x - p.x) * k;
    p.y += (t.y - p.y) * k;
    paint();
    if (Math.abs(t.x - p.x) > 0.2 || Math.abs(t.y - p.y) > 0.2) raf.current = requestAnimationFrame(tick);
    else {
      p.x = t.x;
      p.y = t.y;
      paint();
      raf.current = null;
    }
  }, [follow, paint, reduced]);

  const kick = useCallback(() => {
    if (raf.current == null) raf.current = requestAnimationFrame(tick);
  }, [tick]);

  useEffect(
    () => () => {
      if (raf.current != null) cancelAnimationFrame(raf.current);
    },
    []
  );

  // Pinned: jump there, and repaint when the shape or zoom changes.
  useEffect(() => {
    if (pinned) {
      target.current = { ...pinned };
      pos.current = { ...pinned };
    }
    paint();
  }, [pinned?.x, pinned?.y, paint, level, shown, armed]); // eslint-disable-line react-hooks/exhaustive-deps

  // Repaint on resize so the clip stays in step with the content box.
  useEffect(() => {
    const stage = stageRef.current;
    if (!stage) return;
    const ro = new ResizeObserver(() => paint());
    ro.observe(stage);
    return () => ro.disconnect();
  }, [paint]);

  // Wheel zoom needs a non-passive listener to keep the page still while zooming.
  useEffect(() => {
    const stage = stageRef.current;
    if (!stage || !wheelZoom) return;
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      e.stopPropagation(); // keeps smooth-scroll libraries (Lenis) from moving the page too
      const next = Math.min(maxZoom, Math.max(minZoom, levelRef.current * Math.exp(-e.deltaY * 0.0015)));
      levelRef.current = next;
      setLevel(next);
      onZoomChange?.(next);
      paint();
    };
    stage.addEventListener("wheel", onWheel, { passive: false });
    return () => stage.removeEventListener("wheel", onWheel);
  }, [wheelZoom, minZoom, maxZoom, onZoomChange, paint]);

  const locate = (e: React.PointerEvent) => {
    const r = stageRef.current?.getBoundingClientRect();
    if (!r) return null;
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  };

  const onEnter = (e: React.PointerEvent) => {
    if (pinned) return;
    const p = locate(e);
    if (!p) return;
    target.current = p;
    pos.current = { ...p };
    setHovering(true);
    paint();
  };
  const onMove = (e: React.PointerEvent) => {
    if (pinned) return;
    const p = locate(e);
    if (!p) return;
    target.current = p;
    if (!hovering) {
      pos.current = { ...p };
      setHovering(true);
    }
    kick();
  };
  const onLeave = () => {
    if (!pinned) setHovering(false);
  };

  return (
    <div className={cn("relative overflow-visible", className)}>
      <div
        ref={stageRef}
        onPointerEnter={onEnter}
        onPointerMove={onMove}
        onPointerLeave={onLeave}
        onPointerCancel={onLeave}
        className={cn("relative h-full w-full", shown && !pinned && "cursor-none")}
      >
        <div className={cn("h-full w-full", contentClassName)}>{children}</div>

        {/* The magnified copy, clipped to the loupe. Inert so it never takes focus or clicks. */}
        <div
          ref={copyRef}
          aria-hidden
          inert
          className={cn(
            "pointer-events-none absolute inset-0 z-10",
            !reduced && "transition-opacity duration-300 ease-out",
            shown ? "opacity-100" : "opacity-0"
          )}
        >
          {armed && (
            <div ref={scaleRef} className="h-full w-full origin-top-left will-change-transform">
              <div className={cn("h-full w-full", contentClassName)}>{children}</div>
            </div>
          )}
        </div>

        {/* The glass rim, highlight and optional reticle / readout. */}
        <div
          ref={rimRef}
          aria-hidden
          className={cn(
            "pointer-events-none absolute left-0 top-0 z-20",
            !reduced && "transition-opacity duration-300 ease-out",
            shown ? "opacity-100" : "opacity-0"
          )}
          style={{ width: w, height: h }}
        >
          <div
            className={cn(
              "absolute inset-0 ring-1 ring-black/10 shadow-[0_8px_20px_-6px_rgba(0,0,0,0.35),inset_0_0_0_3px_rgba(255,255,255,0.85),inset_0_2px_10px_rgba(255,255,255,0.5)] dark:ring-white/15 dark:shadow-[0_8px_20px_-6px_rgba(0,0,0,0.55),inset_0_0_0_3px_rgba(24,24,27,0.9),inset_0_2px_10px_rgba(255,255,255,0.12)]",
              lensClassName
            )}
            style={{ borderRadius: corner }}
          />
          {/* Specular sweep across the upper glass. */}
          <div
            className="absolute inset-[3px] bg-gradient-to-b from-white/30 via-transparent to-transparent opacity-70 dark:from-white/10"
            style={{ borderRadius: Math.max(0, corner - 3) }}
          />
          {reticle && (
            <>
              <span className="absolute left-1/2 top-1/2 h-px w-4 -translate-x-1/2 -translate-y-1/2 bg-white/80 mix-blend-difference" />
              <span className="absolute left-1/2 top-1/2 h-4 w-px -translate-x-1/2 -translate-y-1/2 bg-white/80 mix-blend-difference" />
            </>
          )}
          {readout && (
            <span className="absolute bottom-0 left-1/2 -translate-x-1/2 translate-y-1/2 rounded-full border border-black/10 bg-white px-2 py-0.5 font-mono text-[10px] font-medium tabular-nums text-zinc-900 shadow-sm dark:border-white/10 dark:bg-zinc-900 dark:text-zinc-100">
              {level.toFixed(1)}x
            </span>
          )}
        </div>
      </div>
    </div>
  );
}

export default Lens;
