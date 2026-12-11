import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import {
  ArrowLeft,
  Award,
  CheckCircle2,
  XCircle,
  HelpCircle,
  RotateCcw,
  BookOpen,
  ChevronRight,
  ChevronLeft,
} from 'lucide-react';
import { quizzesAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';

export const QuizTakePage = () => {
  const { id, quizId: paramQuizId } = useParams();
  const quizId = parseInt(id || paramQuizId, 10);
  const navigate = useNavigate();
  const { showToast } = useToast();

  const [quiz, setQuiz] = useState(null);
  const [loading, setLoading] = useState(true);
  const [userAnswers, setUserAnswers] = useState({}); // questionId -> selectedOptionIndex
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState(null); // Result response post-submission
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);

  useEffect(() => {
    quizzesAPI.getQuiz(quizId)
      .then((res) => {
        setQuiz(res.data);
      })
      .catch((err) => {
        console.error('Error loading quiz:', err);
        showToast('Could not load quiz questions.', 'error');
      })
      .finally(() => setLoading(false));
  }, [quizId, showToast]);

  const handleSelectOption = (questionId, optionIndex) => {
    if (result) return; // Prevent change after submission
    setUserAnswers((prev) => ({
      ...prev,
      [questionId]: optionIndex,
    }));
  };

  const handleSubmit = async () => {
    const questions = quiz.questions || [];
    const answeredCount = Object.keys(userAnswers).length;

    if (answeredCount < questions.length) {
      if (!window.confirm(`You answered ${answeredCount} of ${questions.length} questions. Submit anyway?`)) {
        return;
      }
    }

    setSubmitting(true);
    try {
      const res = await quizzesAPI.submitQuiz(quizId, userAnswers);
      setResult(res.data);
      showToast(`Quiz completed! You scored ${res.data.percentage}%`, 'success');
    } catch (err) {
      showToast('Failed to submit answers.', 'error');
    } finally {
      setSubmitting(false);
    }
  };

  const handleRetake = () => {
    setUserAnswers({});
    setResult(null);
    setCurrentQuestionIndex(0);
  };

  if (loading) {
    return <LoadingSpinner message="Preparing your quiz assessment..." />;
  }

  if (!quiz || !quiz.questions || quiz.questions.length === 0) {
    return (
      <div style={{ textAlign: 'center', padding: '4rem' }}>
        <h3>Quiz not found or contains no questions.</h3>
        <Link to="/quizzes" className="btn btn-primary" style={{ marginTop: '1rem' }}>
          Back to Quizzes
        </Link>
      </div>
    );
  }

  const questions = result ? result.questions : quiz.questions;
  const currentQ = questions[currentQuestionIndex];
  const isLastQuestion = currentQuestionIndex === questions.length - 1;

  return (
    <div style={{ maxWidth: '800px', margin: '0 auto', display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      {/* Top Header */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <button className="btn btn-secondary btn-sm" onClick={() => navigate('/quizzes')}>
          <ArrowLeft size={16} />
          <span>All Quizzes</span>
        </button>
        <div style={{ textAlign: 'right' }}>
          <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Book: {quiz.book_title}</div>
          <span className="badge badge-blue" style={{ textTransform: 'capitalize' }}>
            {quiz.difficulty} Difficulty
          </span>
        </div>
      </div>

      {/* Quiz Title Banner */}
      <div className="card" style={{ padding: '1.25rem 1.75rem' }}>
        <h1 className="serif-heading" style={{ fontSize: '1.5rem', marginBottom: '0.25rem' }}>{quiz.title}</h1>
        <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)' }}>
          {result ? 'Assessment complete. Review your answers and explanations below.' : `Question ${currentQuestionIndex + 1} of ${questions.length}`}
        </p>

        {/* Progress bar */}
        {!result && (
          <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-app)', borderRadius: 999, marginTop: '0.75rem', overflow: 'hidden' }}>
            <div
              style={{
                height: '100%',
                width: `${((currentQuestionIndex + 1) / questions.length) * 100}%`,
                backgroundColor: 'var(--accent)',
                transition: 'width 250ms ease',
              }}
            />
          </div>
        )}
      </div>

      {/* Post-Submission Score Summary Card */}
      {result && (
        <div
          className="card"
          style={{
            textAlign: 'center',
            padding: '2rem',
            backgroundColor: result.percentage >= 70 ? 'var(--success-bg)' : 'var(--warning-bg)',
            border: `1px solid ${result.percentage >= 70 ? 'var(--success-border)' : 'var(--warning-border)'}`,
          }}
        >
          <div
            style={{
              width: 56,
              height: 56,
              borderRadius: '50%',
              backgroundColor: result.percentage >= 70 ? '#059669' : '#d97706',
              color: '#fff',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              margin: '0 auto 1rem',
            }}
          >
            <Award size={32} />
          </div>
          <h2 style={{ fontSize: '1.8rem', fontWeight: 800, marginBottom: '0.35rem' }}>
            {result.score} / {result.total_questions} Correct ({result.percentage}%)
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.95rem', marginBottom: '1.25rem' }}>
            {result.percentage >= 80
              ? 'Outstanding mastery of this material!'
              : result.percentage >= 60
              ? 'Good progress. Review the detailed explanations below to master missed questions.'
              : 'Keep practicing! Review the source passages and retake this quiz to cement your memory.'}
          </p>
          <div style={{ display: 'flex', justifyContent: 'center', gap: '0.75rem' }}>
            <button className="btn btn-secondary" onClick={handleRetake}>
              <RotateCcw size={16} />
              <span>Retake Quiz</span>
            </button>
            <Link to="/quizzes" className="btn btn-primary">
              Done & Return to Quizzes
            </Link>
          </div>
        </div>
      )}

      {/* Single Question View (When Taking) */}
      {!result && currentQ && (
        <div className="card" style={{ padding: '2rem' }}>
          <h3 style={{ fontSize: '1.2rem', lineHeight: 1.5, marginBottom: '1.5rem', fontWeight: 700 }}>
            {currentQuestionIndex + 1}. {currentQ.question_text}
          </h3>

          {/* Options */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', marginBottom: '2rem' }}>
            {currentQ.options.map((opt, optIdx) => {
              const isSelected = userAnswers[currentQ.id] === optIdx;
              return (
                <button
                  key={optIdx}
                  type="button"
                  onClick={() => handleSelectOption(currentQ.id, optIdx)}
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '1rem',
                    textAlign: 'left',
                    padding: '1rem 1.25rem',
                    borderRadius: 'var(--radius-md)',
                    border: `1.5px solid ${isSelected ? 'var(--accent)' : 'var(--border-color)'}`,
                    backgroundColor: isSelected ? 'var(--accent-light)' : 'var(--bg-card)',
                    fontSize: '0.95rem',
                    color: isSelected ? 'var(--accent)' : 'var(--text-main)',
                    fontWeight: isSelected ? 600 : 400,
                    cursor: 'pointer',
                    transition: 'all 150ms ease',
                  }}
                >
                  <span
                    style={{
                      width: 26,
                      height: 26,
                      borderRadius: '50%',
                      border: `1.5px solid ${isSelected ? 'var(--accent)' : '#94a3b8'}`,
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontSize: '0.8rem',
                      fontWeight: 700,
                      backgroundColor: isSelected ? 'var(--accent)' : 'transparent',
                      color: isSelected ? '#fff' : '#64748b',
                      flexShrink: 0,
                    }}
                  >
                    {String.fromCharCode(65 + optIdx)}
                  </span>
                  <span>{opt}</span>
                </button>
              );
            })}
          </div>

          {/* Question Stepper Controls */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid var(--border-color)', paddingTop: '1.25rem' }}>
            <button
              className="btn btn-secondary btn-sm"
              onClick={() => setCurrentQuestionIndex((i) => Math.max(0, i - 1))}
              disabled={currentQuestionIndex === 0}
            >
              <ChevronLeft size={16} />
              <span>Previous</span>
            </button>

            {isLastQuestion ? (
              <button
                className="btn btn-primary"
                onClick={handleSubmit}
                disabled={submitting}
              >
                <span>{submitting ? 'Scoring Answers...' : 'Submit Quiz'}</span>
              </button>
            ) : (
              <button
                className="btn btn-primary btn-sm"
                onClick={() => setCurrentQuestionIndex((i) => Math.min(questions.length - 1, i + 1))}
              >
                <span>Next Question</span>
                <ChevronRight size={16} />
              </button>
            )}
          </div>
        </div>
      )}

      {/* Review Mode (All questions with explanations) */}
      {result && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          <h3 className="serif-heading" style={{ fontSize: '1.3rem' }}>Detailed Answer Review</h3>
          {result.questions.map((q, idx) => {
            const userChoice = result.user_answers[q.id];
            const isCorrect = userChoice === q.correct_option_index;

            return (
              <div
                key={q.id}
                className="card"
                style={{
                  borderLeft: `5px solid ${isCorrect ? 'var(--success)' : 'var(--danger)'}`,
                  padding: '1.5rem',
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.75rem' }}>
                  <span style={{ fontSize: '0.8rem', fontWeight: 700, color: 'var(--text-muted)' }}>
                    QUESTION {idx + 1}
                  </span>
                  <span className={`badge ${isCorrect ? 'badge-green' : 'badge-amber'}`}>
                    {isCorrect ? (
                      <>
                        <CheckCircle2 size={13} /> Correct
                      </>
                    ) : (
                      <>
                        <XCircle size={13} /> Incorrect
                      </>
                    )}
                  </span>
                </div>

                <h4 style={{ fontSize: '1.05rem', marginBottom: '1.25rem', lineHeight: 1.4 }}>
                  {q.question_text}
                </h4>

                {/* Options List */}
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', marginBottom: '1.25rem' }}>
                  {q.options.map((opt, optIdx) => {
                    const isUserSelection = userChoice === optIdx;
                    const isCorrectAnswer = q.correct_option_index === optIdx;

                    let bg = 'var(--bg-app)';
                    let border = 'var(--border-color)';
                    let textCol = 'var(--text-main)';

                    if (isCorrectAnswer) {
                      bg = 'var(--success-bg)';
                      border = 'var(--success-border)';
                      textCol = '#065f46';
                    } else if (isUserSelection && !isCorrect) {
                      bg = 'var(--danger-bg)';
                      border = 'var(--danger-border)';
                      textCol = '#991b1b';
                    }

                    return (
                      <div
                        key={optIdx}
                        style={{
                          padding: '0.75rem 1rem',
                          borderRadius: 'var(--radius-md)',
                          backgroundColor: bg,
                          border: `1px solid ${border}`,
                          color: textCol,
                          display: 'flex',
                          alignItems: 'center',
                          justifyContent: 'space-between',
                          fontSize: '0.9rem',
                        }}
                      >
                        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                          <span style={{ fontWeight: 700 }}>{String.fromCharCode(65 + optIdx)}.</span>
                          <span>{opt}</span>
                        </div>
                        {isCorrectAnswer && <CheckCircle2 size={16} style={{ color: 'var(--success)' }} />}
                        {isUserSelection && !isCorrect && <XCircle size={16} style={{ color: 'var(--danger)' }} />}
                      </div>
                    );
                  })}
                </div>

                {/* Explanation Box */}
                {q.explanation && (
                  <div
                    style={{
                      padding: '0.85rem 1rem',
                      backgroundColor: 'var(--bg-app)',
                      borderRadius: 'var(--radius-md)',
                      fontSize: '0.85rem',
                      lineHeight: 1.6,
                      color: 'var(--text-secondary)',
                      border: '1px solid var(--border-color)',
                    }}
                  >
                    <strong>Explanation:</strong> {q.explanation}
                    {q.source_page && (
                      <div style={{ marginTop: '0.4rem', color: 'var(--accent)', fontWeight: 600 }}>
                        Reference: Page {q.source_page}
                      </div>
                    )}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

export default QuizTakePage;
