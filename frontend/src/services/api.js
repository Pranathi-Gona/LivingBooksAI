import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL || '/api';

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to attach JWT token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('livingbooks_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor to handle authentication expiry
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      // Clear token if invalid or expired
      if (window.location.pathname !== '/login' && window.location.pathname !== '/register' && window.location.pathname !== '/') {
        localStorage.removeItem('livingbooks_token');
        localStorage.removeItem('livingbooks_user');
        window.location.href = '/login?expired=1';
      }
    }
    return Promise.reject(error);
  }
);

// --- Auth APIs ---
export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  getMe: () => api.get('/auth/me'),
  updateProfile: (data) => api.put('/auth/profile', data),
  changePassword: (data) => api.post('/auth/change-password', data),
};

// --- Books APIs ---
export const booksAPI = {
  uploadBook: (formData, onProgress) =>
    api.post('/books/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      onUploadProgress: (e) => {
        if (onProgress && e.total) {
          onProgress(Math.round((e.loaded * 100) / e.total));
        }
      },
    }),
  getBooks: (params) => api.get('/books', { params }),
  getBook: (id) => api.get(`/books/${id}`),
  updateBook: (id, data) => api.put(`/books/${id}`, data),
  toggleFavorite: (id) => api.post(`/books/${id}/toggle-favorite`),
  deleteBook: (id) => api.delete(`/books/${id}`),
};

// --- Reader APIs ---
export const readerAPI = {
  getPdfBlob: (bookId) =>
    api.get(`/reader/books/${bookId}/pdf`, { responseType: 'blob' }),
  getPdfStreamUrl: (bookId) => `${API_BASE}/reader/books/${bookId}/pdf`,
  getCoverUrl: (bookId) => `${API_BASE}/reader/books/${bookId}/cover`,
  getTextChunks: (bookId, page) =>
    api.get(`/reader/books/${bookId}/text`, { params: { page } }),
  getProgress: (bookId) => api.get(`/reader/books/${bookId}/progress`),
  updateProgress: (bookId, data) =>
    api.put(`/reader/books/${bookId}/progress`, data),
  logSession: (bookId, data) =>
    api.post(`/reader/books/${bookId}/session`, data),
};

// --- AI APIs ---
export const aiAPI = {
  getStatus: () => api.get('/ai/status'),
  generateSummary: (data) => api.post('/ai/summaries/generate', data),
  getSummaries: (bookId) =>
    api.get('/ai/summaries', { params: { book_id: bookId } }),
  getSummary: (id) => api.get(`/ai/summaries/${id}`),
  deleteSummary: (id) => api.delete(`/ai/summaries/${id}`),
  explainConcept: (data) => api.post('/ai/explain', data),
  listConversations: (bookId) =>
    api.get('/ai/chat/conversations', { params: { book_id: bookId } }),
  createConversation: (data) => api.post('/ai/chat/conversations', data),
  getConversation: (id) => api.get(`/ai/chat/conversations/${id}`),
  sendMessage: (conversationId, content) =>
    api.post(`/ai/chat/conversations/${conversationId}/messages`, { content }),
  clearConversation: (conversationId) =>
    api.delete(`/ai/chat/conversations/${conversationId}/messages`),
};

// --- Quizzes APIs ---
export const quizzesAPI = {
  generateQuiz: (data) => api.post('/quizzes/generate', data),
  listQuizzes: (bookId) =>
    api.get('/quizzes', { params: { book_id: bookId } }),
  getQuiz: (id) => api.get(`/quizzes/${id}`),
  submitQuiz: (id, answers) =>
    api.post(`/quizzes/${id}/submit`, { answers }),
  getHistory: () => api.get('/quizzes/history/all'),
};

// --- Flashcards APIs ---
export const flashcardsAPI = {
  generateFlashcards: (data) => api.post('/flashcards/generate', data),
  createCard: (data) => api.post('/flashcards', data),
  listCards: (params) => api.get('/flashcards', { params }),
  updateCard: (id, data) => api.put(`/flashcards/${id}`, data),
  updateStatus: (id, reviewStatus) =>
    api.patch(`/flashcards/${id}/status`, { review_status: reviewStatus }),
  deleteCard: (id) => api.delete(`/flashcards/${id}`),
};

// --- Notes APIs ---
export const notesAPI = {
  createNote: (data) => api.post('/notes', data),
  listNotes: (params) => api.get('/notes', { params }),
  updateNote: (id, data) => api.put(`/notes/${id}`, data),
  deleteNote: (id) => api.delete(`/notes/${id}`),
};

// --- Bookmarks APIs ---
export const bookmarksAPI = {
  createBookmark: (data) => api.post('/bookmarks', data),
  listBookmarks: (bookId) =>
    api.get('/bookmarks', { params: { book_id: bookId } }),
  deleteBookmark: (id) => api.delete(`/bookmarks/${id}`),
};

// --- Analytics APIs ---
export const analyticsAPI = {
  getDashboard: () => api.get('/analytics/dashboard'),
};

// --- Global Search API ---
export const searchAPI = {
  search: (query) => api.get('/search', { params: { q: query } }),
};

// --- Settings APIs ---
export const settingsAPI = {
  getPreferences: () => api.get('/settings/preferences'),
  updatePreferences: (data) => api.put('/settings/preferences', data),
};

export default api;
