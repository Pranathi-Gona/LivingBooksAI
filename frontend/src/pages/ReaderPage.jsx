import React, { useState, useEffect, useRef, useCallback } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import {
  ArrowLeft,
  BookOpen,
  Sparkles,
  MessageSquare,
  HelpCircle,
  Layers,
  FileText,
  Bookmark,
  Edit3,
  Search,
  CheckCircle,
} from 'lucide-react';
import { readerAPI, booksAPI, bookmarksAPI, notesAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import PdfViewer from '../components/reader/PdfViewer';
import ExplainModal from '../components/ai/ExplainModal';
import Modal from '../components/common/Modal';
import LoadingSpinner from '../components/common/LoadingSpinner';

export const ReaderPage = () => {
  const { id, bookId: paramBookId } = useParams();
  const bookId = parseInt(id || paramBookId, 10);
  const navigate = useNavigate();
  const { showToast } = useToast();

  const [book, setBook] = useState(null);
  const [pdfBlobUrl, setPdfBlobUrl] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  // Modals state
  const [explainModalOpen, setExplainModalOpen] = useState(false);
  const [explainText, setExplainText] = useState('');
  const [bookmarkModalOpen, setBookmarkModalOpen] = useState(false);
  const [bookmarkData, setBookmarkData] = useState({ title: '', description: '', selected_text: '', page_number: 1 });
  const [noteModalOpen, setNoteModalOpen] = useState(false);
  const [noteData, setNoteData] = useState({ title: '', content: '', color: 'yellow', page_number: 1 });

  // In-reader text search
  const [searchModalOpen, setSearchModalOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [searching, setSearching] = useState(false);

  // Reading session timer
  const sessionStartRef = useRef(Date.now());
  const progressTimerRef = useRef(null);

  // Load Book metadata and initial progress
  useEffect(() => {
    let blobUrl = null;

    const loadBookAndPDF = async () => {
      setLoading(true);
      setError(null);
      try {
        const [bookRes, progRes, pdfRes] = await Promise.all([
          booksAPI.getBook(bookId),
          readerAPI.getProgress(bookId),
          readerAPI.getPdfBlob(bookId),
        ]);

        setBook(bookRes.data);
        const curPage = progRes.data.current_page || 1;
        const totPages = progRes.data.total_pages || bookRes.data.total_pages || 1;
        setCurrentPage(curPage);
        setTotalPages(totPages);

        blobUrl = URL.createObjectURL(pdfRes.data);
        setPdfBlobUrl(blobUrl);
      } catch (err) {
        console.error('Error loading reader:', err);
        setError('Failed to load book or authorized PDF file.');
        showToast('Could not load book content.', 'error');
      } finally {
        setLoading(false);
      }
    };

    loadBookAndPDF();

    // Cleanup session and blob URL on unmount
    return () => {
      if (blobUrl) URL.revokeObjectURL(blobUrl);
      const elapsedSeconds = Math.round((Date.now() - sessionStartRef.current) / 1000);
      if (elapsedSeconds > 10) {
        readerAPI.logSession(bookId, { duration_seconds: elapsedSeconds, pages_read: 1 }).catch(() => {});
      }
      if (progressTimerRef.current) clearTimeout(progressTimerRef.current);
    };
  }, [bookId, showToast]);

  // Debounced progress saving
  const handlePageChange = useCallback(
    (page, total) => {
      setCurrentPage(page);
      setTotalPages(total);

      if (progressTimerRef.current) {
        clearTimeout(progressTimerRef.current);
      }

      progressTimerRef.current = setTimeout(() => {
        const status = page >= total ? 'completed' : 'reading';
        readerAPI
          .updateProgress(bookId, {
            current_page: page,
            total_pages: total,
            status,
          })
          .catch((err) => console.warn('Could not save progress:', err));
      }, 1000); // 1-second debounce
    },
    [bookId]
  );

  // Bookmarks
  const handleOpenBookmarkModal = (page, selectedText = '') => {
    setBookmarkData({
      page_number: page,
      title: `Page ${page} Bookmark`,
      selected_text: selectedText,
      description: '',
    });
    setBookmarkModalOpen(true);
  };

  const handleSaveBookmark = async (e) => {
    e.preventDefault();
    try {
      await bookmarksAPI.createBookmark({
        book_id: bookId,
        page_number: bookmarkData.page_number,
        title: bookmarkData.title,
        selected_text: bookmarkData.selected_text || undefined,
        description: bookmarkData.description || undefined,
      });
      showToast(`Bookmarked page ${bookmarkData.page_number}!`, 'success');
      setBookmarkModalOpen(false);
    } catch (err) {
      showToast('Failed to save bookmark.', 'error');
    }
  };

  // Notes
  const handleOpenNoteModal = (page, selectedText = '') => {
    setNoteData({
      page_number: page,
      title: selectedText ? `Note on "${selectedText.slice(0, 30)}..."` : `Note on Page ${page}`,
      content: selectedText ? `> "${selectedText}"\n\n` : '',
      color: 'yellow',
    });
    setNoteModalOpen(true);
  };

  const handleSaveNote = async (e) => {
    e.preventDefault();
    try {
      await notesAPI.createNote({
        book_id: bookId,
        page_number: noteData.page_number,
        title: noteData.title,
        content: noteData.content,
        color: noteData.color,
      });
      showToast('Note saved to personal knowledge base!', 'success');
      setNoteModalOpen(false);
    } catch (err) {
      showToast('Failed to save note.', 'error');
    }
  };

  // Concept Explanation
  const handleExplainSelection = (text, page) => {
    setExplainText(text);
    setCurrentPage(page);
    setExplainModalOpen(true);
  };

  // In-Document Search
  const handleSearchDocument = async (e) => {
    e.preventDefault();
    if (!searchQuery.trim()) return;

    setSearching(true);
    setSearchResults([]);
    try {
      const res = await readerAPI.getTextChunks(bookId);
      const chunks = res.data;
      const q = searchQuery.toLowerCase();
      const matches = chunks
        .filter((c) => c.content.toLowerCase().includes(q))
        .map((c) => ({
          page: c.page_number,
          snippet: c.content,
        }));
      setSearchResults(matches);
    } catch (err) {
      showToast('Failed to search document.', 'error');
    } finally {
      setSearching(false);
    }
  };

  if (loading) {
    return (
      <div style={{ height: '80vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <LoadingSpinner message="Opening document reader and restoring position..." />
      </div>
    );
  }

  if (error || !book) {
    return (
      <div style={{ textAlign: 'center', padding: '4rem 1rem' }}>
        <h3 style={{ color: 'var(--danger)', marginBottom: '1rem' }}>{error || 'Book Not Found'}</h3>
        <Link to="/library" className="btn btn-primary">
          Return to My Library
        </Link>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: 'calc(100vh - 100px)', gap: '0.75rem' }}>
      {/* Top Header Bar */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '0.75rem',
          backgroundColor: 'var(--bg-card)',
          padding: '0.6rem 1rem',
          borderRadius: 'var(--radius-md)',
          border: '1px solid var(--border-color)',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <button className="btn btn-secondary btn-sm" onClick={() => navigate('/library')} title="Return to Library">
            <ArrowLeft size={16} />
            <span>Library</span>
          </button>
          <div>
            <h2 style={{ fontSize: '1.05rem', fontWeight: 700, margin: 0, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', maxWidth: '350px' }}>
              {book.title}
            </h2>
            <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
              By {book.author} &bull; Page {currentPage} of {totalPages}
            </div>
          </div>
        </div>

        {/* AI Quick Learning Tools Bar */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', flexWrap: 'wrap' }}>
          <button
            className="btn btn-secondary btn-sm"
            onClick={() => setSearchModalOpen(true)}
            title="Search Text in PDF"
          >
            <Search size={14} />
            <span>Search</span>
          </button>

          <button
            className="btn btn-secondary btn-sm"
            onClick={() => {
              setExplainText('');
              setExplainModalOpen(true);
            }}
            title="Explain Concept"
          >
            <Sparkles size={14} style={{ color: '#2563eb' }} />
            <span>Explain</span>
          </button>

          <Link
            to={`/chat?book_id=${book.id}`}
            className="btn btn-secondary btn-sm"
            title="Ask Questions About This Book"
          >
            <MessageSquare size={14} style={{ color: '#10b981' }} />
            <span>Ask Book</span>
          </Link>

          <Link
            to={`/summaries?book_id=${book.id}&action=generate`}
            className="btn btn-secondary btn-sm"
            title="Generate AI Summary"
          >
            <FileText size={14} style={{ color: '#f59e0b' }} />
            <span>Summarize</span>
          </Link>

          <Link
            to={`/quizzes?book_id=${book.id}&action=create`}
            className="btn btn-secondary btn-sm"
            title="Generate Quiz"
          >
            <HelpCircle size={14} style={{ color: '#8b5cf6' }} />
            <span>Quiz</span>
          </Link>

          <Link
            to={`/flashcards?book_id=${book.id}&action=generate`}
            className="btn btn-secondary btn-sm"
            title="Generate Flashcards"
          >
            <Layers size={14} style={{ color: '#ec4899' }} />
            <span>Flashcards</span>
          </Link>
        </div>
      </div>

      {/* Main Canvas PDF Viewer */}
      <div style={{ flex: 1, minHeight: 0 }}>
        <PdfViewer
          pdfBlobUrl={pdfBlobUrl}
          initialPage={currentPage}
          totalPages={totalPages}
          onPageChange={handlePageChange}
          onBookmarkClick={handleOpenBookmarkModal}
          onAddNoteClick={handleOpenNoteModal}
          onExplainSelection={handleExplainSelection}
          bookTitle={book.title}
        />
      </div>

      {/* Explain Concept Modal */}
      <ExplainModal
        isOpen={explainModalOpen}
        onClose={() => setExplainModalOpen(false)}
        initialText={explainText}
        bookId={book.id}
        pageNumber={currentPage}
        bookTitle={book.title}
      />

      {/* Bookmark Page Modal */}
      {bookmarkModalOpen && (
        <Modal
          isOpen={bookmarkModalOpen}
          onClose={() => setBookmarkModalOpen(false)}
          title={`Bookmark Page ${bookmarkData.page_number}`}
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setBookmarkModalOpen(false)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleSaveBookmark}>
                Save Bookmark
              </button>
            </>
          }
        >
          <form onSubmit={handleSaveBookmark}>
            <div className="form-group">
              <label className="form-label">Bookmark Title</label>
              <input
                type="text"
                className="input-text"
                value={bookmarkData.title}
                onChange={(e) => setBookmarkData({ ...bookmarkData, title: e.target.value })}
                required
              />
            </div>

            {bookmarkData.selected_text && (
              <div className="form-group">
                <label className="form-label">Highlighted Passage</label>
                <div style={{ padding: '0.6rem', backgroundColor: 'var(--bg-app)', borderRadius: 6, fontSize: '0.85rem', fontStyle: 'italic', border: '1px solid var(--border-color)' }}>
                  "{bookmarkData.selected_text}"
                </div>
              </div>
            )}

            <div className="form-group">
              <label className="form-label">Description / Reminder (Optional)</label>
              <textarea
                className="textarea"
                rows={3}
                placeholder="Why are you saving this page?"
                value={bookmarkData.description}
                onChange={(e) => setBookmarkData({ ...bookmarkData, description: e.target.value })}
              />
            </div>
          </form>
        </Modal>
      )}

      {/* Add Note Modal */}
      {noteModalOpen && (
        <Modal
          isOpen={noteModalOpen}
          onClose={() => setNoteModalOpen(false)}
          title={`Add Note (Page ${noteData.page_number})`}
          footer={
            <>
              <button className="btn btn-secondary" onClick={() => setNoteModalOpen(false)}>
                Cancel
              </button>
              <button className="btn btn-primary" onClick={handleSaveNote}>
                Save Note
              </button>
            </>
          }
        >
          <form onSubmit={handleSaveNote}>
            <div className="form-group">
              <label className="form-label">Note Title</label>
              <input
                type="text"
                className="input-text"
                value={noteData.title}
                onChange={(e) => setNoteData({ ...noteData, title: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label className="form-label">Note Content</label>
              <textarea
                className="textarea"
                rows={5}
                placeholder="Write your personal reflections or key points..."
                value={noteData.content}
                onChange={(e) => setNoteData({ ...noteData, content: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label className="form-label">Color Label</label>
              <select
                className="input-select"
                value={noteData.color}
                onChange={(e) => setNoteData({ ...noteData, color: e.target.value })}
              >
                <option value="yellow">Yellow</option>
                <option value="blue">Blue</option>
                <option value="green">Green</option>
                <option value="purple">Purple</option>
                <option value="pink">Pink</option>
              </select>
            </div>
          </form>
        </Modal>
      )}

      {/* In-Document Search Modal */}
      {searchModalOpen && (
        <Modal
          isOpen={searchModalOpen}
          onClose={() => setSearchModalOpen(false)}
          title={`Search Inside "${book.title}"`}
        >
          <form onSubmit={handleSearchDocument} style={{ display: 'flex', gap: '0.5rem', marginBottom: '1.25rem' }}>
            <input
              type="text"
              className="input-text"
              placeholder="Search keyword or concept..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              autoFocus
            />
            <button type="submit" className="btn btn-primary" disabled={searching}>
              <Search size={16} />
              <span>{searching ? 'Searching...' : 'Find'}</span>
            </button>
          </form>

          {searchResults.length > 0 ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', maxHeight: '350px', overflowY: 'auto' }}>
              <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Found in {searchResults.length} section(s):</div>
              {searchResults.map((item, idx) => (
                <div
                  key={idx}
                  onClick={() => {
                    handlePageChange(item.page, totalPages);
                    setSearchModalOpen(false);
                    showToast(`Navigated to Page ${item.page}`, 'info');
                  }}
                  style={{
                    padding: '0.75rem',
                    backgroundColor: 'var(--bg-app)',
                    border: '1px solid var(--border-color)',
                    borderRadius: 'var(--radius-md)',
                    cursor: 'pointer',
                    transition: 'all 150ms ease',
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.3rem' }}>
                    <span className="badge badge-blue">Page {item.page}</span>
                    <span style={{ fontSize: '0.75rem', color: 'var(--accent)' }}>Jump to page &rarr;</span>
                  </div>
                  <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', lineHeight: 1.5 }}>
                    {item.snippet.slice(0, 160)}...
                  </p>
                </div>
              ))}
            </div>
          ) : (
            searchQuery && !searching && (
              <p style={{ textAlign: 'center', color: 'var(--text-muted)', padding: '2rem 0' }}>
                No matches found in this document for "{searchQuery}".
              </p>
            )
          )}
        </Modal>
      )}
    </div>
  );
};

export default ReaderPage;
