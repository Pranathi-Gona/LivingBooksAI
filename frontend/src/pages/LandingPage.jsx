import React from 'react';
import { Link } from 'react-router-dom';
import {
  BookOpen,
  Sparkles,
  MessageSquare,
  HelpCircle,
  Layers,
  Bookmark,
  TrendingUp,
  ArrowRight,
  CheckCircle2,
  BrainCircuit,
  FileText,
  Search,
} from 'lucide-react';

export const LandingPage = () => {
  return (
    <div style={{ backgroundColor: 'var(--bg-app)', minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      {/* Navigation Bar */}
      <nav
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '1.25rem 2.5rem',
          backgroundColor: 'var(--bg-card)',
          borderBottom: '1px solid var(--border-color)',
          position: 'sticky',
          top: 0,
          zIndex: 50,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <div
            style={{
              width: 38,
              height: 38,
              borderRadius: 10,
              background: '#2563eb',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: '#fff',
            }}
          >
            <BookOpen size={22} />
          </div>
          <div>
            <span style={{ fontSize: '1.25rem', fontWeight: 800, color: 'var(--text-main)', letterSpacing: '-0.02em' }}>
              LivingBooks AI
            </span>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '1.5rem' }}>
          <a href="#features" style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', fontWeight: 500 }}>
            Features
          </a>
          <a href="#how-it-works" style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', fontWeight: 500 }}>
            How It Works
          </a>
          <a href="#benefits" style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', fontWeight: 500 }}>
            Benefits
          </a>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <Link to="/login" className="btn btn-secondary btn-sm">
            Log In
          </Link>
          <Link to="/register" className="btn btn-primary btn-sm">
            Get Started
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <section
        style={{
          padding: '5rem 2rem 4rem',
          textAlign: 'center',
          maxWidth: '1000px',
          margin: '0 auto',
        }}
      >
        <div
          className="badge badge-blue"
          style={{ marginBottom: '1.5rem', padding: '0.4rem 1rem', fontSize: '0.85rem' }}
        >
          <Sparkles size={14} />
          <span>Intelligent eBook Learning & Personal Knowledge Platform</span>
        </div>

        <h1
          className="serif-heading"
          style={{
            fontSize: '3.2rem',
            lineHeight: 1.2,
            marginBottom: '1.5rem',
            color: 'var(--text-main)',
          }}
        >
          Transform Ordinary PDF Books Into <span style={{ color: '#2563eb' }}>Living Conversations</span>
        </h1>

        <p
          style={{
            fontSize: '1.2rem',
            color: 'var(--text-secondary)',
            maxWidth: '750px',
            margin: '0 auto 2.5rem',
            lineHeight: 1.7,
          }}
        >
          Upload your textbooks and eBooks. Ask questions directly to your documents, extract structured summaries, generate instant practice quizzes, and master complex ideas with AI.
        </p>

        <div style={{ display: 'flex', justifyContent: 'center', gap: '1rem', flexWrap: 'wrap' }}>
          <Link to="/register" className="btn btn-primary btn-lg" style={{ gap: '0.6rem' }}>
            <span>Start Learning for Free</span>
            <ArrowRight size={18} />
          </Link>
          <a href="#features" className="btn btn-secondary btn-lg">
            Explore Features
          </a>
        </div>
      </section>

      {/* Features Overview */}
      <section id="features" style={{ padding: '4rem 2rem', backgroundColor: 'var(--bg-card)', borderTop: '1px solid var(--border-color)', borderBottom: '1px solid var(--border-color)' }}>
        <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
          <div style={{ textAlign: 'center', marginBottom: '3.5rem' }}>
            <h2 className="serif-heading" style={{ fontSize: '2.2rem', marginBottom: '0.75rem' }}>
              Engineered for Deep Reading & High Retention
            </h2>
            <p style={{ color: 'var(--text-muted)', fontSize: '1.05rem', maxWidth: '600px', margin: '0 auto' }}>
              Everything a student or lifelong learner needs to turn reading into active understanding.
            </p>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '2rem' }}>
            {/* Feature 1 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <BookOpen size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>Personal eBook Library</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Upload standard PDF books. Organize by category, search by title or author, track reading progress, and read online in our custom PDF reader.
              </p>
            </div>

            {/* Feature 2 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <FileText size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>AI Book Summarization</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Generate full book overviews, chapter analyses, concise bullet points, or high-yield key takeaways. Saved summaries persist securely in MySQL.
              </p>
            </div>

            {/* Feature 3 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <MessageSquare size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>Ask Your Book (Doc Q&A)</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Engage in conversational Q&A grounded strictly in the book’s text with semantic retrieval. Includes page citations so you always know where facts originate.
              </p>
            </div>

            {/* Feature 4 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <HelpCircle size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>AI Quizzes & Scoring</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Test your comprehension with custom multiple-choice quizzes across easy, medium, and hard levels. Answers are securely checked and scored on the server.
              </p>
            </div>

            {/* Feature 5 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <Layers size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>Interactive Flashcards</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Generate flashcards automatically or create them manually. Practice with flip-card interactions and track cards marked as Known or Needing Revision.
              </p>
            </div>

            {/* Feature 6 */}
            <div className="card" style={{ padding: '2rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: 12, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1.25rem' }}>
                <TrendingUp size={24} />
              </div>
              <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>Learning Analytics</h3>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', lineHeight: 1.6 }}>
                Monitor your reading streaks, total reading time, quiz performance curves, and personalized book recommendations calculated from real database records.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" style={{ padding: '4.5rem 2rem', maxWidth: '1100px', margin: '0 auto' }}>
        <div style={{ textAlign: 'center', marginBottom: '3rem' }}>
          <h2 className="serif-heading" style={{ fontSize: '2.2rem', marginBottom: '0.75rem' }}>
            How LivingBooks AI Works
          </h2>
          <p style={{ color: 'var(--text-muted)', fontSize: '1rem' }}>
            A four-step seamless journey from PDF document to mastery.
          </p>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '1.5rem', textAlign: 'center' }}>
          <div style={{ padding: '1.5rem' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 900, color: 'var(--accent)', marginBottom: '0.5rem' }}>01</div>
            <h4 style={{ marginBottom: '0.5rem' }}>Upload PDF</h4>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>Secure document processing validates pages and extracts text into structured chunks.</p>
          </div>

          <div style={{ padding: '1.5rem' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 900, color: 'var(--accent)', marginBottom: '0.5rem' }}>02</div>
            <h4 style={{ marginBottom: '0.5rem' }}>Read & Highlight</h4>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>Read in our online viewer, save bookmarks, and highlight difficult concepts on the fly.</p>
          </div>

          <div style={{ padding: '1.5rem' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 900, color: 'var(--accent)', marginBottom: '0.5rem' }}>03</div>
            <h4 style={{ marginBottom: '0.5rem' }}>Interact With AI</h4>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>Ask questions, generate key takeaway summaries, and receive step-by-step concept explanations.</p>
          </div>

          <div style={{ padding: '1.5rem' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 900, color: 'var(--accent)', marginBottom: '0.5rem' }}>04</div>
            <h4 style={{ marginBottom: '0.5rem' }}>Retain & Review</h4>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>Take quizzes, flip flashcards, review saved notes, and watch your reading streak grow.</p>
          </div>
        </div>
      </section>

      {/* Benefits Section */}
      <section id="benefits" style={{ padding: '4rem 2rem', backgroundColor: 'var(--bg-card)', borderTop: '1px solid var(--border-color)' }}>
        <div style={{ maxWidth: '900px', margin: '0 auto', textAlign: 'center' }}>
          <h2 className="serif-heading" style={{ fontSize: '2rem', marginBottom: '1rem' }}>
            Built Specifically for Students & Lifelong Readers
          </h2>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '1.5rem', textAlign: 'left', marginTop: '2.5rem' }}>
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <CheckCircle2 size={20} style={{ color: 'var(--success)', flexShrink: 0, marginTop: 2 }} />
              <div>
                <strong>Zero Knowledge Silos:</strong> All your books, notes, highlights, and flashcards organized together in MySQL.
              </div>
            </div>
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <CheckCircle2 size={20} style={{ color: 'var(--success)', flexShrink: 0, marginTop: 2 }} />
              <div>
                <strong>Grounded Answers:</strong> No fabricated page references. The AI strictly respects your document’s content.
              </div>
            </div>
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <CheckCircle2 size={20} style={{ color: 'var(--success)', flexShrink: 0, marginTop: 2 }} />
              <div>
                <strong>Active Recall Ready:</strong> Turn any textbook into questions, answers, and spaced repetition cards in seconds.
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer style={{ marginTop: 'auto', padding: '2.5rem 2rem', backgroundColor: '#0f172a', color: '#94a3b8', borderTop: '1px solid rgba(255,255,255,0.08)' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto', display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <div style={{ width: 28, height: 28, borderRadius: 6, background: '#2563eb', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#fff' }}>
              <BookOpen size={16} />
            </div>
            <span style={{ fontWeight: 700, color: '#fff' }}>LivingBooks AI</span>
          </div>
          <div style={{ fontSize: '0.85rem' }}>
            LivingBooks AI &copy; {new Date().getFullYear()} &bull; Intelligent eBook Learning & Personal Knowledge Platform
          </div>
        </div>
      </footer>
    </div>
  );
};

export default LandingPage;
