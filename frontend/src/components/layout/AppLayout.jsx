import React, { useState } from 'react';
import { Outlet, Navigate } from 'react-router-dom';
import Sidebar from '../common/Sidebar';
import Header from '../common/Header';
import UploadBookModal from '../books/UploadBookModal';
import { useAuth } from '../../context/AuthContext';
import LoadingSpinner from '../common/LoadingSpinner';

export const AppLayout = () => {
  const { isAuthenticated, loading } = useAuth();
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [uploadModalOpen, setUploadModalOpen] = useState(false);

  if (loading) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <LoadingSpinner message="Checking authentication..." />
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return (
    <div className="app-layout">
      <Sidebar isOpen={sidebarOpen} onClose={() => setSidebarOpen(false)} />
      <div className="app-main-content">
        <Header
          onToggleSidebar={() => setSidebarOpen((prev) => !prev)}
          onOpenUpload={() => setUploadModalOpen(true)}
        />
        <main className="page-container">
          <Outlet context={{ onOpenUpload: () => setUploadModalOpen(true) }} />
        </main>
      </div>

      <UploadBookModal
        isOpen={uploadModalOpen}
        onClose={() => setUploadModalOpen(false)}
        onBookUploaded={() => {
          // Trigger a window event so current page can refresh books
          window.dispatchEvent(new CustomEvent('livingbooks:book_uploaded'));
        }}
      />
    </div>
  );
};

export default AppLayout;
