import React from 'react';

const ErrorMessage = ({ message, onDismiss }) => (
  <div className="error-container" role="alert">
    <span className="error-icon">⚠️</span>
    <div className="error-content">
      <p className="error-title">Moderation Error</p>
      <p className="error-text">{message}</p>
    </div>
    <button className="error-dismiss" onClick={onDismiss} aria-label="Dismiss error">✕</button>
  </div>
);

export default ErrorMessage;
