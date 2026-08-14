import React from 'react';

const LoadingSpinner = () => (
  <div className="spinner-overlay" aria-live="polite" aria-label="Analyzing content">
    <div className="spinner-ring" />
    <p className="spinner-label">
      Analyzing content
      <span className="spinner-dots">
        <span /><span /><span />
      </span>
    </p>
  </div>
);

export default LoadingSpinner;
