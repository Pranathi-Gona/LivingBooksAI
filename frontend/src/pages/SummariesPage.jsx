import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import {
  FileText,
  Sparkles,
  Copy,
  Check,
  Trash2,
  RefreshCw,
  BookOpen,
  Calendar,
  Layers,
  Search,
} from 'lucide-react';
import { aiAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import Modal from '../components/common/Modal';
import ConfirmDialog from '../components/common/ConfirmDialog';

export const SummariesPage = () => {
  const [searchParams] = useSearchParams();
  const initialBookId = searchParams.get('book_id');
  const actionOpen = searchParams.get('action') === 'generate';

  const [books, setBooks] = useState([]);
  const [summaries, setSummaries] = useState([]);
  const [activeSummary, setActiveSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [copied, setCopied] = useState(false);

  // Generate Modal state
  const [generateModalOpen, setGenerateModalOpen] = useState(actionOpen);
  const [selectedBookId, setSelectedBookId] = useState(initialBookId ? parseInt(initialBookId, 10) : null);
  const [summaryType, setSummaryType] = useState('full');
  const [chapterRange, setChapterRange] = useState('');
  const [generating, setGenerating] = useState(false);

  // Delete Dialog state
  const [deletingSummary, setDeletingSummary] = useState(null);

  const { showToast } = useToast();

  useEffect(() => {
    Promise.all([booksAPI.getBooks(), aiAPI.getSummaries()])
      .then(([booksRes, sumRes]) => {
        setBooks(booksRes.data.books);
        setSummaries(sumRes.data);
        if (sumRes.data.length > 0) {
          setActiveSummary(sumRes.data[0]);
        }
        if (!selectedBookId && booksRes.data.books.length > 0) {
          setSelectedBookId(booksRes.data.books[0].id);
        }
      })
      .catch((err) => console.error('Error loading summaries:', err))
      .finally(() => setLoading(false));
  }, []);

  const handleGenerate = async (e) => {
    e?.preventDefault();
    if (!selectedBookId) {
      showToast('Please select a book first.', 'error');
      return;
    }

    setGenerating(true);
    try {
      const res = await aiAPI.generateSummary({
        book_id: selectedBookId,
        summary_type: summaryType,
        chapter_or_page_range: chapterRange.trim() || undefined,
      });

      setSummaries((prev) => [res.data, ...prev]);
      setActiveSummary(res.data);
      setGenerateModalOpen(false);
      showToast('Summary generated and saved successfully!', 'success');
    } catch (err) {
      const msg = err.response?.data?.detail || 'Failed to generate summary.';
      showToast(msg, 'error');
    } finally {
      setGenerating(false);
    }
  };

  const handleCopy = () => {
    if (!activeSummary) return;
    navigator.clipboard.writeText(activeSummary.content);
    setCopied(true);
    showToast('Summary copied to clipboard!', 'info');
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDelete = async () => {
    if (!deletingSummary) return;
    try {
      await aiAPI.deleteSummary(deletingSummary.id);
      const remaining = summaries.filter((s) => s.id !== deletingSummary.id);
      setSummaries(remaining);
      if (activeSummary?.id === deletingSummary.id) {
        setActiveSummary(remaining[0] || null);
      }
      showToast('Summary deleted.', 'info');
      setDeletingSummary(null);
    } catch (err) {
      showToast('Failed to delete summary.', 'error');
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading your AI summaries..." />;
  }

  const summaryTypes = [
    { id: 'full', label: 'Complete Book Summary', desc: 'Holistic synthesis of key themes and conclusions' },
    { id: 'chapter', label: 'Chapter / Section Summary', desc: 'In-depth focus on a specific chapter or page range' },
    { id: 'bullets', label: 'Bullet Points & Key Notes', desc: 'Concise, high-yield bulleted takeaways' },
    { id: 'key_takeaways', label: 'Actionable Insights', desc: 'Top core lessons and application points' },
  ];

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem', height: 'calc(100vh - 120px)' }}>
      {/* Header bar */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>AI Book Summaries</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Generate structured syntheses, chapter breakdowns, and key takeaways from your books.
          </p>
        </div>

        <button className="btn btn-primary" onClick={() => setGenerateModalOpen(true)} disabled={books.length === 0}>
          <Sparkles size={16} />
          <span>Generate New Summary</span>
        </button>
      </div>

      {summaries.length === 0 ? (
        <EmptyState
          icon={FileText}
          title="No Summaries Saved Yet"
          description={
            books.length === 0
              ? 'Upload a book first before generating summaries.'
              : 'Select one of your books to generate your first AI chapter or book summary.'
          }
          action={
            books.length > 0 ? (
              <button className="btn btn-primary" onClick={() => setGenerateModalOpen(true)}>
                <Sparkles size={16} />
                <span>Generate Summary</span>
              </button>
            ) : (
              <Link to="/library" className="btn btn-primary">
                Go to Library & Upload
              </Link>
            )
          }
        />
      ) : (
        /* Two-Column Master/Detail Layout */
        <div style={{ display: 'flex', gap: '1.5rem', flex: 1, minHeight: 0 }}>
          {/* Left Column: Summary List */}
          <div
            className="card"
            style={{
              width: '320px',
              padding: '1rem',
              display: 'flex',
              flexDirection: 'column',
              gap: '0.6rem',
              overflowY: 'auto',
              flexShrink: 0,
            }}
          >
            <div style={{ fontSize: '0.85rem', fontWeight: 700, color: 'var(--text-secondary)', marginBottom: '0.25rem' }}>
              Saved Summaries ({summaries.length})
            </div>

            {summaries.map((s) => {
              const isSelected = activeSummary?.id === s.id;
              return (
                <div
                  key={s.id}
                  onClick={() => setActiveSummary(s)}
                  style={{
                    padding: '0.85rem',
                    borderRadius: 'var(--radius-md)',
                    border: `1px solid ${isSelected ? 'var(--accent)' : 'var(--border-color)'}`,
                    backgroundColor: isSelected ? 'var(--accent-light)' : 'var(--bg-app)',
                    cursor: 'pointer',
                    transition: 'all var(--transition-fast)',
                  }}
                >
                  <div style={{ fontSize: '0.9rem', fontWeight: 600, color: 'var(--text-main)', marginBottom: '0.2rem' }}>
                    {s.title}
                  </div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.4rem' }}>
                    {s.book_title}
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span className="badge badge-gray" style={{ fontSize: '0.675rem' }}>
                      {s.summary_type}
                    </span>
                    <span style={{ fontSize: '0.7rem', color: 'var(--text-muted)' }}>
                      {new Date(s.created_at).toLocaleDateString()}
                    </span>
                  </div>
                </div>
              );
            })}
          </div>

          {/* Right Column: Active Summary View */}
          {activeSummary ? (
            <div
              className="card"
              style={{
                flex: 1,
                display: 'flex',
                flexDirection: 'column',
                overflow: 'hidden',
                padding: '1.75rem',
              }}
            >
              {/* Header */}
              <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', marginBottom: '1.25rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '1rem' }}>
                <div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.4rem' }}>
                    <span className="badge badge-blue">{activeSummary.summary_type}</span>
                    <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                      Created on {new Date(activeSummary.created_at).toLocaleDateString()}
                    </span>
                  </div>
                  <h2 className="serif-heading" style={{ fontSize: '1.4rem', color: 'var(--text-main)' }}>
                    {activeSummary.title}
                  </h2>
                  <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
                    Book: <strong>{activeSummary.book_title}</strong>
                  </div>
                </div>

                <div style={{ display: 'flex', gap: '0.5rem' }}>
                  <button className="btn btn-secondary btn-sm" onClick={handleCopy}>
                    {copied ? <Check size={14} /> : <Copy size={14} />}
                    <span>{copied ? 'Copied' : 'Copy'}</span>
                  </button>
                  <button
                    className="btn btn-ghost btn-sm"
                    onClick={() => setDeletingSummary(activeSummary)}
                    style={{ color: 'var(--danger)' }}
                    title="Delete Summary"
                  >
                    <Trash2 size={16} />
                  </button>
                </div>
              </div>

              {/* Summary Markdown Content Area */}
              <div
                style={{
                  flex: 1,
                  overflowY: 'auto',
                  lineHeight: 1.8,
                  fontSize: '0.975rem',
                  color: 'var(--text-main)',
                  whiteSpace: 'pre-line',
                  paddingRight: '0.5rem',
                }}
              >
                {activeSummary.content}
              </div>
            </div>
          ) : (
            <div className="card" style={{ flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <p style={{ color: 'var(--text-muted)' }}>Select a summary to read.</p>
            </div>
          )}
        </div>
      )}

      {/* Generate Summary Modal */}
      {generateModalOpen && (
        <Modal
          isOpen={generateModalOpen}
          onClose={generating ? undefined : () => setGenerateModalOpen(false)}
          title="Generate AI Book Summary"
          maxWidth="600px"
          footer={
            <>
              <button
                className="btn btn-secondary"
                onClick={() => setGenerateModalOpen(false)}
                disabled={generating}
              >
                Cancel
              </button>
              <button
                className="btn btn-primary"
                onClick={handleGenerate}
                disabled={generating || !selectedBookId}
              >
                <Sparkles size={16} />
                <span>{generating ? 'Generating Summary...' : 'Generate Summary'}</span>
              </button>
            </>
          }
        >
          <form onSubmit={handleGenerate} style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Select Book from Library</label>
              <select
                className="input-select"
                value={selectedBookId || ''}
                onChange={(e) => setSelectedBookId(parseInt(e.target.value, 10))}
                required
              >
                {books.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.title} (by {b.author})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="form-label" style={{ marginBottom: '0.5rem', display: 'block' }}>Summary Type</label>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem' }}>
                {summaryTypes.map((t) => (
                  <div
                    key={t.id}
                    onClick={() => setSummaryType(t.id)}
                    style={{
                      padding: '0.85rem',
                      borderRadius: 'var(--radius-md)',
                      border: `1.5px solid ${summaryType === t.id ? 'var(--accent)' : 'var(--border-color)'}`,
                      backgroundColor: summaryType === t.id ? 'var(--accent-light)' : 'var(--bg-app)',
                      cursor: 'pointer',
                      transition: 'all var(--transition-fast)',
                    }}
                  >
                    <div style={{ fontSize: '0.875rem', fontWeight: 700, marginBottom: '0.2rem' }}>{t.label}</div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', lineHeight: 1.4 }}>{t.desc}</div>
                  </div>
                ))}
              </div>
            </div>

            {summaryType === 'chapter' && (
              <div className="form-group" style={{ marginBottom: 0 }}>
                <label className="form-label">Chapter or Page Range</label>
                <input
                  type="text"
                  className="input-text"
                  placeholder="e.g. Chapter 3, or pages 25-40"
                  value={chapterRange}
                  onChange={(e) => setChapterRange(e.target.value)}
                />
              </div>
            )}
          </form>
        </Modal>
      )}

      {/* Delete Summary Confirmation */}
      <ConfirmDialog
        isOpen={!!deletingSummary}
        onClose={() => setDeletingSummary(null)}
        onConfirm={handleDelete}
        title="Delete Summary"
        message={`Are you sure you want to delete "${deletingSummary?.title}"?`}
        confirmText="Delete"
        danger={true}
      />
    </div>
  );
};

export default SummariesPage;
