import { ChevronDown } from "lucide-react";

const features = [
  {
    title: "Short notes",
    description: "Read concise explanations by body system, with visual analogies and recall questions.",
  },
  {
    title: "Searchable glossary",
    description: "Find anatomy terms and review their definitions in one place.",
  },
  {
    title: "Active recall quiz",
    description: "Test yourself on five anatomy terms and track your best score.",
  },
  {
    title: "Spaced review",
    description: "Flip a card, mark what you know, and return to the terms that need practice.",
  },
  {
    title: "Progress dashboard",
    description: "Review quiz scores, cards reviewed, and accuracy over time.",
  },
  {
    title: "Download app",
    description: "Check the download page for available ways to study on your device.",
  },
];

export default function FeatureCollapsibles() {
  return (
    <div className="recall-features">
      {features.map(({ title, description }) => (
        <details
          key={title}
          className="recall-feature"
        >
          <summary className="recall-feature-summary">
            <span>{title}</span>
            <ChevronDown
              size={18}
              aria-hidden="true"
              className="recall-feature-chevron"
            />
          </summary>
          <p className="recall-feature-description">
            {description}
          </p>
        </details>
      ))}
    </div>
  );
}
