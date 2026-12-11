import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import {
  Search as SearchIcon,
  BookOpen,
  FileText,
  Edit3,
  Layers,
  Bookmark,
  ArrowRight,
} from 'lucide-react';
import { searchAPI } from '../services/api';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';

export const SearchPage = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const initialQuery = searchParams.get('q') || '';

  const [query, setQuery] = useState(initialQuery);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('all');

  const executeSearch = async (searchTerm) => {
    if (!searchTerm.trim()) {
      setResults([]);
      return;
    }

    setLoading(true);
    try {
      const res = await searchAPI.search(searchTerm.trim());
      setResults(res.data.results);
    } catch (err) {
      console.error('Search error:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (initialQuery) {
      executeSearch(initialQuery);
    }
  }, [initialQuery]);

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      setSearchParams({ q: query.trim() });
      executeSearch(query);
    }
  };

  const filteredResults =
    activeTab === 'all' ? results : results.filter((r) => r.type === activeTab);

  const getTargetLink = (item) => {
    if (item.type === 'book') return `/reader/${item.target_id}`;
    if (item.type === 'note') return `/notes`;
    if (item.type === 'summary') return `/summaries`;
    if (item.type === 'flashcard') return `/flashcards`;
    if (item.type === 'bookmark') return `/reader/${item.book_id}`;
    return '/dashboard';
  };

  const getIconForType = (type) => {
    switch (type) {
      case 'book':
        return <BookOpen size={16} style={{ color: '#2563eb' }} />;
      case 'summary':
        return <FileText size={16} style={{ color: '#10b981' }} />;
      case 'note':
        return <Edit3 size={16} style={{ color: '#ec4899' }} />;
      case 'flashcard':
        return <Layers size={16} style={{ color: '#8b5cf6' }} />;
      case 'bookmark':
        return <Bookmark size={16} style={{ color: '#f59e0b' }} />;
      default:
        return <SearchIcon size={16} />;
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem', maxWidth: '900px', margin: '0 auto', width: '100%' }}>
      {/* Title */}
      <div>
        <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Global Search</h1>
        <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
          Search across all your books, AI summaries, personal notes, flashcards, and bookmarks.
        </p>
      </div>

      {/* Search Input Box */}
      <form onSubmit={handleSearchSubmit} className="card" style={{ padding: '0.75rem 1rem', display: 'flex', gap: '0.75rem', alignItems: 'center' }}>
        <SearchIcon size={20} style={{ color: 'var(--text-muted)' }} />
        <input
          type="text"
          className="input-text"
          placeholder="Search by keywords, themes, ideas..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          style={{ border: 'none', boxShadow: 'none', padding: '0.5rem 0', fontSize: '1rem' }}
          autoFocus
        />
        <button type="submit" className="btn btn-primary" disabled={loading || !query.trim()}>
          {loading ? 'Searching...' : 'Search'}
        </button>
      </form>

      {/* Tabs */}
      {results.length > 0 && (
        <div style={{ display: 'flex', gap: '0.5rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem', flexWrap: 'wrap' }}>
          {['all', 'book', 'note', 'summary', 'flashcard', 'bookmark'].map((t) => (
            <button
              key={t}
              className={`btn btn-sm ${activeTab === t ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setActiveTab(t)}
              style={{ textTransform: 'capitalize' }}
            >
              {t === 'all' ? `All Results (${results.length})` : `${t}s (${results.filter((r) => r.type === t).length})`}
            </button>
          ))}
        </div>
      )}

      {/* Results List */}
      {loading ? (
        <LoadingSpinner message="Searching your personal library..." />
      ) : results.length === 0 ? (
        query ? (
          <EmptyState
            icon={SearchIcon}
            title="No Results Found"
            description={`No content in your library, notes, or summaries matched "${query}".`}
          />
        ) : (
          <div style={{ textAlign: 'center', padding: '3rem 0', color: 'var(--text-muted)' }}>
            Enter a keyword above to search through your entire knowledge base.
          </div>
        )
      ) : filteredResults.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '2rem 0', color: 'var(--text-muted)' }}>
          No {activeTab}s matched this search.
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          {filteredResults.map((item, idx) => (
            <Link
              key={idx}
              to={getTargetLink(item)}
              className="card"
              style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                padding: '1.25rem',
                textDecoration: 'none',
                color: 'inherit',
                transition: 'all var(--transition-fast)',
              }}
            >
              <div style={{ display: 'flex', alignItems: 'flex-start', gap: '1rem', overflow: 'hidden' }}>
                <div style={{ marginTop: 2 }}>{getIconForType(item.type)}</div>
                <div style={{ overflow: 'hidden' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.2rem' }}>
                    <span className="badge badge-gray" style={{ textTransform: 'uppercase', fontSize: '0.65rem' }}>
                      {item.type}
                    </span>
                    <h3 style={{ fontSize: '1rem', fontWeight: 700, margin: 0 }}>{item.title}</h3>
                  </div>
                  <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', lineHeight: 1.5 }}>
                    {item.snippet}
                  </p>
                </div>
              </div>

              <ArrowRight size={18} style={{ color: 'var(--text-muted)', flexShrink: 0, marginLeft: '1rem' }} />
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};

export default SearchPage;
