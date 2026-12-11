import React, { useState, useEffect, useRef } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import {
  MessageSquare,
  Send,
  Sparkles,
  BookOpen,
  Trash2,
  PlusCircle,
  Bookmark,
  Bot,
  User,
  AlertCircle,
  HelpCircle,
} from 'lucide-react';
import { aiAPI, booksAPI } from '../services/api';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/common/LoadingSpinner';
import EmptyState from '../components/common/EmptyState';

export const BookChatPage = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const queryBookId = searchParams.get('book_id');

  const [books, setBooks] = useState([]);
  const [selectedBookId, setSelectedBookId] = useState(queryBookId ? parseInt(queryBookId, 10) : null);
  const [conversations, setConversations] = useState([]);
  const [activeConversation, setActiveConversation] = useState(null);
  const [messages, setMessages] = useState([]);
  const [inputText, setInputText] = useState('');
  const [sending, setSending] = useState(false);
  const [loading, setLoading] = useState(true);

  const messagesEndRef = useRef(null);
  const { showToast } = useToast();

  // Scroll to bottom when messages update
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Load user books
  useEffect(() => {
    booksAPI.getBooks()
      .then((res) => {
        setBooks(res.data.books);
        if (!selectedBookId && res.data.books.length > 0) {
          const firstId = res.data.books[0].id;
          setSelectedBookId(firstId);
        }
      })
      .catch((err) => console.error('Error loading books:', err))
      .finally(() => setLoading(false));
  }, []);

  // Load conversations for selected book
  useEffect(() => {
    if (!selectedBookId) return;

    aiAPI.listConversations(selectedBookId)
      .then((res) => {
        setConversations(res.data);
        if (res.data.length > 0) {
          setActiveConversation(res.data[0]);
          setMessages(res.data[0].messages || []);
        } else {
          // Auto-create initial conversation for this book
          handleNewConversation(selectedBookId);
        }
      })
      .catch((err) => console.error('Error loading conversations:', err));
  }, [selectedBookId]);

  const handleSelectBook = (bookId) => {
    const idNum = parseInt(bookId, 10);
    setSelectedBookId(idNum);
    setSearchParams({ book_id: idNum });
  };

  const handleNewConversation = async (bookIdToUse = selectedBookId) => {
    if (!bookIdToUse) return;
    try {
      const selectedBook = books.find((b) => b.id === bookIdToUse);
      const res = await aiAPI.createConversation({
        book_id: bookIdToUse,
        title: `Discussion: ${selectedBook?.title || 'Book'}`,
      });
      setConversations((prev) => [res.data, ...prev]);
      setActiveConversation(res.data);
      setMessages([]);
      showToast('Started new conversation!', 'info');
    } catch (err) {
      showToast('Could not start new conversation.', 'error');
    }
  };

  const handleSendMessage = async (e) => {
    e?.preventDefault();
    if (!inputText.trim() || !activeConversation || sending) return;

    const query = inputText.trim();
    setInputText('');
    setSending(true);

    // Optimistic user message
    const tempUserMsg = {
      id: Date.now(),
      sender: 'user',
      content: query,
      source_pages: null,
      created_at: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, tempUserMsg]);

    try {
      const res = await aiAPI.sendMessage(activeConversation.id, query);
      setMessages((prev) => [...prev, res.data]);
    } catch (err) {
      const msg = err.response?.data?.detail || 'Failed to get answer from book.';
      showToast(msg, 'error');
    } finally {
      setSending(false);
    }
  };

  const handleClearChat = async () => {
    if (!activeConversation) return;
    try {
      await aiAPI.clearConversation(activeConversation.id);
      setMessages([]);
      showToast('Conversation cleared.', 'info');
    } catch (err) {
      showToast('Failed to clear conversation.', 'error');
    }
  };

  const followUpPrompts = [
    'Explain the main concepts in simple language.',
    'What does the author argue in this book?',
    'Summarize the core takeaways into bullet points.',
    'Give a real-world example based on the text.',
  ];

  if (loading) {
    return <LoadingSpinner message="Setting up document chat environment..." />;
  }

  if (books.length === 0) {
    return (
      <EmptyState
        title="No Books in Library"
        description="Please upload a PDF book first before asking questions."
        action={
          <Link to="/library" className="btn btn-primary">
            Go to Library & Upload
          </Link>
        }
      />
    );
  }

  const currentBook = books.find((b) => b.id === selectedBookId);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: 'calc(100vh - 120px)', gap: '1rem' }}>
      {/* Top Controls: Book Selector */}
      <div
        className="card"
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '0.75rem 1.25rem',
          flexWrap: 'wrap',
          gap: '1rem',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.85rem' }}>
          <div style={{ width: 36, height: 36, borderRadius: 8, background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <MessageSquare size={18} />
          </div>
          <div>
            <h2 className="serif-heading" style={{ fontSize: '1.25rem', margin: 0 }}>Ask Your Book</h2>
            <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
              Document-grounded question answering with semantic citations
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <label style={{ fontSize: '0.85rem', fontWeight: 600, color: 'var(--text-secondary)' }}>Book:</label>
          <select
            className="input-select"
            style={{ width: 'auto', minWidth: '220px' }}
            value={selectedBookId || ''}
            onChange={(e) => handleSelectBook(e.target.value)}
          >
            {books.map((b) => (
              <option key={b.id} value={b.id}>
                {b.title}
              </option>
            ))}
          </select>

          <button className="btn btn-secondary btn-sm" onClick={() => handleNewConversation()} title="New Conversation">
            <PlusCircle size={15} />
            <span>New Chat</span>
          </button>

          {messages.length > 0 && (
            <button className="btn btn-ghost btn-sm" onClick={handleClearChat} title="Clear Messages">
              <Trash2 size={15} style={{ color: 'var(--danger)' }} />
            </button>
          )}
        </div>
      </div>

      {/* Main Chat Area */}
      <div
        className="card"
        style={{
          flex: 1,
          display: 'flex',
          flexDirection: 'column',
          padding: 0,
          overflow: 'hidden',
          backgroundColor: 'var(--bg-card)',
        }}
      >
        {/* Messages Stream */}
        <div style={{ flex: 1, overflowY: 'auto', padding: '1.5rem', display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
          {messages.length === 0 ? (
            <div style={{ margin: 'auto', textAlign: 'center', maxWidth: '480px', padding: '2rem 1rem' }}>
              <div style={{ width: 48, height: 48, borderRadius: '50%', background: 'var(--accent-light)', color: 'var(--accent)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 1rem' }}>
                <Bot size={24} />
              </div>
              <h3 className="serif-heading" style={{ fontSize: '1.2rem', marginBottom: '0.4rem' }}>
                Chat with "{currentBook?.title}"
              </h3>
              <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
                Ask any question about the concepts, chapters, or arguments in this document. Answers will cite the exact page numbers.
              </p>

              {/* Suggestion Prompts */}
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                {followUpPrompts.map((p, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => {
                      setInputText(p);
                    }}
                    style={{
                      textAlign: 'left',
                      padding: '0.6rem 0.85rem',
                      borderRadius: 'var(--radius-md)',
                      border: '1px solid var(--border-color)',
                      backgroundColor: 'var(--bg-app)',
                      fontSize: '0.85rem',
                      color: 'var(--text-main)',
                      transition: 'all 150ms ease',
                      cursor: 'pointer',
                    }}
                  >
                    &ldquo;{p}&rdquo;
                  </button>
                ))}
              </div>
            </div>
          ) : (
            messages.map((msg) => {
              const isUser = msg.sender === 'user';
              return (
                <div
                  key={msg.id}
                  style={{
                    display: 'flex',
                    gap: '0.85rem',
                    alignSelf: isUser ? 'flex-end' : 'flex-start',
                    maxWidth: '82%',
                  }}
                >
                  {!isUser && (
                    <div
                      style={{
                        width: 32,
                        height: 32,
                        borderRadius: '50%',
                        backgroundColor: '#2563eb',
                        color: '#fff',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        flexShrink: 0,
                        marginTop: 2,
                      }}
                    >
                      <Bot size={18} />
                    </div>
                  )}

                  <div
                    style={{
                      padding: '0.85rem 1.1rem',
                      borderRadius: 'var(--radius-lg)',
                      backgroundColor: isUser ? '#2563eb' : 'var(--bg-app)',
                      color: isUser ? '#ffffff' : 'var(--text-main)',
                      border: isUser ? 'none' : '1px solid var(--border-color)',
                      lineHeight: 1.6,
                      fontSize: '0.925rem',
                      whiteSpace: 'pre-line',
                    }}
                  >
                    {msg.content}

                    {/* Source Page Citation Badge */}
                    {msg.source_pages && (
                      <div
                        style={{
                          marginTop: '0.65rem',
                          paddingTop: '0.45rem',
                          borderTop: '1px solid rgba(0,0,0,0.06)',
                          display: 'flex',
                          alignItems: 'center',
                          gap: '0.4rem',
                          fontSize: '0.75rem',
                          color: '#2563eb',
                          fontWeight: 600,
                        }}
                      >
                        <BookOpen size={12} />
                        <span>Source: {msg.source_pages}</span>
                      </div>
                    )}
                  </div>

                  {isUser && (
                    <div
                      style={{
                        width: 32,
                        height: 32,
                        borderRadius: '50%',
                        backgroundColor: 'var(--primary)',
                        color: '#fff',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        flexShrink: 0,
                        marginTop: 2,
                      }}
                    >
                      <User size={18} />
                    </div>
                  )}
                </div>
              );
            })
          )}

          {sending && (
            <div style={{ display: 'flex', gap: '0.85rem', alignSelf: 'flex-start' }}>
              <div
                style={{
                  width: 32,
                  height: 32,
                  borderRadius: '50%',
                  backgroundColor: '#2563eb',
                  color: '#fff',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}
              >
                <Bot size={18} />
              </div>
              <div
                style={{
                  padding: '0.85rem 1.1rem',
                  borderRadius: 'var(--radius-lg)',
                  backgroundColor: 'var(--bg-app)',
                  border: '1px solid var(--border-color)',
                  color: 'var(--text-muted)',
                  fontSize: '0.875rem',
                }}
              >
                Searching document and generating answer...
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Input Bar */}
        <form
          onSubmit={handleSendMessage}
          style={{
            display: 'flex',
            gap: '0.75rem',
            padding: '1rem 1.25rem',
            borderTop: '1px solid var(--border-color)',
            backgroundColor: 'var(--bg-card)',
          }}
        >
          <input
            type="text"
            className="input-text"
            placeholder={`Ask a question about ${currentBook?.title || 'the book'}...`}
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            disabled={sending}
          />
          <button
            type="submit"
            className="btn btn-primary"
            disabled={sending || !inputText.trim()}
            style={{ padding: '0 1.25rem' }}
          >
            <Send size={16} />
            <span>Send</span>
          </button>
        </form>
      </div>
    </div>
  );
};

export default BookChatPage;
