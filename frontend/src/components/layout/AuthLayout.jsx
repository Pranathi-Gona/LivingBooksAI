import React from 'react';
import { Outlet, Navigate, Link } from 'react-router-dom';
import { BookOpen } from 'lucide-react';
import { useAuth } from '../../context/AuthContext';

export const AuthLayout = () => {
  const { isAuthenticated } = useAuth();

  if (isAuthenticated) {
    return <Navigate to="/dashboard" replace />;
  }

  return (
    <div
      style={{
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
        padding: '2rem 1rem',
        backgroundColor: 'var(--bg-app)',
      }}
    >
      <div style={{ marginBottom: '2rem', textAlign: 'center' }}>
        <Link to="/" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.75rem' }}>
          <div
            style={{
              width: 44,
              height: 44,
              borderRadius: 12,
              background: '#2563eb',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: '#fff',
              boxShadow: 'var(--shadow-md)',
            }}
          >
            <BookOpen size={24} />
          </div>
          <div style={{ textAlign: 'left' }}>
            <h2 className="serif-heading" style={{ fontSize: '1.4rem', fontWeight: 800 }}>LivingBooks AI</h2>
            <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', letterSpacing: '0.04em' }}>
              Intelligent eBook Learning
            </div>
          </div>
        </Link>
      </div>

      <div
        className="card"
        style={{
          width: '100%',
          maxWidth: '440px',
          boxShadow: 'var(--shadow-xl)',
          padding: '2rem',
        }}
      >
        <Outlet />
      </div>

      <footer style={{ marginTop: '2rem', textAlign: 'center', fontSize: '0.8rem', color: 'var(--text-muted)' }}>
        LivingBooks AI &copy; {new Date().getFullYear()} &bull; Intelligent eBook Learning & Personal Knowledge Platform
      </footer>
    </div>
  );
};

export default AuthLayout;
