import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  Bookmark,
  BookOpen,
  Trash2,
  ExternalLink,
  Calendar,
} from 'lucide-react';
import { bookmarksAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import ConfirmDialog from '../components/common/ConfirmDialog';

export const BookmarksPage = () => {
  const [bookmarks, setBookmarks] = useState([]);
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedBookFilter, setSelectedBookFilter] = useState('');
  const [deletingBookmark, setDeletingBookmark] = useState(null);

  const { showToast } = useToast();

  const fetchBookmarks = async () => {
    try {
      const res = await bookmarksAPI.listBookmarks(selectedBookFilter || undefined);
      setBookmarks(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    Promise.all([bookmarksAPI.listBookmarks(), booksAPI.getBooks()])
      .then(([bmRes, bRes]) => {
        setBookmarks(bmRes.data);
        setBooks(bRes.data.books);
      })
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    fetchBookmarks();
  }, [selectedBookFilter]);

  const handleDeleteBookmark = async () => {
    if (!deletingBookmark) return;
    try {
      await bookmarksAPI.deleteBookmark(deletingBookmark.id);
      setBookmarks((prev) => prev.filter((b) => b.id !== deletingBookmark.id));
      setDeletingBookmark(null);
      showToast('Bookmark removed.', 'info');
    } catch (err) {
      showToast('Failed to delete bookmark.', 'error');
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading your bookmarks..." />;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem' }}>
      {/* Top Header */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Saved Bookmarks</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Jump directly to your marked pages, key quotes, and important sections.
          </p>
        </div>

        <select
          className="input-select"
          style={{ width: 'auto', minWidth: '200px' }}
          value={selectedBookFilter}
          onChange={(e) => setSelectedBookFilter(e.target.value)}
        >
          <option value="">All Books</option>
          {books.map((b) => (
            <option key={b.id} value={b.id}>
              {b.title}
            </option>
          ))}
        </select>
      </div>

      {bookmarks.length === 0 ? (
        <EmptyState
          icon={Bookmark}
          title="No Bookmarks Found"
          description={
            selectedBookFilter
              ? 'No bookmarks recorded for the selected book.'
              : 'Save bookmarks and passages while reading to easily reference them here.'
          }
          action={
            <Link to="/library" className="btn btn-primary">
              Open a Book to Bookmark
            </Link>
          }
        />
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '1.25rem' }}>
          {bookmarks.map((bm) => (
            <div
              key={bm.id}
              className="card"
              style={{
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                padding: '1.25rem',
              }}
            >
              <div>
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span className="badge badge-blue">Page {bm.page_number}</span>
                  <button
                    className="btn-ghost"
                    onClick={() => setDeletingBookmark(bm)}
                    title="Delete Bookmark"
                    style={{ color: 'var(--danger)' }}
                  >
                    <Trash2 size={15} />
                  </button>
                </div>

                <h3 style={{ fontSize: '1.05rem', fontWeight: 700, marginBottom: '0.35rem' }}>
                  {bm.title}
                </h3>

                <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginBottom: '0.75rem' }}>
                  Book: <strong>{bm.book_title || 'Unknown Book'}</strong>
                </div>

                {bm.selected_text && (
                  <div
                    style={{
                      padding: '0.65rem 0.85rem',
                      backgroundColor: 'var(--bg-app)',
                      border: '1px solid var(--border-color)',
                      borderRadius: 'var(--radius-md)',
                      fontSize: '0.85rem',
                      fontStyle: 'italic',
                      lineHeight: 1.5,
                      marginBottom: '0.75rem',
                      color: 'var(--text-secondary)',
                    }}
                  >
                    &ldquo;{bm.selected_text}&rdquo;
                  </div>
                )}

                {bm.description && (
                  <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', marginBottom: '1rem' }}>
                    {bm.description}
                  </p>
                )}
              </div>

              <div style={{ borderTop: '1px solid var(--border-color)', paddingTop: '0.85rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                  {new Date(bm.created_at).toLocaleDateString()}
                </span>
                <Link
                  to={`/reader/${bm.book_id}`}
                  className="btn btn-primary btn-sm"
                  style={{ gap: '0.35rem' }}
                >
                  <span>Open in Reader</span>
                  <ExternalLink size={13} />
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Delete Confirmation */}
      <ConfirmDialog
        isOpen={!!deletingBookmark}
        onClose={() => setDeletingBookmark(null)}
        onConfirm={handleDeleteBookmark}
        title="Remove Bookmark"
        message={`Remove bookmark on Page ${deletingBookmark?.page_number}?`}
        confirmText="Remove"
        danger={true}
      />
    </div>
  );
};

export default BookmarksPage;
