import React, { useEffect, useState } from 'react';
import { classifyPost, fetchHealth, fetchHistory } from './api/moderation';
import PostInput from './components/PostInput';
import ResultBadge from './components/ResultBadge';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import HistoryLog from './components/HistoryLog';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('moderate');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [backendStatus, setBackendStatus] = useState({
    state: 'checking',
    mode: '',
    lastError: null,
  });
  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [historyError, setHistoryError] = useState(null);

  const refreshBackendStatus = async () => {
    try {
      const health = await fetchHealth();
      setBackendStatus({
        state: 'connected',
        mode: health.moderationMode || '',
        lastError: health.geminiLastError || null,
      });
    } catch {
      setBackendStatus({ state: 'offline', mode: '', lastError: null });
    }
  };

  useEffect(() => { refreshBackendStatus(); }, []);

  const loadHistory = async () => {
    setHistoryLoading(true);
    setHistoryError(null);
    try {
      const data = await fetchHistory();
      const sorted = [...data].sort((a, b) => b.id - a.id);
      setHistory(sorted);
    } catch (e) {
      setHistoryError(e.response?.data?.detail || e.message || 'Failed to load history');
    } finally {
      setHistoryLoading(false);
    }
  };

  useEffect(() => {
    if (activeTab === 'history') loadHistory();
  }, [activeTab]);

  const handleSubmit = async (text) => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await classifyPost(text);
      setResult(data);
      setHistory((prev) => [data, ...prev]);
      await refreshBackendStatus();
    } catch (e) {
      setBackendStatus((prev) => ({ ...prev, state: 'offline' }));
      setError(e.response?.data?.detail || e.message || 'Submission failed');
    } finally {
      setLoading(false);
    }
  };

  const statusLabel = (() => {
    if (backendStatus.state === 'offline') return 'Backend offline';
    if (backendStatus.state === 'checking') return 'Checking…';
    if (backendStatus.mode === 'local-fallback' && backendStatus.lastError === 'quota_exceeded')
      return 'Gemini quota exceeded — fallback active';
    if (backendStatus.mode === 'local-fallback') return 'Local fallback active';
    return 'Gemini AI connected';
  })();

  return (
    <div className="app-shell">
      <div className="app-inner">

        {/* Header */}
        <header className="header">
          <div className="header-badge">GuardAI Moderation</div>
          <h1 className="title-gradient">GuardAI</h1>
          <p className="subtitle">
            Real-time AI-powered content moderation — detect threats, harassment, and unsafe content instantly.
          </p>
          <div className={`status-pill status-${backendStatus.state}`}>{statusLabel}</div>
        </header>

        {/* Tabs */}
        <nav className="tabs">
          <button
            id="tab-moderate"
            className={`tab-btn ${activeTab === 'moderate' ? 'active' : ''}`}
            onClick={() => setActiveTab('moderate')}
          >
            ✦ Moderate Post
          </button>
          <button
            id="tab-history"
            className={`tab-btn ${activeTab === 'history' ? 'active' : ''}`}
            onClick={() => setActiveTab('history')}
          >
            ⊟ Moderation History
          </button>
        </nav>

        {/* Main Content */}
        <main>
          {activeTab === 'moderate' ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
              <div className="card">
                <PostInput onSubmit={handleSubmit} loading={loading} />
              </div>
              {loading && <LoadingSpinner />}
              {error && <ErrorMessage message={error} onDismiss={() => setError(null)} />}
              {result && !loading && (
                <ResultBadge label={result.label} confidence={result.confidence} />
              )}
            </div>
          ) : (
            <div className="card">
              <HistoryLog
                history={history}
                loading={historyLoading}
                error={historyError}
                onRefresh={loadHistory}
              />
            </div>
          )}
        </main>

        {/* Footer */}
        <footer className="footer">
          <p>GuardAI Content Moderation Platform &copy; 2026 &mdash; Built with FastAPI &amp; React.</p>
        </footer>

      </div>
    </div>
  );
}

export default App;
