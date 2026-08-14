import React, { useState } from 'react';

const PostInput = ({ onSubmit, loading }) => {
  const [text, setText] = useState('');
  const maxLength = 500;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (text.trim() && text.length <= maxLength && !loading) {
      onSubmit(text);
    }
  };

  const isOverLimit = text.length > maxLength;
  const isDisabled  = !text.trim() || isOverLimit || loading;
  const progress    = Math.min((text.length / maxLength) * 100, 100);
  const miniBarClass = isOverLimit ? 'error' : progress > 85 ? 'warn' : '';

  return (
    <form className="input-form" onSubmit={handleSubmit} noValidate>
      <div className={`textarea-wrapper ${isOverLimit ? 'textarea-error-state' : ''}`}>
        <textarea
          id="post-content"
          className="input-textarea"
          placeholder="Type or paste content here for AI moderation…"
          value={text}
          onChange={(e) => setText(e.target.value)}
          disabled={loading}
          rows={5}
          aria-label="Post content to moderate"
        />
        <div className="textarea-footer">
          <div className="char-counter-row">
            <div className="mini-bar-track">
              <div
                className={`mini-bar-fill ${miniBarClass}`}
                style={{ width: `${progress}%` }}
              />
            </div>
            <span className={`char-count ${isOverLimit ? 'over' : ''}`}>
              {text.length} / {maxLength}
            </span>
          </div>
          {text && (
            <button
              type="button"
              className="clear-btn"
              onClick={() => setText('')}
              disabled={loading}
            >
              Clear
            </button>
          )}
        </div>
      </div>

      <button
        id="submit-moderation"
        type="submit"
        className="submit-btn"
        disabled={isDisabled}
      >
        {loading ? (
          <>Processing…</>
        ) : (
          <>
            <span>▶</span> Run Moderation Analysis
          </>
        )}
      </button>
    </form>
  );
};

export default PostInput;
