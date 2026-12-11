import React, { useState } from 'react';
import { Sparkles, Copy, Check, BookmarkPlus, BookOpen } from 'lucide-react';
import Modal from '../common/Modal';
import { aiAPI, notesAPI } from '../../services/api';
import { useToast } from '../../context/ToastContext';

export const ExplainModal = ({
  isOpen,
  onClose,
  initialText = '',
  bookId = null,
  pageNumber = null,
  bookTitle = '',
}) => {
  const [conceptText, setConceptText] = useState(initialText);
  const [explanationType, setExplanationType] = useState('simple');
  const [loading, setLoading] = useState(false);
  const [explanation, setExplanation] = useState('');
  const [copied, setCopied] = useState(false);
  const [savingNote, setSavingNote] = useState(false);
  const { showToast } = useToast();

  React.useEffect(() => {
    if (initialText) {
      setConceptText(initialText);
    }
  }, [initialText]);

  const handleExplain = async () => {
    if (!conceptText.trim()) return;

    setLoading(true);
    setExplanation('');
    try {
      const res = await aiAPI.explainConcept({
        book_id: bookId,
        text: conceptText.trim(),
        explanation_type: explanationType,
        page_number: pageNumber,
      });
      setExplanation(res.data.explanation);
    } catch (err) {
      const msg = err.response?.data?.detail || 'Failed to explain concept.';
      showToast(msg, 'error');
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = () => {
    if (!explanation) return;
    navigator.clipboard.writeText(explanation);
    setCopied(true);
    showToast('Explanation copied to clipboard', 'info');
    setTimeout(() => setCopied(false), 2000);
  };

  const handleSaveToNotes = async () => {
    if (!explanation) return;

    setSavingNote(true);
    try {
      await notesAPI.createNote({
        book_id: bookId,
        page_number: pageNumber,
        title: `Explanation: ${conceptText.slice(0, 40)}...`,
        content: `### Concept:\n"${conceptText}"\n\n### Explanation (${explanationType}):\n${explanation}`,
        color: 'blue',
      });
      showToast('Saved directly to your Notes!', 'success');
    } catch (err) {
      showToast('Failed to save note.', 'error');
    } finally {
      setSavingNote(false);
    }
  };

  const explanationOptions = [
    { id: 'simple', label: 'Explain Simply' },
    { id: 'detailed', label: 'Explain in Detail' },
    { id: 'example', label: 'Give an Example' },
    { id: 'step_by_step', label: 'Step by Step' },
    { id: 'points', label: 'Key Points' },
  ];

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Explain Difficult Concept"
      maxWidth="680px"
      footer={
        <>
          <button className="btn btn-secondary" onClick={onClose}>
            Close
          </button>
          {explanation && (
            <>
              <button className="btn btn-outline" onClick={handleCopy}>
                {copied ? <Check size={16} /> : <Copy size={16} />}
                <span>{copied ? 'Copied' : 'Copy'}</span>
              </button>
              <button
                className="btn btn-secondary"
                onClick={handleSaveToNotes}
                disabled={savingNote}
              >
                <BookmarkPlus size={16} />
                <span>{savingNote ? 'Saving...' : 'Save to Notes'}</span>
              </button>
            </>
          )}
          <button
            className="btn btn-primary"
            onClick={handleExplain}
            disabled={loading || !conceptText.trim()}
          >
            <Sparkles size={16} />
            <span>{loading ? 'Analyzing...' : 'Generate Explanation'}</span>
          </button>
        </>
      }
    >
      <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
        {bookTitle && (
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.85rem', color: 'var(--text-muted)' }}>
            <BookOpen size={14} />
            <span>Context: <strong>{bookTitle}</strong> {pageNumber ? `(Page ${pageNumber})` : ''}</span>
          </div>
        )}

        <div className="form-group" style={{ marginBottom: 0 }}>
          <label className="form-label">Concept or Passage from Document</label>
          <textarea
            className="textarea"
            rows={4}
            value={conceptText}
            onChange={(e) => setConceptText(e.target.value)}
            placeholder="Enter a difficult concept, word, or paste an excerpt here..."
          />
        </div>

        {/* Option Tabs */}
        <div>
          <label className="form-label" style={{ marginBottom: '0.4rem', display: 'block' }}>Explanation Style</label>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
            {explanationOptions.map((opt) => (
              <button
                key={opt.id}
                type="button"
                className={`btn btn-sm ${explanationType === opt.id ? 'btn-primary' : 'btn-secondary'}`}
                onClick={() => setExplanationType(opt.id)}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        {/* Output Explanation Panel */}
        {explanation && (
          <div
            style={{
              padding: '1.25rem',
              backgroundColor: 'var(--bg-app)',
              border: '1px solid var(--border-color)',
              borderRadius: 'var(--radius-md)',
              lineHeight: 1.7,
              fontSize: '0.95rem',
              whiteSpace: 'pre-line',
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.75rem', color: 'var(--accent)', fontWeight: 700 }}>
              <Sparkles size={16} />
              <span>AI Explanation ({explanationType.replace('_', ' ')}):</span>
            </div>
            {explanation}
          </div>
        )}
      </div>
    </Modal>
  );
};

export default ExplainModal;
