"use client";
import { ChevronDown } from "lucide-react";
import {
  Collapsible,
  CollapsibleTrigger,
  CollapsibleContent,
} from "./lightswind/collapsible";

interface FeatureItemProps {
  title: string;
  description: string;
}

function FeatureItem({ title, description }: FeatureItemProps) {
  return (
    <Collapsible className="feature">
      <CollapsibleTrigger asChild>
        <div
          className="feature-trigger"
          role="button"
          tabIndex={0}
          onKeyDown={(event) => {
            if (event.key === "Enter" || event.key === " ") {
              event.preventDefault();
              event.currentTarget.click();
            }
          }}
        >
          <div className="feature-row">
            <h3>{title}</h3>
            <ChevronDown
              className="feature-chevron"
              size={16}
              strokeWidth={2}
              aria-hidden="true"
            />
          </div>
          <CollapsibleContent className="feature-content-inner">
            <p>{description}</p>
          </CollapsibleContent>
        </div>
      </CollapsibleTrigger>
    </Collapsible>
  );
}

const FEATURES = [
  {
    title: "Short notes",
    description:
      "Bite-sized notes by body system, written for recall, not just recognition.",
  },
  {
    title: "Searchable glossary",
    description:
      "Find any term fast with full-text search across anatomy and terminology.",
  },
  {
    title: "Active recall quiz",
    description:
      "Test yourself on five anatomy terms and track your best score.",
  },
  {
    title: "Spaced review",
    description:
      "Flip the card, mark known or unknown, and watch your progress build.",
  },
  {
    title: "Progress dashboard",
    description:
      "Sessions, cards reviewed, quiz best, and accuracy over time.",
  },
  {
    title: "Download app",
    description: "Study offline with the mobile app, anywhere you learn.",
  },
];

export default function FeatureCollapsibles() {
  return (
    <div className="features-list">
      {FEATURES.map((feature) => (
        <FeatureItem key={feature.title} {...feature} />
      ))}
    </div>
  );
}