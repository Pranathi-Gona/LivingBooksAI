import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import {
  Layers,
  Sparkles,
  PlusCircle,
  RotateCw,
  Shuffle,
  CheckCircle,
  AlertCircle,
  ChevronLeft,
  ChevronRight,
  Edit2,
  Trash2,
  BookOpen,
  Filter,
} from 'lucide-react';
import { flashcardsAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import Modal from '../components/common/Modal';
import ConfirmDialog from '../components/common/ConfirmDialog';

export const FlashcardsPage = () => {
  const [searchParams] = useSearchParams();
  const initialBookId = searchParams.get('book_id');
  const actionOpen = searchParams.get('action') === 'generate';

  const [cards, setCards] = useState([]);
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedBookFilter, setSelectedBookFilter] = useState(initialBookId ? parseInt(initialBookId, 10) : '');
  const [statusFilter, setStatusFilter] = useState('all');

  // Active study deck state
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isFlipped, setIsFlipped] = useState(false);

  // Modals state
  const [generateModalOpen, setGenerateModalOpen] = useState(actionOpen);
  const [createManualModalOpen, setCreateManualModalOpen] = useState(false);
  const [editingCard, setEditingCard] = useState(null);
  const [deletingCard, setDeletingCard] = useState(null);

  // Form states
  const [genBookId, setGenBookId] = useState(initialBookId ? parseInt(initialBookId, 10) : null);
  const [genCount, setGenCount] = useState(5);
  const [generating, setGenerating] = useState(false);

  const [cardFormData, setCardFormData] = useState({ book_id: '', front: '', back: '', source_page: '' });

  const { showToast } = useToast();

  const fetchCards = async () => {
    try {
      const res = await flashcardsAPI.listCards({
        book_id: selectedBookFilter || undefined,
        status: statusFilter !== 'all' ? statusFilter : undefined,
      });
      setCards(res.data);
      setCurrentIndex(0);
      setIsFlipped(false);
    } catch (err) {
      console.error('Error fetching cards:', err);
    }
  };

  useEffect(() => {
    Promise.all([booksAPI.getBooks(), flashcardsAPI.listCards()])
      .then(([bRes, cRes]) => {
        setBooks(bRes.data.books);
        setCards(cRes.data);
        if (!genBookId && bRes.data.books.length > 0) {
          setGenBookId(bRes.data.books[0].id);
        }
      })
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    fetchCards();
  }, [selectedBookFilter, statusFilter]);

  const currentCard = cards[currentIndex];

  const handleNext = () => {
    if (currentIndex < cards.length - 1) {
      setIsFlipped(false);
      setCurrentIndex((i) => i + 1);
    }
  };

  const handlePrev = () => {
    if (currentIndex > 0) {
      setIsFlipped(false);
      setCurrentIndex((i) => i - 1);
    }
  };

  const handleShuffle = () => {
    const shuffled = [...cards].sort(() => Math.random() - 0.5);
    setCards(shuffled);
    setCurrentIndex(0);
    setIsFlipped(false);
    showToast('Deck shuffled!', 'info');
  };

  const handleUpdateStatus = async (newStatus) => {
    if (!currentCard) return;
    try {
      const res = await flashcardsAPI.updateStatus(currentCard.id, newStatus);
      setCards((prev) => prev.map((c) => (c.id === currentCard.id ? res.data : c)));
      showToast(newStatus === 'known' ? 'Marked as Known!' : 'Marked for Revision!', 'info');
      handleNext();
    } catch (err) {
      showToast('Failed to update status.', 'error');
    }
  };

  const handleGenerateSubmit = async (e) => {
    e.preventDefault();
    if (!genBookId) return;

    setGenerating(true);
    try {
      const res = await flashcardsAPI.generateFlashcards({
        book_id: genBookId,
        count: genCount,
      });
      setCards((prev) => [...res.data, ...prev]);
      setCurrentIndex(0);
      setIsFlipped(false);
      setGenerateModalOpen(false);
      showToast(`Generated ${res.data.length} flashcards!`, 'success');
    } catch (err) {
      showToast(err.response?.data?.detail || 'Failed to generate flashcards.', 'error');
    } finally {
      setGenerating(false);
    }
  };

  const handleManualCreateSubmit = async (e) => {
    e.preventDefault();
    if (!cardFormData.book_id || !cardFormData.front || !cardFormData.back) return;

    try {
      const res = await flashcardsAPI.createCard({
        book_id: parseInt(cardFormData.book_id, 10),
        front: cardFormData.front.trim(),
        back: cardFormData.back.trim(),
        source_page: cardFormData.source_page ? parseInt(cardFormData.source_page, 10) : undefined,
      });
      setCards((prev) => [res.data, ...prev]);
      setCreateManualModalOpen(false);
      setCardFormData({ book_id: '', front: '', back: '', source_page: '' });
      showToast('Flashcard created!', 'success');
    } catch (err) {
      showToast('Failed to create flashcard.', 'error');
    }
  };

  const handleSaveEdit = async (e) => {
    e.preventDefault();
    if (!editingCard) return;

    try {
      const res = await flashcardsAPI.updateCard(editingCard.id, {
        front: editingCard.front,
        back: editingCard.back,
        source_page: editingCard.source_page,
      });
      setCards((prev) => prev.map((c) => (c.id === editingCard.id ? res.data : c)));
      setEditingCard(null);
      showToast('Flashcard updated!', 'success');
    } catch (err) {
      showToast('Failed to update flashcard.', 'error');
    }
  };

  const handleDeleteCard = async () => {
    if (!deletingCard) return;
    try {
      await flashcardsAPI.deleteCard(deletingCard.id);
      const remaining = cards.filter((c) => c.id !== deletingCard.id);
      setCards(remaining);
      if (currentIndex >= remaining.length) {
        setCurrentIndex(Math.max(0, remaining.length - 1));
      }
      setDeletingCard(null);
      showToast('Flashcard deleted.', 'info');
    } catch (err) {
      showToast('Failed to delete card.', 'error');
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading flashcards deck..." />;
  }

  const knownCount = cards.filter((c) => c.review_status === 'known').length;
  const needsRevisionCount = cards.filter((c) => c.review_status === 'needs_revision').length;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem', maxWidth: '850px', margin: '0 auto', width: '100%' }}>
      {/* Top Header */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Interactive Flashcards</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Spaced repetition and active recall study system powered by your eBooks.
          </p>
        </div>

        <div style={{ display: 'flex', gap: '0.75rem' }}>
          <button className="btn btn-secondary btn-sm" onClick={() => setCreateManualModalOpen(true)}>
            <PlusCircle size={15} />
            <span>New Card</span>
          </button>
          <button className="btn btn-primary btn-sm" onClick={() => setGenerateModalOpen(true)} disabled={books.length === 0}>
            <Sparkles size={15} />
            <span>Generate Cards</span>
          </button>
        </div>
      </div>

      {/* Filter Toolbar */}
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
        <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center', flexWrap: 'wrap' }}>
          <select
            className="input-select"
            style={{ width: 'auto', minWidth: '180px' }}
            value={selectedBookFilter}
            onChange={(e) => setSelectedBookFilter(e.target.value ? parseInt(e.target.value, 10) : '')}
          >
            <option value="">All Books</option>
            {books.map((b) => (
              <option key={b.id} value={b.id}>
                {b.title}
              </option>
            ))}
          </select>

          <select
            className="input-select"
            style={{ width: 'auto' }}
            value={statusFilter}
            onChange={(e) => setStatusFilter(e.target.value)}
          >
            <option value="all">All Cards</option>
            <option value="needs_revision">Needs Revision</option>
            <option value="known">Known</option>
            <option value="new">New</option>
          </select>
        </div>

        <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
          <span className="badge badge-green">{knownCount} Known</span>
          <span className="badge badge-amber">{needsRevisionCount} Needs Revision</span>
        </div>
      </div>

      {cards.length === 0 ? (
        <EmptyState
          icon={Layers}
          title="No Flashcards Found"
          description={
            books.length === 0
              ? 'Upload a book first before generating study cards.'
              : 'Generate flashcards automatically from your books or add them manually.'
          }
          action={
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <button className="btn btn-primary" onClick={() => setGenerateModalOpen(true)}>
                <Sparkles size={16} />
                <span>Generate Cards</span>
              </button>
              <button className="btn btn-secondary" onClick={() => setCreateManualModalOpen(true)}>
                <PlusCircle size={16} />
                <span>Add Manually</span>
              </button>
            </div>
          }
        />
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          {/* Active Card Viewer */}
          {currentCard && (
            <div
              onClick={() => setIsFlipped((f) => !f)}
              style={{
                minHeight: '340px',
                perspective: '1000px',
                cursor: 'pointer',
              }}
            >
              <div
                className="card"
                style={{
                  height: '100%',
                  minHeight: '340px',
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between',
                  padding: '2.5rem 2rem',
                  textAlign: 'center',
                  backgroundColor: isFlipped ? 'var(--bg-card)' : 'var(--bg-card)',
                  boxShadow: 'var(--shadow-lg)',
                  border: isFlipped ? '2px solid var(--accent)' : '1px solid var(--border-color)',
                  transition: 'transform 200ms ease, border-color 200ms ease',
                  userSelect: 'none',
                }}
              >
                {/* Card Header */}
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                  <span className="badge badge-gray" style={{ fontSize: '0.75rem' }}>
                    {isFlipped ? 'BACK (ANSWER / EXPLANATION)' : 'FRONT (QUESTION / CONCEPT)'}
                  </span>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                      Card {currentIndex + 1} of {cards.length}
                    </span>
                    <button
                      className="btn-ghost"
                      onClick={(e) => {
                        e.stopPropagation();
                        setEditingCard({ ...currentCard });
                      }}
                      title="Edit Card"
                    >
                      <Edit2 size={15} />
                    </button>
                    <button
                      className="btn-ghost"
                      onClick={(e) => {
                        e.stopPropagation();
                        setDeletingCard(currentCard);
                      }}
                      title="Delete Card"
                      style={{ color: 'var(--danger)' }}
                    >
                      <Trash2 size={15} />
                    </button>
                  </div>
                </div>

                {/* Card Main Content */}
                <div style={{ margin: 'auto 0', padding: '1rem 0' }}>
                  <h3
                    className="serif-heading"
                    style={{
                      fontSize: isFlipped ? '1.25rem' : '1.5rem',
                      lineHeight: 1.6,
                      color: isFlipped ? 'var(--text-main)' : '#1e293b',
                      whiteSpace: 'pre-line',
                    }}
                  >
                    {isFlipped ? currentCard.back : currentCard.front}
                  </h3>
                </div>

                {/* Card Footer / Context */}
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                  <span>Book: <strong>{currentCard.book_title}</strong> {currentCard.source_page ? `(Page ${currentCard.source_page})` : ''}</span>
                  <span style={{ fontStyle: 'italic' }}>Click anywhere to flip</span>
                </div>
              </div>
            </div>
          )}

          {/* Practice Interaction Controls */}
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button
                className="btn btn-secondary btn-sm"
                onClick={handlePrev}
                disabled={currentIndex === 0}
              >
                <ChevronLeft size={16} />
                <span>Prev</span>
              </button>
              <button
                className="btn btn-secondary btn-sm"
                onClick={handleNext}
                disabled={currentIndex === cards.length - 1}
              >
                <span>Next</span>
                <ChevronRight size={16} />
              </button>
              <button className="btn btn-ghost btn-sm" onClick={handleShuffle} title="Shuffle Deck">
                <Shuffle size={16} />
              </button>
            </div>

            {/* Spaced Repetition Buttons */}
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <button
                className="btn btn-outline btn-sm"
                onClick={() => handleUpdateStatus('needs_revision')}
                style={{ borderColor: 'var(--warning-border)', color: '#b45309' }}
              >
                <AlertCircle size={16} />
                <span>Needs Revision</span>
              </button>
              <button
                className="btn btn-primary btn-sm"
                onClick={() => handleUpdateStatus('known')}
                style={{ backgroundColor: 'var(--success)' }}
              >
                <CheckCircle size={16} />
                <span>Mark as Known</span>
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Generate Flashcards Modal */}
      {generateModalOpen && (
        <Modal
          isOpen={generateModalOpen}
          onClose={generating ? undefined : () => setGenerateModalOpen(false)}
          title="Generate AI Flashcards"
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
                onClick={handleGenerateSubmit}
                disabled={generating || !genBookId}
              >
                <Sparkles size={16} />
                <span>{generating ? 'Generating Deck...' : 'Generate Flashcards'}</span>
              </button>
            </>
          }
        >
          <form onSubmit={handleGenerateSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Select Book</label>
              <select
                className="input-select"
                value={genBookId || ''}
                onChange={(e) => setGenBookId(parseInt(e.target.value, 10))}
                required
              >
                {books.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.title}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Number of Flashcards (3 - 20)</label>
              <input
                type="number"
                className="input-text"
                min={3}
                max={20}
                value={genCount}
                onChange={(e) => setGenCount(parseInt(e.target.value, 10) || 5)}
              />
            </div>
          </form>
        </Modal>
      )}

      {/* Manual Create Modal */}
      {createManualModalOpen && (
        <Modal
          isOpen={createManualModalOpen}
          onClose={() => setCreateManualModalOpen(false)}
          title="Create Flashcard Manually"
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setCreateManualModalOpen(false)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleManualCreateSubmit}>
                Save Flashcard
              </button>
            </>
          }
        >
          <form onSubmit={handleManualCreateSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Associated Book</label>
              <select
                className="input-select"
                value={cardFormData.book_id}
                onChange={(e) => setCardFormData({ ...cardFormData, book_id: e.target.value })}
                required
              >
                <option value="">Select a book...</option>
                {books.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.title}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Front (Question or Concept)</label>
              <textarea
                className="textarea"
                rows={3}
                placeholder="What is the definition of..."
                value={cardFormData.front}
                onChange={(e) => setCardFormData({ ...cardFormData, front: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Back (Answer or Explanation)</label>
              <textarea
                className="textarea"
                rows={3}
                placeholder="The core definition is..."
                value={cardFormData.back}
                onChange={(e) => setCardFormData({ ...cardFormData, back: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Source Page (Optional)</label>
              <input
                type="number"
                className="input-text"
                placeholder="e.g. 15"
                value={cardFormData.source_page}
                onChange={(e) => setCardFormData({ ...cardFormData, source_page: e.target.value })}
              />
            </div>
          </form>
        </Modal>
      )}

      {/* Edit Card Modal */}
      {editingCard && (
        <Modal
          isOpen={!!editingCard}
          onClose={() => setEditingCard(null)}
          title="Edit Flashcard"
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setEditingCard(null)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleSaveEdit}>
                Save Changes
              </button>
            </>
          }
        >
          <form onSubmit={handleSaveEdit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Front (Question or Concept)</label>
              <textarea
                className="textarea"
                rows={3}
                value={editingCard.front}
                onChange={(e) => setEditingCard({ ...editingCard, front: e.target.value })}
                required
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Back (Answer or Explanation)</label>
              <textarea
                className="textarea"
                rows={3}
                value={editingCard.back}
                onChange={(e) => setEditingCard({ ...editingCard, back: e.target.value })}
                required
              />
            </div>
          </form>
        </Modal>
      )}

      {/* Delete Flashcard Confirmation */}
      <ConfirmDialog
        isOpen={!!deletingCard}
        onClose={() => setDeletingCard(null)}
        onConfirm={handleDeleteCard}
        title="Delete Flashcard"
        message="Are you sure you want to delete this study card?"
        confirmText="Delete"
        danger={true}
      />
    </div>
  );
};

export default FlashcardsPage;
