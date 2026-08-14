import React from 'react';

const STATUS_BADGE = {
  SAFE:    { cls: 'badge-safe',    label: 'SAFE'    },
  REVIEW:  { cls: 'badge-review',  label: 'REVIEW'  },
  UNSAFE:  { cls: 'badge-unsafe',  label: 'UNSAFE'  },
  BLOCK:   { cls: 'badge-blocked', label: 'BLOCKED' },
  BLOCKED: { cls: 'badge-blocked', label: 'BLOCKED' },
};

const CONF_COLOR = {
  SAFE:    '#10b981',
  REVIEW:  '#f59e0b',
  UNSAFE:  '#f97316',
  BLOCK:   '#ef4444',
  BLOCKED: '#ef4444',
};

const HistoryLog = ({ history, loading, error, onRefresh }) => {
  const normalize = (lbl) => (lbl || '').toUpperCase();

  const formatTime = (iso) => {
    try {
      return new Date(iso).toLocaleString(undefined, {
        month: 'short', day: 'numeric',
        hour: '2-digit', minute: '2-digit',
      });
    } catch { return iso; }
  };

  return (
    <div className="history-container">

      {/* Top bar */}
      <div className="history-top-bar">
        <h2>Moderation History</h2>
        <button
          id="refresh-history"
          className="refresh-btn"
          onClick={onRefresh}
          disabled={loading}
          aria-label="Refresh history"
        >
          {loading ? '↻ Refreshing…' : '↻ Refresh'}
        </button>
      </div>

      {/* Error */}
      {error && (
        <div className="history-error-bar" role="alert">
          ⚠ Failed to load history: {error}
        </div>
      )}

      {/* Loading / Empty states */}
      {loading && history.length === 0 && (
        <div className="history-state">
          <div className="history-state-icon">⏳</div>
          <p>Retrieving records…</p>
        </div>
      )}

      {!loading && history.length === 0 && !error && (
        <div className="history-state">
          <div className="history-state-icon">📭</div>
          <p>No posts moderated yet.</p>
          <p style={{ fontSize: '12px', color: 'var(--text-muted)' }}>
            Submit a post from the Moderate tab to see results here.
          </p>
        </div>
      )}

      {/* Table */}
      {history.length > 0 && (
        <div className="history-table-wrap">
          <table className="history-table" aria-label="Moderation history">
            <thead>
              <tr>
                <th>#</th>
                <th>Status</th>
                <th>Confidence</th>
                <th>Content</th>
                <th>Time</th>
              </tr>
            </thead>
            <tbody>
              {history.map((item, idx) => {
                const key  = normalize(item.label);
                const meta = STATUS_BADGE[key] || { cls: 'badge-neutral', label: key || '?' };
                const pct  = Math.round(Number(item.confidence || 0) * 100);
                const barColor = CONF_COLOR[key] || '#64748b';

                return (
                  <tr key={item.id}>
                    <td style={{ color: 'var(--text-muted)', fontFamily: 'var(--font-mono)', fontSize: '12px' }}>
                      #{item.id}
                    </td>
                    <td>
                      <span className={`status-badge ${meta.cls}`}>{meta.label}</span>
                    </td>
                    <td>
                      <div className="conf-cell">
                        <span className="conf-cell-pct">{pct}%</span>
                        <div className="conf-cell-bar">
                          <div
                            className="conf-cell-fill"
                            style={{ width: `${pct}%`, background: barColor }}
                          />
                        </div>
                      </div>
                    </td>
                    <td>
                      <div className="content-cell" title={item.content}>
                        {item.content}
                      </div>
                    </td>
                    <td>
                      <span className="time-cell">{formatTime(item.timestamp)}</span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default HistoryLog;
