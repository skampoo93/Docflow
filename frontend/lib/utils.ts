import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

// Combine des classes Tailwind sans conflit (utilitaire standard de shadcn/ui)
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
