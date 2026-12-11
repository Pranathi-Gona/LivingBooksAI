import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  BarChart2,
  Clock,
  Flame,
  Award,
  Layers,
  BookOpen,
  CheckCircle,
  TrendingUp,
  Sparkles,
  BookMarked,
  FileText,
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
  LineChart,
  Line,
} from 'recharts';
import { analyticsAPI } from '../services/api';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';

const CATEGORY_COLORS = ['#2563eb', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#06b6d4'];

export const AnalyticsPage = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    analyticsAPI.getDashboard()
      .then((res) => setData(res.data))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <LoadingSpinner message="Calculating your reading analytics..." />;
  }

  if (!data || data.total_books === 0) {
    return (
      <EmptyState
        icon={BarChart2}
        title="No Learning Data Recorded"
        description="Upload a book and start reading or taking quizzes to visualize your learning activity."
        action={
          <Link to="/library" className="btn btn-primary">
            Upload Your First Book
          </Link>
        }
      />
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Top Header */}
      <div>
        <h1 className="serif-heading" style={{ fontSize: '1.85rem' }}>Learning Analytics & Insights</h1>
        <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>
          Quantitative tracking of your reading frequency, quiz scores, and memory retention progress.
        </p>
      </div>

      {/* KPI Stats Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(210px, 1fr))', gap: '1.25rem' }}>
        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#eff6ff', color: '#2563eb' }}>
            <Clock size={24} />
          </div>
          <div>
            <div className="stat-value">{data.total_reading_time_minutes} min</div>
            <div className="stat-label">Logged Reading Time</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#fffbeb', color: '#f59e0b' }}>
            <Flame size={24} />
          </div>
          <div>
            <div className="stat-value">{data.reading_streak_days} days</div>
            <div className="stat-label">Active Reading Streak</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#ecfdf5', color: '#10b981' }}>
            <Award size={24} />
          </div>
          <div>
            <div className="stat-value">{data.average_quiz_score}%</div>
            <div className="stat-label">Avg Quiz Score ({data.total_quizzes_taken} taken)</div>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: '#f5f3ff', color: '#8b5cf6' }}>
            <Layers size={24} />
          </div>
          <div>
            <div className="stat-value">{data.flashcards_known} / {data.total_flashcards}</div>
            <div className="stat-label">Flashcards Mastered</div>
          </div>
        </div>
      </div>

      {/* Charts Section */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(420px, 1fr))', gap: '1.5rem' }}>
        {/* Reading Minutes Over Time */}
        <div className="card">
          <div className="card-header">
            <div>
              <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Daily Reading Time (Minutes)</h3>
              <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Recorded active reading sessions over the last 7 days</p>
            </div>
            <Clock size={18} style={{ color: 'var(--accent)' }} />
          </div>

          <div style={{ width: '100%', height: 260 }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.reading_timeline}>
                <XAxis dataKey="date" stroke="#94a3b8" fontSize={12} />
                <YAxis stroke="#94a3b8" fontSize={12} unit="m" />
                <Tooltip
                  contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: 8, color: '#fff' }}
                  formatter={(val) => [`${val} min`, 'Time']}
                />
                <Bar dataKey="minutes" fill="#2563eb" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Category Distribution */}
        <div className="card">
          <div className="card-header">
            <div>
              <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Reading Topics & Categories</h3>
              <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Knowledge domain distribution in your library</p>
            </div>
            <TrendingUp size={18} style={{ color: 'var(--success)' }} />
          </div>

          <div style={{ width: '100%', height: 260, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            {data.category_distribution && data.category_distribution.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={data.category_distribution}
                    dataKey="count"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    outerRadius={90}
                    label={({ name, count }) => `${name}: ${count}`}
                  >
                    {data.category_distribution.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={CATEGORY_COLORS[index % CATEGORY_COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <div style={{ color: 'var(--text-muted)' }}>No category data available.</div>
            )}
          </div>
        </div>
      </div>

      {/* Spaced Repetition Mastery & Recommendations */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(420px, 1fr))', gap: '1.5rem' }}>
        {/* Memory Retention Progress */}
        <div className="card">
          <div className="card-header">
            <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Spaced Repetition Flashcard Progress</h3>
            <Layers size={18} style={{ color: '#8b5cf6' }} />
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem', marginBottom: '0.35rem' }}>
                <span style={{ fontWeight: 600, color: 'var(--success)' }}>Known & Mastered</span>
                <span>{data.flashcards_known} cards</span>
              </div>
              <div style={{ width: '100%', height: 8, backgroundColor: 'var(--bg-app)', borderRadius: 999, overflow: 'hidden' }}>
                <div
                  style={{
                    height: '100%',
                    width: `${data.total_flashcards > 0 ? (data.flashcards_known / data.total_flashcards) * 100 : 0}%`,
                    backgroundColor: 'var(--success)',
                  }}
                />
              </div>
            </div>

            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem', marginBottom: '0.35rem' }}>
                <span style={{ fontWeight: 600, color: 'var(--warning)' }}>Needs Active Revision</span>
                <span>{data.flashcards_needing_revision} cards</span>
              </div>
              <div style={{ width: '100%', height: 8, backgroundColor: 'var(--bg-app)', borderRadius: 999, overflow: 'hidden' }}>
                <div
                  style={{
                    height: '100%',
                    width: `${data.total_flashcards > 0 ? (data.flashcards_needing_revision / data.total_flashcards) * 100 : 0}%`,
                    backgroundColor: 'var(--warning)',
                  }}
                />
              </div>
            </div>

            <div style={{ borderTop: '1px solid var(--border-color)', paddingTop: '1rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
                Total Cards Created: <strong>{data.total_flashcards}</strong>
              </span>
              <Link to="/flashcards" className="btn btn-secondary btn-sm">
                Study Cards
              </Link>
            </div>
          </div>
        </div>

        {/* Personalized Learning Recommendations */}
        <div className="card">
          <div className="card-header">
            <h3 style={{ fontSize: '1.05rem', fontWeight: 700 }}>Personalized Recommendations</h3>
            <Sparkles size={18} style={{ color: 'var(--accent)' }} />
          </div>

          {data.recommendations && data.recommendations.length > 0 ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
              {data.recommendations.map((rec) => (
                <div
                  key={rec.id}
                  style={{
                    padding: '0.85rem',
                    backgroundColor: 'var(--bg-app)',
                    borderRadius: 'var(--radius-md)',
                    border: '1px solid var(--border-color)',
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.2rem' }}>
                    <div style={{ fontSize: '0.9rem', fontWeight: 700 }}>{rec.title}</div>
                    <Link to={`/reader/${rec.id}`} className="btn btn-secondary btn-sm" style={{ padding: '0.2rem 0.5rem', fontSize: '0.75rem' }}>
                      Read
                    </Link>
                  </div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>
                    Author: {rec.author} &bull; Category: {rec.category}
                  </div>
                  <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>{rec.reason}</div>
                </div>
              ))}
            </div>
          ) : (
            <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', textAlign: 'center', padding: '2rem 0' }}>
              Upload more books to receive customized learning suggestions.
            </p>
          )}
        </div>
      </div>
    </div>
  );
};

export default AnalyticsPage;
