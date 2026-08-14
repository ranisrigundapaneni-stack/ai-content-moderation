import React from 'react';

const STATUS_META = {
  SAFE: {
    cssClass:    'result-safe',
    badgeClass:  'badge-safe',
    icon:        '✓',
    title:       'Safe Content',
    description: 'This content has been approved. No violations were detected.',
  },
  REVIEW: {
    cssClass:    'result-review',
    badgeClass:  'badge-review',
    icon:        '◎',
    title:       'Needs Review',
    description: 'This content is borderline and requires manual review before publication.',
  },
  UNSAFE: {
    cssClass:    'result-unsafe',
    badgeClass:  'badge-unsafe',
    icon:        '!',
    title:       'Unsafe Content',
    description: 'This content contains targeted negative sentiment or risky language.',
  },
  BLOCK: {
    cssClass:    'result-blocked',
    badgeClass:  'badge-blocked',
    icon:        '✕',
    title:       'Blocked',
    description: 'This content violates community guidelines and has been blocked.',
  },
  BLOCKED: {
    cssClass:    'result-blocked',
    badgeClass:  'badge-blocked',
    icon:        '✕',
    title:       'Blocked',
    description: 'This content violates community guidelines and has been blocked.',
  },
};

const FALLBACK = {
  cssClass:    'result-review',
  badgeClass:  'badge-neutral',
  icon:        '?',
  title:       'Unknown',
  description: 'Moderation result could not be parsed.',
};

const ResultBadge = ({ label, confidence }) => {
  if (!label) return null;

  const key  = label.toUpperCase();
  const meta = STATUS_META[key] || FALLBACK;
  const pct  = Math.round(Number(confidence || 0) * 100);

  return (
    <div className={`result-card ${meta.cssClass}`} role="status" aria-live="polite">
      <div className="result-top">
        <div className="result-icon-wrap">
          <span className="result-icon-inner">{meta.icon}</span>
        </div>
        <div className="result-text-group">
          <div className="result-status-label">
            <h3>{meta.title}</h3>
            <div className="result-status-chip">
              <span>{key}</span>
            </div>
          </div>
          <p className="result-desc">{meta.description}</p>
        </div>
      </div>

      <div className="confidence-block">
        <div className="confidence-header">
          <span>Confidence Score</span>
          <span className="confidence-pct">{pct}%</span>
        </div>
        <div className="conf-bar-track">
          <div className="conf-bar-fill" style={{ width: `${pct}%` }} />
        </div>
      </div>
    </div>
  );
};

export default ResultBadge;
