import React, { useState, useEffect } from 'react';
import { Link, useOutletContext } from 'react-router-dom';
import {
  BookOpen,
  CheckCircle,
  Clock,
  Flame,
  Upload,
  Library,
  FileText,
  MessageSquare,
  HelpCircle,
  Layers,
  ArrowRight,
  TrendingUp,
  Sparkles,
  BookMarked,
  Award,
} from 'lucide-react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from 'recharts';
import { useAuth } from '../context/AuthContext';
import { analyticsAPI } from '../services/api';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';

const CATEGORY_COLORS = ['#2563eb', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#06b6d4'];

export const DashboardPage = () => {
  const { user } = useAuth();
  const { onOpenUpload } = useOutletContext() || {};
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  const fetchDashboard = async () => {
    try {
      const res = await analyticsAPI.getDashboard();
      setData(res.data);
    } catch (err) {
      console.error('Error fetching dashboard analytics:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
    const handleUploaded = () => fetchDashboard();
    window.addEventListener('livingbooks:book_uploaded', handleUploaded);
    return () => window.removeEventListener('livingbooks:book_uploaded', handleUploaded);
  }, []);

  const getGreeting = () => {
    const hour = new Date().getHours();
    if (hour < 12) return 'Good morning';
    if (hour < 18) return 'Good afternoon';
    return 'Good evening';
  };

  if (loading) {
    return <LoadingSpinner message="Loading your personal dashboard..." />;
  }

  const hasBooks = data && data.total_books > 0;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Top Greeting & Quick Action Banner */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '1rem',
        }}
      >
        <div>
          <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>
            {getGreeting()}, {user?.full_name?.split(' ')[0] || 'Reader'}
          </h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
            Here is your reading progress, active learning modules, and retention insights.
          </p>
        </div>

        <div style={{ display: 'flex', gap: '0.75rem' }}>
          <button className="btn btn-primary" onClick={onOpenUpload}>
            <Upload size={16} />
            <span>Upload New Book</span>
          </button>
          <Link to="/library" className="btn btn-secondary">
            <Library size={16} />
            <span>My Library</span>
          </Link>
        </div>
      </div>

      {/* KPI Stats Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(210px, 1fr))', gap: '1.25rem' }}>
        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#eff6ff', color: '#2563eb' }}>
            <BookOpen size={24} />
          </div>
          <div>
            <div className="stat-value">{data?.total_books || 0}</div>
            <div className="stat-label">Total Books in Library</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#ecfdf5', color: '#10b981' }}>
            <CheckCircle size={24} />
          </div>
          <div>
            <div className="stat-value">{data?.books_completed || 0}</div>
            <div className="stat-label">Books Completed</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#fffbeb', color: '#f59e0b' }}>
            <Flame size={24} />
          </div>
          <div>
            <div className="stat-value">{data?.reading_streak_days || 0} days</div>
            <div className="stat-label">Current Reading Streak</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#f5f3ff', color: '#8b5cf6' }}>
            <Clock size={24} />
          </div>
          <div>
            <div className="stat-value">{data?.total_reading_time_minutes || 0} min</div>
            <div className="stat-label">Total Time Read</div>
          </div>
        </div>
      </div>

      {/* Quick Learning Shortcuts */}
      <div
        className="card"
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '1rem',
          backgroundColor: 'var(--bg-card)',
          padding: '1rem 1.5rem',
        }}
      >
        <div style={{ fontSize: '0.9rem', fontWeight: 600, color: 'var(--text-secondary)' }}>
          Quick Learning Tools:
        </div>
        <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap' }}>
          <Link to="/chat" className="btn btn-secondary btn-sm">
            <MessageSquare size={14} style={{ color: '#2563eb' }} />
            <span>Ask Your Book</span>
          </Link>
          <Link to="/summaries" className="btn btn-secondary btn-sm">
            <FileText size={14} style={{ color: '#10b981' }} />
            <span>Generate Summary</span>
          </Link>
          <Link to="/quizzes" className="btn btn-secondary btn-sm">
            <HelpCircle size={14} style={{ color: '#f59e0b' }} />
            <span>Practice Quiz</span>
          </Link>
          <Link to="/flashcards" className="btn btn-secondary btn-sm">
            <Layers size={14} style={{ color: '#8b5cf6' }} />
            <span>Review Flashcards</span>
          </Link>
          <Link to="/notes" className="btn btn-secondary btn-sm">
            <BookMarked size={14} style={{ color: '#ec4899' }} />
            <span>Notes ({data?.total_notes || 0})</span>
          </Link>
        </div>
      </div>

      {!hasBooks ? (
        <EmptyState
          title="Your Library is Empty"
          description="Upload your first PDF textbook or eBook to begin reading, asking questions, and generating AI summaries."
          action={
            <button className="btn btn-primary" onClick={onOpenUpload}>
              <Upload size={16} />
              <span>Upload Your First Book</span>
            </button>
          }
        />
      ) : (
        <>
          {/* Continue Reading Section */}
          <div>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <h2 className="serif-heading" style={{ fontSize: '1.35rem' }}>Continue Reading</h2>
              <Link to="/library" style={{ fontSize: '0.85rem', color: 'var(--accent)', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '0.3rem' }}>
                View All Books <ArrowRight size={14} />
              </Link>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.25rem' }}>
              {data.continue_reading.map((book) => (
                <div key={book.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                  <div>
                    <div style={{ display: 'flex', alignItems: 'flex-start', gap: '0.85rem', marginBottom: '0.85rem' }}>
                      <div
                        style={{
                          width: 50,
                          height: 70,
                          backgroundColor: '#f1f5f9',
                          borderRadius: '4px',
                          display: 'flex',
                          alignItems: 'center',
                          justifyContent: 'center',
                          overflow: 'hidden',
                          flexShrink: 0,
                          border: '1px solid var(--border-color)',
                        }}
                      >
                        {book.cover_image_path ? (
                          <img
                            src={`/api/reader/books/${book.id}/cover`}
                            alt={book.title}
                            style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                          />
                        ) : (
                          <BookOpen size={24} style={{ color: 'var(--text-muted)' }} />
                        )}
                      </div>
                      <div style={{ overflow: 'hidden' }}>
                        <h4
                          style={{
                            fontSize: '0.95rem',
                            fontWeight: 700,
                            whiteSpace: 'nowrap',
                            overflow: 'hidden',
                            textOverflow: 'ellipsis',
                            marginBottom: '0.2rem',
                          }}
                        >
                          {book.title}
                        </h4>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginBottom: '0.4rem' }}>
                          {book.author}
                        </div>
                        <span className="badge badge-blue" style={{ fontSize: '0.7rem' }}>
                          Page {book.current_page} of {book.total_pages}
                        </span>
                      </div>
                    </div>

                    {/* Progress Bar */}
                    <div style={{ marginTop: '0.5rem' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.25rem' }}>
                        <span>Progress</span>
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

                  <div style={{ marginTop: '1.25rem', display: 'flex', gap: '0.5rem' }}>
                    <Link
                      to={`/reader/${book.id}`}
                      className="btn btn-primary btn-sm"
                      style={{ flex: 1 }}
                    >
                      Continue Reading
                    </Link>
                    <Link
                      to={`/chat?book_id=${book.id}`}
                      className="btn btn-secondary btn-sm"
                      title="Ask questions about this book"
                    >
                      <MessageSquare size={14} />
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Analytics Charts Grid */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: '1.5rem' }}>
            {/* Reading Activity BarChart */}
            <div className="card">
              <div className="card-header">
                <div>
                  <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Reading Time (Past 7 Days)</h3>
                  <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Minutes spent actively reading in the platform</p>
                </div>
                <Clock size={18} style={{ color: 'var(--accent)' }} />
              </div>

              <div style={{ width: '100%', height: 220 }}>
                {data.reading_timeline?.some((t) => t.minutes > 0) ? (
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={data.reading_timeline}>
                      <XAxis dataKey="date" stroke="#94a3b8" fontSize={12} />
                      <YAxis stroke="#94a3b8" fontSize={12} unit="m" />
                      <Tooltip
                        contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: 8, color: '#fff' }}
                        formatter={(val) => [`${val} minutes`, 'Reading Time']}
                      />
                      <Bar dataKey="minutes" fill="#2563eb" radius={[4, 4, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                ) : (
                  <div style={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'var(--text-muted)', fontSize: '0.875rem' }}>
                    No reading sessions recorded this week. Open a book to start tracking!
                  </div>
                )}
              </div>
            </div>

            {/* Category Breakdown PieChart */}
            <div className="card">
              <div className="card-header">
                <div>
                  <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Library Categories</h3>
                  <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Distribution of topics in your library</p>
                </div>
                <TrendingUp size={18} style={{ color: 'var(--success)' }} />
              </div>

              <div style={{ width: '100%', height: 220, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                {data.category_distribution && data.category_distribution.length > 0 ? (
                  <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                      <Pie
                        data={data.category_distribution}
                        dataKey="count"
                        nameKey="name"
                        cx="50%"
                        cy="50%"
                        outerRadius={75}
                        label={({ name, percent }) => `${name} (${(percent * 100).toFixed(0)}%)`}
                      >
                        {data.category_distribution.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={CATEGORY_COLORS[index % CATEGORY_COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                ) : (
                  <div style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
                    No categories assigned yet.
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Recent Summaries & Quizzes Columns */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(350px, 1fr))', gap: '1.5rem' }}>
            {/* Recent Summaries */}
            <div className="card">
              <div className="card-header">
                <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Recent Summaries</h3>
                <Link to="/summaries" style={{ fontSize: '0.8rem', color: 'var(--accent)', fontWeight: 600 }}>
                  View All
                </Link>
              </div>

              {data.recent_summaries && data.recent_summaries.length > 0 ? (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                  {data.recent_summaries.map((s) => (
                    <div
                      key={s.id}
                      style={{
                        padding: '0.75rem 1rem',
                        backgroundColor: 'var(--bg-app)',
                        borderRadius: 'var(--radius-md)',
                        border: '1px solid var(--border-color)',
                      }}
                    >
                      <div style={{ fontSize: '0.9rem', fontWeight: 600, marginBottom: '0.2rem' }}>
                        {s.title}
                      </div>
                      <div style={{ fontSize: '0.775rem', color: 'var(--text-muted)', display: 'flex', justifyContent: 'space-between' }}>
                        <span>{s.book_title}</span>
                        <span className="badge badge-gray" style={{ fontSize: '0.7rem' }}>{s.summary_type}</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', textAlign: 'center', padding: '1.5rem 0' }}>
                  No summaries generated yet.
                </p>
              )}
            </div>

            {/* Recent Quiz Scores */}
            <div className="card">
              <div className="card-header">
                <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Recent Quiz Performance</h3>
                <Link to="/quizzes" style={{ fontSize: '0.8rem', color: 'var(--accent)', fontWeight: 600 }}>
                  View All
                </Link>
              </div>

              {data.recent_quiz_results && data.recent_quiz_results.length > 0 ? (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                  {data.recent_quiz_results.map((q, idx) => (
                    <div
                      key={idx}
                      style={{
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'space-between',
                        padding: '0.75rem 1rem',
                        backgroundColor: 'var(--bg-app)',
                        borderRadius: 'var(--radius-md)',
                        border: '1px solid var(--border-color)',
                      }}
                    >
                      <div>
                        <div style={{ fontSize: '0.875rem', fontWeight: 600 }}>{q.title}</div>
                        <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{q.date}</div>
                      </div>
                      <div
                        className={`badge ${q.percentage >= 70 ? 'badge-green' : 'badge-amber'}`}
                        style={{ fontSize: '0.8rem' }}
                      >
                        <Award size={13} />
                        <span>{q.score}/{q.total} ({q.percentage}%)</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', textAlign: 'center', padding: '1.5rem 0' }}>
                  No quizzes taken yet. Test yourself on any book!
                </p>
              )}
            </div>
          </div>

          {/* Book Recommendations */}
          {data.recommendations && data.recommendations.length > 0 && (
            <div className="card">
              <div className="card-header">
                <div>
                  <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Personalized Recommendations</h3>
                  <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Recommended readings based on your library activity and interests</p>
                </div>
                <Sparkles size={18} style={{ color: 'var(--accent)' }} />
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '1rem' }}>
                {data.recommendations.map((rec) => (
                  <div
                    key={rec.id}
                    style={{
                      padding: '1rem',
                      backgroundColor: 'var(--bg-app)',
                      border: '1px solid var(--border-color)',
                      borderRadius: 'var(--radius-md)',
                      display: 'flex',
                      flexDirection: 'column',
                      justifyContent: 'space-between',
                    }}
                  >
                    <div>
                      <h4 style={{ fontSize: '0.925rem', marginBottom: '0.2rem' }}>{rec.title}</h4>
                      <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginBottom: '0.5rem' }}>By {rec.author}</div>
                      <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', lineHeight: 1.5 }}>{rec.reason}</p>
                    </div>
                    <div style={{ marginTop: '0.85rem' }}>
                      <Link to={`/reader/${rec.id}`} className="btn btn-secondary btn-sm" style={{ width: '100%' }}>
                        Read Book
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
};

export default DashboardPage;
