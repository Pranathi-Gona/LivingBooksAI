import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Menu, Search, Upload, Sparkles } from 'lucide-react';
import { aiAPI } from '../../services/api';

export const Header = ({ onToggleSidebar, onOpenUpload }) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [aiStatus, setAiStatus] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    aiAPI.getStatus()
      .then((res) => setAiStatus(res.data))
      .catch(() => setAiStatus({ configured: false, message: 'AI Status Unavailable' }));
  }, []);

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery.trim())}`);
    }
  };

  return (
    <header className="app-header">
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
        <button
          className="btn-ghost"
          onClick={onToggleSidebar}
          style={{ padding: '0.4rem', borderRadius: '6px' }}
          aria-label="Toggle Navigation"
        >
          <Menu size={22} />
        </button>

        {/* Global Search Bar in Header */}
        <form onSubmit={handleSearchSubmit} style={{ display: 'flex', alignItems: 'center', position: 'relative' }}>
          <Search size={16} style={{ position: 'absolute', left: 10, color: 'var(--text-muted)' }} />
          <input
            type="text"
            placeholder="Search books, notes, summaries..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            style={{
              padding: '0.45rem 0.85rem 0.45rem 2rem',
              fontSize: '0.85rem',
              borderRadius: 'var(--radius-full)',
              border: '1px solid var(--border-color)',
              background: 'var(--bg-app)',
              color: 'var(--text-main)',
              width: '240px',
              outline: 'none',
            }}
          />
        </form>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '0.85rem' }}>
        {/* AI Status Badge */}
        {aiStatus && (
          <div
            className={`badge ${aiStatus.configured ? 'badge-green' : 'badge-amber'}`}
            title={aiStatus.message}
            style={{ fontSize: '0.725rem' }}
          >
            <Sparkles size={12} />
            <span>{aiStatus.configured ? 'AI Ready' : 'AI Offline Mode'}</span>
          </div>
        )}

        {/* Quick Upload Action */}
        <button className="btn btn-primary btn-sm" onClick={onOpenUpload}>
          <Upload size={14} />
          <span>Upload PDF</span>
        </button>
      </div>
    </header>
  );
};

export default Header;
