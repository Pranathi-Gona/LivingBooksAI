import React from 'react';
import { Link } from 'react-router-dom';
import { BookX, Home, ArrowLeft } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const NotFoundPage = () => {
  const { isAuthenticated } = useAuth();

  return (
    <div
      style={{
        minHeight: '80vh',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        textAlign: 'center',
        padding: '2rem 1rem',
      }}
    >
      <div
        style={{
          width: 96,
          height: 96,
          borderRadius: '50%',
          backgroundColor: 'var(--border-subtle)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'var(--text-muted)',
          marginBottom: '1.5rem',
        }}
      >
        <BookX size={48} />
      </div>

      <span
        style={{
          fontSize: '0.875rem',
          fontWeight: 700,
          color: '#2563eb',
          letterSpacing: '0.08em',
          textTransform: 'uppercase',
          marginBottom: '0.5rem',
        }}
      >
        404 &bull; Error
      </span>

      <h1
        className="serif-heading"
        style={{
          fontSize: '2.5rem',
          fontWeight: 800,
          color: 'var(--text-primary)',
          marginBottom: '0.75rem',
        }}
      >
        Page Not Found
      </h1>

      <p
        style={{
          maxWidth: '480px',
          color: 'var(--text-secondary)',
          fontSize: '1rem',
          lineHeight: 1.6,
          marginBottom: '2rem',
        }}
      >
        The page you are looking for might have been removed, had its name changed, or is temporarily unavailable in your reading session.
      </p>

      <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap', justifyContent: 'center' }}>
        <Link
          to={isAuthenticated ? '/dashboard' : '/'}
          className="btn btn-primary"
          style={{ display: 'inline-flex', alignItems: 'center', gap: '0.5rem', padding: '0.625rem 1.25rem' }}
        >
          <Home size={18} />
          {isAuthenticated ? 'Back to Dashboard' : 'Back to Home'}
        </Link>
        {isAuthenticated && (
          <Link
            to="/library"
            className="btn btn-secondary"
            style={{ display: 'inline-flex', alignItems: 'center', gap: '0.5rem', padding: '0.625rem 1.25rem' }}
          >
            <ArrowLeft size={18} />
            Explore Library
          </Link>
        )}
      </div>
    </div>
  );
};

export default NotFoundPage;
