import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  Edit3,
  PlusCircle,
  Search,
  BookOpen,
  Trash2,
  Edit2,
  Copy,
  Check,
  Calendar,
} from 'lucide-react';
import { notesAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import Modal from '../components/common/Modal';
import ConfirmDialog from '../components/common/ConfirmDialog';

const NOTE_COLORS = {
  yellow: { bg: '#fefce8', border: '#fef08a', text: '#713f12' },
  blue: { bg: '#eff6ff', border: '#bfdbfe', text: '#1e3a8a' },
  green: { bg: '#f0fdf4', border: '#bbf7d0', text: '#14532d' },
  purple: { bg: '#faf5ff', border: '#e9d5ff', text: '#581c87' },
  pink: { bg: '#fdf2f8', border: '#fbcfe8', text: '#831843' },
};

export const NotesPage = () => {
  const [notes, setNotes] = useState([]);
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [selectedBookFilter, setSelectedBookFilter] = useState('');

  // Modals
  const [createModalOpen, setCreateModalOpen] = useState(false);
  const [editingNote, setEditingNote] = useState(null);
  const [deletingNote, setDeletingNote] = useState(null);

  const [formData, setFormData] = useState({ title: '', content: '', color: 'yellow', book_id: '', page_number: '' });
  const [copiedId, setCopiedId] = useState(null);

  const { showToast } = useToast();

  const fetchNotes = async () => {
    try {
      const res = await notesAPI.listNotes({
        book_id: selectedBookFilter || undefined,
        search: search.trim() || undefined,
      });
      setNotes(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    Promise.all([notesAPI.listNotes(), booksAPI.getBooks()])
      .then(([nRes, bRes]) => {
        setNotes(nRes.data);
        setBooks(bRes.data.books);
      })
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    fetchNotes();
  }, [selectedBookFilter, search]);

  const handleCreateSubmit = async (e) => {
    e.preventDefault();
    if (!formData.title.trim() || !formData.content.trim()) return;

    try {
      const res = await notesAPI.createNote({
        title: formData.title.trim(),
        content: formData.content.trim(),
        color: formData.color,
        book_id: formData.book_id ? parseInt(formData.book_id, 10) : undefined,
        page_number: formData.page_number ? parseInt(formData.page_number, 10) : undefined,
      });
      setNotes((prev) => [res.data, ...prev]);
      setCreateModalOpen(false);
      setFormData({ title: '', content: '', color: 'yellow', book_id: '', page_number: '' });
      showToast('Note created successfully!', 'success');
    } catch (err) {
      showToast('Failed to create note.', 'error');
    }
  };

  const handleEditSubmit = async (e) => {
    e.preventDefault();
    if (!editingNote) return;

    try {
      const res = await notesAPI.updateNote(editingNote.id, {
        title: editingNote.title,
        content: editingNote.content,
        color: editingNote.color,
        page_number: editingNote.page_number ? parseInt(editingNote.page_number, 10) : undefined,
      });
      setNotes((prev) => prev.map((n) => (n.id === editingNote.id ? res.data : n)));
      setEditingNote(null);
      showToast('Note updated!', 'success');
    } catch (err) {
      showToast('Failed to update note.', 'error');
    }
  };

  const handleDeleteSubmit = async () => {
    if (!deletingNote) return;
    try {
      await notesAPI.deleteNote(deletingNote.id);
      setNotes((prev) => prev.filter((n) => n.id !== deletingNote.id));
      setDeletingNote(null);
      showToast('Note deleted.', 'info');
    } catch (err) {
      showToast('Failed to delete note.', 'error');
    }
  };

  const handleCopyNote = (note) => {
    navigator.clipboard.writeText(`${note.title}\n\n${note.content}`);
    setCopiedId(note.id);
    showToast('Note copied to clipboard!', 'info');
    setTimeout(() => setCopiedId(null), 2000);
  };

  if (loading) {
    return <LoadingSpinner message="Loading your personal knowledge notes..." />;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem' }}>
      {/* Top Header */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Notes & Knowledge Base</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Capture insights, book summaries, AI explanations, and personal reflections.
          </p>
        </div>

        <button className="btn btn-primary" onClick={() => setCreateModalOpen(true)}>
          <PlusCircle size={16} />
          <span>New Note</span>
        </button>
      </div>

      {/* Filter and Search Bar */}
      <div
        className="card"
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '1rem',
          padding: '0.85rem 1.25rem',
        }}
      >
        <div style={{ position: 'relative', flex: 1, minWidth: '220px' }}>
          <Search size={16} style={{ position: 'absolute', left: 10, top: 11, color: 'var(--text-muted)' }} />
          <input
            type="text"
            className="input-text"
            placeholder="Search notes by title or content..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            style={{ paddingLeft: '2.2rem' }}
          />
        </div>

        <select
          className="input-select"
          style={{ width: 'auto', minWidth: '180px' }}
          value={selectedBookFilter}
          onChange={(e) => setSelectedBookFilter(e.target.value)}
        >
          <option value="">All Associated Books</option>
          {books.map((b) => (
            <option key={b.id} value={b.id}>
              {b.title}
            </option>
          ))}
        </select>
      </div>

      {notes.length === 0 ? (
        <EmptyState
          icon={Edit3}
          title="No Notes Found"
          description={
            search || selectedBookFilter
              ? 'No notes match your current search criteria.'
              : 'Keep track of your thoughts, reflections, and insights by creating your first note.'
          }
          action={
            <button className="btn btn-primary" onClick={() => setCreateModalOpen(true)}>
              <PlusCircle size={16} />
              <span>Create Note</span>
            </button>
          }
        />
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '1.25rem' }}>
          {notes.map((note) => {
            const style = NOTE_COLORS[note.color] || NOTE_COLORS.yellow;
            return (
              <div
                key={note.id}
                className="card"
                style={{
                  backgroundColor: style.bg,
                  borderColor: style.border,
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between',
                  padding: '1.25rem',
                  boxShadow: 'var(--shadow-sm)',
                }}
              >
                <div>
                  {/* Note Header */}
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.75rem' }}>
                    <h3 style={{ fontSize: '1.05rem', fontWeight: 700, color: style.text, lineHeight: 1.3 }}>
                      {note.title}
                    </h3>
                    <div style={{ display: 'flex', gap: '0.2rem' }}>
                      <button className="btn-ghost" onClick={() => handleCopyNote(note)} title="Copy Note">
                        {copiedId === note.id ? <Check size={14} /> : <Copy size={14} />}
                      </button>
                      <button className="btn-ghost" onClick={() => setEditingNote({ ...note })} title="Edit Note">
                        <Edit2 size={14} />
                      </button>
                      <button className="btn-ghost" onClick={() => setDeletingNote(note)} title="Delete Note" style={{ color: 'var(--danger)' }}>
                        <Trash2 size={14} />
                      </button>
                    </div>
                  </div>

                  {/* Note Content */}
                  <div
                    style={{
                      fontSize: '0.9rem',
                      color: style.text,
                      lineHeight: 1.6,
                      whiteSpace: 'pre-line',
                      marginBottom: '1rem',
                      maxHeight: '220px',
                      overflowY: 'auto',
                    }}
                  >
                    {note.content}
                  </div>
                </div>

                {/* Note Footer */}
                <div style={{ borderTop: `1px solid ${style.border}`, paddingTop: '0.75rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: '0.75rem', color: style.text }}>
                  {note.book_id ? (
                    <Link
                      to={`/reader/${note.book_id}`}
                      style={{ display: 'flex', alignItems: 'center', gap: '0.3rem', fontWeight: 600, color: 'var(--accent)' }}
                    >
                      <BookOpen size={12} />
                      <span>{note.book_title || 'Book'} {note.page_number ? `(Page ${note.page_number})` : ''}</span>
                    </Link>
                  ) : (
                    <span>Standalone Note</span>
                  )}

                  <span>{new Date(note.updated_at).toLocaleDateString()}</span>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Create Note Modal */}
      {createModalOpen && (
        <Modal
          isOpen={createModalOpen}
          onClose={() => setCreateModalOpen(false)}
          title="Create New Note"
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setCreateModalOpen(false)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleCreateSubmit}>
                Save Note
              </button>
            </>
          }
        >
          <form onSubmit={handleCreateSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Note Title</label>
              <input
                type="text"
                className="input-text"
                placeholder="Key Concept or Idea"
                value={formData.title}
                onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Associated Book (Optional)</label>
              <select
                className="input-select"
                value={formData.book_id}
                onChange={(e) => setFormData({ ...formData, book_id: e.target.value })}
              >
                <option value="">None (Standalone)</option>
                {books.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.title}
                  </option>
                ))}
              </select>
            </div>

            {formData.book_id && (
              <div className="form-group" style={{ marginBottom: 0 }}>
                <label className="form-label">Page Number (Optional)</label>
                <input
                  type="number"
                  className="input-text"
                  placeholder="e.g. 14"
                  value={formData.page_number}
                  onChange={(e) => setFormData({ ...formData, page_number: e.target.value })}
                />
              </div>
            )}

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Content</label>
              <textarea
                className="textarea"
                rows={6}
                placeholder="Write your note content here..."
                value={formData.content}
                onChange={(e) => setFormData({ ...formData, content: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Color Label</label>
              <div style={{ display: 'flex', gap: '0.6rem' }}>
                {Object.keys(NOTE_COLORS).map((c) => (
                  <button
                    key={c}
                    type="button"
                    onClick={() => setFormData({ ...formData, color: c })}
                    style={{
                      width: 28,
                      height: 28,
                      borderRadius: '50%',
                      backgroundColor: NOTE_COLORS[c].bg,
                      border: `2px solid ${formData.color === c ? 'var(--accent)' : NOTE_COLORS[c].border}`,
                      cursor: 'pointer',
                    }}
                  />
                ))}
              </div>
            </div>
          </form>
        </Modal>
      )}

      {/* Edit Note Modal */}
      {editingNote && (
        <Modal
          isOpen={!!editingNote}
          onClose={() => setEditingNote(null)}
          title="Edit Note"
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setEditingNote(null)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleEditSubmit}>
                Save Changes
              </button>
            </>
          }
        >
          <form onSubmit={handleEditSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Note Title</label>
              <input
                type="text"
                className="input-text"
                value={editingNote.title}
                onChange={(e) => setEditingNote({ ...editingNote, title: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Content</label>
              <textarea
                className="textarea"
                rows={6}
                value={editingNote.content}
                onChange={(e) => setEditingNote({ ...editingNote, content: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Color Label</label>
              <div style={{ display: 'flex', gap: '0.6rem' }}>
                {Object.keys(NOTE_COLORS).map((c) => (
                  <button
                    key={c}
                    type="button"
                    onClick={() => setEditingNote({ ...editingNote, color: c })}
                    style={{
                      width: 28,
                      height: 28,
                      borderRadius: '50%',
                      backgroundColor: NOTE_COLORS[c].bg,
                      border: `2px solid ${editingNote.color === c ? 'var(--accent)' : NOTE_COLORS[c].border}`,
                      cursor: 'pointer',
                    }}
                  />
                ))}
              </div>
            </div>
          </form>
        </Modal>
      )}

      {/* Delete Note Confirmation */}
      <ConfirmDialog
        isOpen={!!deletingNote}
        onClose={() => setDeletingNote(null)}
        onConfirm={handleDeleteSubmit}
        title="Delete Note"
        message={`Are you sure you want to delete note "${deletingNote?.title}"?`}
        confirmText="Delete"
        danger={true}
      />
    </div>
  );
};

export default NotesPage;
