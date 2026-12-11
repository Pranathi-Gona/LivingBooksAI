import React, { useState, useEffect } from 'react';
import { useSearchParams, Link, useNavigate } from 'react-router-dom';
import {
  HelpCircle,
  PlusCircle,
  Award,
  Play,
  RotateCcw,
  BookOpen,
  Calendar,
  Sparkles,
} from 'lucide-react';
import { quizzesAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';
import Modal from '../components/common/Modal';

export const QuizzesPage = () => {
  const [searchParams] = useSearchParams();
  const initialBookId = searchParams.get('book_id');
  const actionOpen = searchParams.get('action') === 'create';

  const [quizzes, setQuizzes] = useState([]);
  const [history, setHistory] = useState([]);
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);

  // Generate Quiz Modal
  const [createModalOpen, setCreateModalOpen] = useState(actionOpen);
  const [selectedBookId, setSelectedBookId] = useState(initialBookId ? parseInt(initialBookId, 10) : null);
  const [difficulty, setDifficulty] = useState('medium');
  const [numQuestions, setNumQuestions] = useState(5);
  const [topicOrChapter, setTopicOrChapter] = useState('');
  const [generating, setGenerating] = useState(false);

  const navigate = useNavigate();
  const { showToast } = useToast();

  useEffect(() => {
    Promise.all([quizzesAPI.listQuizzes(), quizzesAPI.getHistory(), booksAPI.getBooks()])
      .then(([quizRes, histRes, booksRes]) => {
        setQuizzes(quizRes.data);
        setHistory(histRes.data);
        setBooks(booksRes.data.books);
        if (!selectedBookId && booksRes.data.books.length > 0) {
          setSelectedBookId(booksRes.data.books[0].id);
        }
      })
      .catch((err) => console.error('Error loading quiz page:', err))
      .finally(() => setLoading(false));
  }, []);

  const handleCreateQuiz = async (e) => {
    e?.preventDefault();
    if (!selectedBookId) {
      showToast('Please select a book first.', 'error');
      return;
    }

    setGenerating(true);
    try {
      const res = await quizzesAPI.generateQuiz({
        book_id: selectedBookId,
        difficulty,
        num_questions: numQuestions,
        topic_or_chapter: topicOrChapter.trim() || undefined,
      });

      showToast('Quiz generated successfully!', 'success');
      setCreateModalOpen(false);
      navigate(`/quizzes/${res.data.id}/take`);
    } catch (err) {
      const msg = err.response?.data?.detail || 'Failed to generate quiz.';
      showToast(msg, 'error');
    } finally {
      setGenerating(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading quizzes and assessment history..." />;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Top Header */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Quizzes & Assessments</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Test your comprehension, practice active recall, and track your retention score over time.
          </p>
        </div>

        <button className="btn btn-primary" onClick={() => setCreateModalOpen(true)} disabled={books.length === 0}>
          <Sparkles size={16} />
          <span>Create New Quiz</span>
        </button>
      </div>

      {quizzes.length === 0 ? (
        <EmptyState
          icon={HelpCircle}
          title="No Quizzes Created Yet"
          description={
            books.length === 0
              ? 'Upload a book first before creating quizzes.'
              : 'Generate your first active recall quiz to assess your understanding of a book.'
          }
          action={
            books.length > 0 ? (
              <button className="btn btn-primary" onClick={() => setCreateModalOpen(true)}>
                <Sparkles size={16} />
                <span>Create Quiz</span>
              </button>
            ) : (
              <Link to="/library" className="btn btn-primary">
                Go to Library & Upload
              </Link>
            )
          }
        />
      ) : (
        <>
          {/* Quizzes Grid */}
          <div>
            <h2 className="serif-heading" style={{ fontSize: '1.35rem', marginBottom: '1rem' }}>Available Quizzes</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(310px, 1fr))', gap: '1.25rem' }}>
              {quizzes.map((quiz) => {
                const diffBadgeClass =
                  quiz.difficulty === 'easy'
                    ? 'badge-green'
                    : quiz.difficulty === 'hard'
                    ? 'badge-amber'
                    : 'badge-blue';

                return (
                  <div key={quiz.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                    <div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem' }}>
                        <span className={`badge ${diffBadgeClass}`} style={{ textTransform: 'capitalize' }}>
                          {quiz.difficulty}
                        </span>
                        <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                          {quiz.questions?.length || 5} Questions
                        </span>
                      </div>

                      <h3 style={{ fontSize: '1.1rem', fontWeight: 700, marginBottom: '0.35rem' }}>
                        {quiz.title}
                      </h3>
                      <div style={{ fontSize: '0.825rem', color: 'var(--text-muted)', marginBottom: '0.75rem' }}>
                        Book: <strong>{quiz.book_title}</strong>
                      </div>
                    </div>

                    <div style={{ borderTop: '1px solid var(--border-color)', paddingTop: '1rem', display: 'flex', gap: '0.5rem' }}>
                      <Link to={`/quizzes/${quiz.id}/take`} className="btn btn-primary btn-sm" style={{ flex: 1 }}>
                        <Play size={14} />
                        <span>Take Quiz</span>
                      </Link>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Past Attempts History Table */}
          {history.length > 0 && (
            <div className="card">
              <h2 className="serif-heading" style={{ fontSize: '1.25rem', marginBottom: '1rem' }}>Quiz Attempt History</h2>
              <div style={{ overflowX: 'auto' }}>
                <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '0.875rem' }}>
                  <thead>
                    <tr style={{ borderBottom: '1px solid var(--border-color)', textAlign: 'left', color: 'var(--text-muted)' }}>
                      <th style={{ padding: '0.75rem' }}>Quiz Title</th>
                      <th style={{ padding: '0.75rem' }}>Book</th>
                      <th style={{ padding: '0.75rem' }}>Score</th>
                      <th style={{ padding: '0.75rem' }}>Percentage</th>
                      <th style={{ padding: '0.75rem' }}>Completed Date</th>
                    </tr>
                  </thead>
                  <tbody>
                    {history.map((h, i) => (
                      <tr key={i} style={{ borderBottom: '1px solid var(--border-color)' }}>
                        <td style={{ padding: '0.75rem', fontWeight: 600 }}>{h.quiz_title}</td>
                        <td style={{ padding: '0.75rem', color: 'var(--text-secondary)' }}>{h.book_title}</td>
                        <td style={{ padding: '0.75rem' }}>{h.score} / {h.total_questions}</td>
                        <td style={{ padding: '0.75rem' }}>
                          <span className={`badge ${h.percentage >= 70 ? 'badge-green' : 'badge-amber'}`}>
                            {h.percentage}%
                          </span>
                        </td>
                        <td style={{ padding: '0.75rem', color: 'var(--text-muted)' }}>
                          {new Date(h.completed_at).toLocaleDateString()}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </>
      )}

      {/* Create Quiz Modal */}
      {createModalOpen && (
        <Modal
          isOpen={createModalOpen}
          onClose={generating ? undefined : () => setCreateModalOpen(false)}
          title="Generate AI Practice Quiz"
          footer={
            <>
              <button
                className="btn btn-secondary"
                onClick={() => setCreateModalOpen(false)}
                disabled={generating}
              >
                Cancel
              </button>
              <button
                className="btn btn-primary"
                onClick={handleCreateQuiz}
                disabled={generating || !selectedBookId}
              >
                <Sparkles size={16} />
                <span>{generating ? 'Generating Quiz...' : 'Generate Quiz'}</span>
              </button>
            </>
          }
        >
          <form onSubmit={handleCreateQuiz} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Select Book</label>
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

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Difficulty Level</label>
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                {['easy', 'medium', 'hard'].map((lvl) => (
                  <button
                    key={lvl}
                    type="button"
                    className={`btn btn-sm ${difficulty === lvl ? 'btn-primary' : 'btn-secondary'}`}
                    style={{ flex: 1, textTransform: 'capitalize' }}
                    onClick={() => setDifficulty(lvl)}
                  >
                    {lvl}
                  </button>
                ))}
              </div>
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Number of Questions (3 - 15)</label>
              <input
                type="number"
                className="input-text"
                min={3}
                max={15}
                value={numQuestions}
                onChange={(e) => setNumQuestions(parseInt(e.target.value, 10) || 5)}
              />
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Specific Chapter or Topic (Optional)</label>
              <input
                type="text"
                className="input-text"
                placeholder="e.g. Chapter 2, Neural Networks, Foundations"
                value={topicOrChapter}
                onChange={(e) => setTopicOrChapter(e.target.value)}
              />
            </div>
          </form>
        </Modal>
      )}
    </div>
  );
};

export default QuizzesPage;
