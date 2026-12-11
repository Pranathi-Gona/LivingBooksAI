import React from 'react';

export const LoadingSpinner = ({ message = 'Loading...' }) => {
  return (
    <div className="spinner-container">
      <div className="spinner" />
      {message && <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>{message}</p>}
    </div>
  );
};

export default LoadingSpinner;
