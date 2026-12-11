import React, { useState, useEffect, useCallback } from 'react';
import { Link, useOutletContext } from 'react-router-dom';
import {
  BookOpen,
  Search,
  Filter,
  Upload,
  Star,
  MoreVertical,
  Edit2,
  Trash2,
  MessageSquare,
  FileText,
  HelpCircle,
  Eye,
  CheckCircle,
  Clock,
} from 'lucide-react';
import { booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import ConfirmDialog from '../components/common/ConfirmDialog';
import Modal from '../components/common/Modal';

export const LibraryPage = () => {
  const { onOpenUpload } = useOutletContext() || {};
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('');
  const [sortBy, setSortBy] = useState('last_opened');
  const [sortOrder, setSortOrder] = useState('desc');
  const [favoriteOnly, setFavoriteOnly] = useState(false);

  // Modals state
  const [editingBook, setEditingBook] = useState(null);
  const [deletingBook, setDeletingBook] = useState(null);
  const [deleteLoading, setDeleteLoading] = useState(false);
  const [editFormData, setEditFormData] = useState({ title: '', author: '', category: '', tags: '', reading_status: 'not_started' });

  const { showToast } = useToast();

  const fetchBooks = useCallback(async () => {
    setLoading(true);
    try {
      const res = await booksAPI.getBooks({
        search: search || undefined,
        status: statusFilter || undefined,
        category: categoryFilter || undefined,
        favorite: favoriteOnly ? true : undefined,
        sort_by: sortBy,
        sort_order: sortOrder,
      });
      setBooks(res.data.books);
    } catch (err) {
      console.error('Error fetching books:', err);
      showToast('Failed to load books.', 'error');
    } finally {
      setLoading(false);
    }
  }, [search, statusFilter, categoryFilter, favoriteOnly, sortBy, sortOrder, showToast]);

  useEffect(() => {
    fetchBooks();
    const handleUploaded = () => fetchBooks();
    window.addEventListener('livingbooks:book_uploaded', handleUploaded);
    return () => window.removeEventListener('livingbooks:book_uploaded', handleUploaded);
  }, [fetchBooks]);

  const handleToggleFavorite = async (e, bookId) => {
    e.stopPropagation();
    try {
      const res = await booksAPI.toggleFavorite(bookId);
      setBooks((prev) =>
        prev.map((b) => (b.id === bookId ? { ...b, is_favorite: res.data.is_favorite } : b))
      );
      showToast(res.data.is_favorite ? 'Added to favorites' : 'Removed from favorites', 'info');
    } catch (err) {
      showToast('Could not update favorite status.', 'error');
    }
  };

  const handleOpenEdit = (book) => {
    setEditingBook(book);
    setEditFormData({
      title: book.title,
      author: book.author || '',
      category: book.category || 'General',
      tags: book.tags || '',
      reading_status: book.reading_status || 'not_started',
    });
  };

  const handleSaveEdit = async (e) => {
    e.preventDefault();
    if (!editingBook) return;

    try {
      const res = await booksAPI.updateBook(editingBook.id, editFormData);
      setBooks((prev) => prev.map((b) => (b.id === editingBook.id ? res.data : b)));
      showToast('Book details updated!', 'success');
      setEditingBook(null);
    } catch (err) {
      showToast('Failed to update book details.', 'error');
    }
  };

  const handleDeleteBook = async () => {
    if (!deletingBook) return;
    setDeleteLoading(true);
    try {
      await booksAPI.deleteBook(deletingBook.id);
      setBooks((prev) => prev.filter((b) => b.id !== deletingBook.id));
      showToast(`"${deletingBook.title}" deleted from library.`, 'info');
      setDeletingBook(null);
    } catch (err) {
      showToast('Failed to delete book.', 'error');
    } finally {
      setDeleteLoading(false);
    }
  };

  // Distinct categories from user's books for the filter
  const categories = Array.from(new Set(books.map((b) => b.category).filter(Boolean)));

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem' }}>
      {/* Page Title & Actions */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>My Book Library</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Manage, organize, read, and generate interactive learning materials from your eBooks.
          </p>
        </div>

        <button className="btn btn-primary" onClick={onOpenUpload}>
          <Upload size={16} />
          <span>Upload PDF Book</span>
        </button>
      </div>

      {/* Filter and Search Bar */}
      <div
        className="card"
        style={{
          display: 'flex',
          flexWrap: 'wrap',
          gap: '1rem',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '1rem 1.25rem',
        }}
      >
        {/* Search */}
        <div style={{ position: 'relative', flex: 1, minWidth: '220px' }}>
          <Search size={16} style={{ position: 'absolute', left: 10, top: 11, color: 'var(--text-muted)' }} />
          <input
            type="text"
            className="input-text"
            placeholder="Search by title, author, or tag..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            style={{ paddingLeft: '2.2rem' }}
          />
        </div>

        {/* Filters */}
        <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <select
            className="input-select"
            style={{ width: 'auto' }}
            value={statusFilter}
            onChange={(e) => setStatusFilter(e.target.value)}
          >
            <option value="">All Statuses</option>
            <option value="reading">Currently Reading</option>
            <option value="completed">Completed</option>
            <option value="not_started">Not Started</option>
          </select>

          {categories.length > 0 && (
            <select
              className="input-select"
              style={{ width: 'auto' }}
              value={categoryFilter}
              onChange={(e) => setCategoryFilter(e.target.value)}
            >
              <option value="">All Categories</option>
              {categories.map((c) => (
                <option key={c} value={c}>{c}</option>
              ))}
            </select>
          )}

          <select
            className="input-select"
            style={{ width: 'auto' }}
            value={`${sortBy}-${sortOrder}`}
            onChange={(e) => {
              const [sb, so] = e.target.value.split('-');
              setSortBy(sb);
              setSortOrder(so);
            }}
          >
            <option value="last_opened-desc">Recently Opened</option>
            <option value="created_at-desc">Newest Uploads</option>
            <option value="title-asc">Title (A-Z)</option>
            <option value="title-desc">Title (Z-A)</option>
          </select>

          <button
            className={`btn btn-sm ${favoriteOnly ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setFavoriteOnly((prev) => !prev)}
            title="Filter Favorites Only"
          >
            <Star size={14} fill={favoriteOnly ? '#fff' : 'none'} />
            <span>Favorites</span>
          </button>
        </div>
      </div>

      {/* Book Grid */}
      {loading ? (
        <LoadingSpinner message="Loading your eBook collection..." />
      ) : books.length === 0 ? (
        <EmptyState
          title={search || statusFilter ? 'No matching books found' : 'Your Library is Empty'}
          description={
            search || statusFilter
              ? 'Try modifying your search keywords or clear your active filters.'
              : 'Upload a PDF textbook or eBook to begin your learning experience.'
          }
          action={
            <button className="btn btn-primary" onClick={onOpenUpload}>
              <Upload size={16} />
              <span>Upload Book</span>
            </button>
          }
        />
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(290px, 1fr))', gap: '1.5rem' }}>
          {books.map((book) => {
            const statusBadgeClass =
              book.reading_status === 'completed'
                ? 'badge-green'
                : book.reading_status === 'reading'
                ? 'badge-blue'
                : 'badge-gray';

            const statusLabel =
              book.reading_status === 'completed'
                ? 'Completed'
                : book.reading_status === 'reading'
                ? 'Reading'
                : 'Not Started';

            return (
              <div
                key={book.id}
                className="card"
                style={{
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between',
                  padding: '1.25rem',
                }}
              >
                <div>
                  {/* Card Header: Cover & Meta */}
                  <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start', marginBottom: '1rem' }}>
                    {/* Cover Thumbnail / Placeholder */}
                    <div
                      style={{
                        width: 72,
                        height: 98,
                        backgroundColor: '#f1f5f9',
                        borderRadius: '6px',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        overflow: 'hidden',
                        flexShrink: 0,
                        border: '1px solid var(--border-color)',
                        boxShadow: 'var(--shadow-sm)',
                        position: 'relative',
                      }}
                    >
                      {book.cover_image_path ? (
                        <img
                          src={`/api/reader/books/${book.id}/cover`}
                          alt={book.title}
                          style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                        />
                      ) : (
                        <div style={{ textAlign: 'center', padding: '0.2rem' }}>
                          <BookOpen size={24} style={{ color: 'var(--text-muted)', margin: '0 auto 0.2rem' }} />
                          <span style={{ fontSize: '0.65rem', color: 'var(--text-muted)', display: 'block' }}>PDF</span>
                        </div>
                      )}
                    </div>

                    {/* Book Titles */}
                    <div style={{ flex: 1, minWidth: 0 }}>
                      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '0.25rem' }}>
                        <span className={`badge ${statusBadgeClass}`} style={{ fontSize: '0.675rem' }}>
                          {statusLabel}
                        </span>
                        <button
                          onClick={(e) => handleToggleFavorite(e, book.id)}
                          style={{ color: book.is_favorite ? '#f59e0b' : 'var(--text-muted)' }}
                          title={book.is_favorite ? 'Remove Favorite' : 'Mark as Favorite'}
                        >
                          <Star size={18} fill={book.is_favorite ? '#f59e0b' : 'none'} />
                        </button>
                      </div>

                      <h3
                        style={{
                          fontSize: '1rem',
                          fontWeight: 700,
                          lineHeight: 1.3,
                          marginBottom: '0.25rem',
                          display: '-webkit-box',
                          WebkitLineClamp: 2,
                          WebkitBoxOrient: 'vertical',
                          overflow: 'hidden',
                        }}
                      >
                        {book.title}
                      </h3>
                      <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginBottom: '0.4rem' }}>
                        {book.author}
                      </div>
                      <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>
                        {book.total_pages} pages &bull; {book.category}
                      </div>
                    </div>
                  </div>

                  {/* Progress Bar */}
                  <div style={{ marginBottom: '1rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.3rem' }}>
                      <span>Page {book.current_page} of {book.total_pages}</span>
                      <span>{Math.round(book.progress_percentage)}%</span>
                    </div>
                    <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-app)', borderRadius: 999, overflow: 'hidden' }}>
                      <div
                        style={{
                          height: '100%',
                          width: `${Math.min(100, Math.max(0, book.progress_percentage))}%`,
                          backgroundColor: book.progress_percentage >= 100 ? 'var(--success)' : 'var(--accent)',
                        }}
                      />
                    </div>
                  </div>
                </div>

                {/* Card Actions */}
                <div style={{ borderTop: '1px solid var(--border-color)', paddingTop: '0.85rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                  <Link to={`/reader/${book.id}`} className="btn btn-primary btn-sm" style={{ flex: 1, marginRight: '0.5rem' }}>
                    <Eye size={14} />
                    <span>Read Book</span>
                  </Link>

                  <div style={{ display: 'flex', gap: '0.3rem' }}>
                    <Link
                      to={`/chat?book_id=${book.id}`}
                      className="btn btn-secondary btn-sm"
                      title="Ask questions about this book"
                    >
                      <MessageSquare size={14} />
                    </Link>
                    <button
                      className="btn btn-secondary btn-sm"
                      onClick={() => handleOpenEdit(book)}
                      title="Edit Metadata"
                    >
                      <Edit2 size={14} />
                    </button>
                    <button
                      className="btn btn-ghost btn-sm"
                      onClick={() => setDeletingBook(book)}
                      title="Delete Book"
                      style={{ color: 'var(--danger)' }}
                    >
                      <Trash2 size={14} />
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Edit Book Metadata Modal */}
      {editingBook && (
        <Modal
          isOpen={!!editingBook}
          onClose={() => setEditingBook(null)}
          title="Edit Book Details"
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setEditingBook(null)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleSaveEdit}>
                Save Changes
              </button>
            </>
          }
        >
          <form onSubmit={handleSaveEdit}>
            <div className="form-group">
              <label className="form-label">Book Title</label>
              <input
                type="text"
                className="input-text"
                value={editFormData.title}
                onChange={(e) => setEditFormData({ ...editFormData, title: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label className="form-label">Author</label>
              <input
                type="text"
                className="input-text"
                value={editFormData.author}
                onChange={(e) => setEditFormData({ ...editFormData, author: e.target.value })}
              />
            </div>

            <div className="form-group">
              <label className="form-label">Category</label>
              <input
                type="text"
                className="input-text"
                value={editFormData.category}
                onChange={(e) => setEditFormData({ ...editFormData, category: e.target.value })}
                placeholder="e.g. Computer Science, History, Philosophy"
              />
            </div>

            <div className="form-group">
              <label className="form-label">Tags (comma-separated)</label>
              <input
                type="text"
                className="input-text"
                value={editFormData.tags}
                onChange={(e) => setEditFormData({ ...editFormData, tags: e.target.value })}
                placeholder="e.g. AI, Study, Exam"
              />
            </div>

            <div className="form-group">
              <label className="form-label">Reading Status</label>
              <select
                className="input-select"
                value={editFormData.reading_status}
                onChange={(e) => setEditFormData({ ...editFormData, reading_status: e.target.value })}
              >
                <option value="not_started">Not Started</option>
                <option value="reading">Currently Reading</option>
                <option value="completed">Completed</option>
              </select>
            </div>
          </form>
        </Modal>
      )}

      {/* Delete Book Confirmation */}
      <ConfirmDialog
        isOpen={!!deletingBook}
        onClose={() => setDeletingBook(null)}
        onConfirm={handleDeleteBook}
        title="Delete Book"
        message={`Are you sure you want to permanently delete "${deletingBook?.title}"? All associated document text, chunks, and notes will be removed.`}
        confirmText="Delete Book"
        danger={true}
        loading={deleteLoading}
      />
    </div>
  );
};

export default LibraryPage;
