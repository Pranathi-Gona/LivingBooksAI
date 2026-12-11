import React, { useEffect, useRef, useState, useCallback } from 'react';
import * as pdfjsLib from 'pdfjs-dist';
import {
  ChevronLeft,
  ChevronRight,
  ZoomIn,
  ZoomOut,
  Maximize,
  Minimize,
  Bookmark,
  Edit3,
  Search,
  Sparkles,
  RotateCw,
} from 'lucide-react';

// Configure standard CDN worker matching the installed pdfjs-dist version
pdfjsLib.GlobalWorkerOptions.workerSrc = `https://cdnjs.cloudflare.com/ajax/libs/pdf.js/${pdfjsLib.version || '3.11.174'}/pdf.worker.min.js`;

export const PdfViewer = ({
  pdfBlobUrl,
  initialPage = 1,
  totalPages = 1,
  onPageChange,
  onBookmarkClick,
  onAddNoteClick,
  onExplainSelection,
  bookTitle = '',
}) => {
  const [pdfDoc, setPdfDoc] = useState(null);
  const [currentPage, setCurrentPage] = useState(initialPage);
  const [numPages, setNumPages] = useState(totalPages || 1);
  const [scale, setScale] = useState(1.2);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [pageInput, setPageInput] = useState(initialPage.toString());
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [selectedText, setSelectedText] = useState('');
  const [selectionPosition, setSelectionPosition] = useState(null);

  const canvasRef = useRef(null);
  const renderTaskRef = useRef(null);
  const containerRef = useRef(null);

  // Load PDF document
  useEffect(() => {
    if (!pdfBlobUrl) return;

    let isCancelled = false;
    setLoading(true);
    setError(null);

    const loadingTask = pdfjsLib.getDocument(pdfBlobUrl);
    loadingTask.promise
      .then((doc) => {
        if (!isCancelled) {
          setPdfDoc(doc);
          setNumPages(doc.numPages);
          setLoading(false);
        }
      })
      .catch((err) => {
        if (!isCancelled) {
          console.error('PDF loading error:', err);
          setError('Failed to load PDF document.');
          setLoading(false);
        }
      });

    return () => {
      isCancelled = true;
      loadingTask.destroy?.();
    };
  }, [pdfBlobUrl]);

  // Render current page onto canvas
  const renderPage = useCallback(
    async (pageNum) => {
      if (!pdfDoc || !canvasRef.current) return;

      try {
        if (renderTaskRef.current) {
          renderTaskRef.current.cancel();
        }

        const page = await pdfDoc.getPage(pageNum);
        const viewport = page.getViewport({ scale });
        const canvas = canvasRef.current;
        const context = canvas.getContext('2d');

        canvas.height = viewport.height;
        canvas.width = viewport.width;

        const renderContext = {
          canvasContext: context,
          viewport: viewport,
        };

        const task = page.render(renderContext);
        renderTaskRef.current = task;
        await task.promise;
      } catch (err) {
        if (err.name !== 'RenderingCancelledException') {
          console.error('Render page error:', err);
        }
      }
    },
    [pdfDoc, scale]
  );

  useEffect(() => {
    if (pdfDoc) {
      renderPage(currentPage);
      setPageInput(currentPage.toString());
      if (onPageChange) {
        onPageChange(currentPage, numPages);
      }
    }
  }, [pdfDoc, currentPage, scale, renderPage, numPages, onPageChange]);

  const goToPrevPage = () => {
    if (currentPage > 1) {
      setCurrentPage((p) => p - 1);
    }
  };

  const goToNextPage = () => {
    if (currentPage < numPages) {
      setCurrentPage((p) => p + 1);
    }
  };

  const handlePageInputSubmit = (e) => {
    e.preventDefault();
    const p = parseInt(pageInput, 10);
    if (!isNaN(p) && p >= 1 && p <= numPages) {
      setCurrentPage(p);
    } else {
      setPageInput(currentPage.toString());
    }
  };

  const zoomIn = () => setScale((s) => Math.min(s + 0.2, 3.0));
  const zoomOut = () => setScale((s) => Math.max(s - 0.2, 0.6));
  const fitToWidth = () => {
    if (containerRef.current && canvasRef.current) {
      const containerWidth = containerRef.current.clientWidth - 40;
      const originalWidth = canvasRef.current.width / scale;
      if (originalWidth > 0) {
        setScale(containerWidth / originalWidth);
      }
    }
  };

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      containerRef.current?.requestFullscreen?.();
      setIsFullscreen(true);
    } else {
      document.exitFullscreen?.();
      setIsFullscreen(false);
    }
  };

  // Text selection listener
  const handleMouseUp = () => {
    const sel = window.getSelection();
    const text = sel ? sel.toString().trim() : '';
    if (text && text.length > 3) {
      setSelectedText(text);
      const range = sel.getRangeAt(0);
      const rect = range.getBoundingClientRect();
      setSelectionPosition({
        top: rect.top - 45,
        left: rect.left + rect.width / 2,
      });
    } else {
      setSelectedText('');
      setSelectionPosition(null);
    }
  };

  return (
    <div
      ref={containerRef}
      onMouseUp={handleMouseUp}
      style={{
        display: 'flex',
        flexDirection: 'column',
        height: '100%',
        backgroundColor: 'var(--bg-app)',
        borderRadius: 'var(--radius-lg)',
        overflow: 'hidden',
        border: '1px solid var(--border-color)',
        position: 'relative',
      }}
    >
      {/* Reader Toolbar */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '0.65rem 1rem',
          backgroundColor: 'var(--bg-card)',
          borderBottom: '1px solid var(--border-color)',
          flexWrap: 'wrap',
          gap: '0.5rem',
        }}
      >
        {/* Left: Navigation */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
          <button
            className="btn btn-secondary btn-sm"
            onClick={goToPrevPage}
            disabled={currentPage <= 1}
            title="Previous Page (Left Arrow)"
          >
            <ChevronLeft size={16} />
          </button>

          <form onSubmit={handlePageInputSubmit} style={{ display: 'flex', alignItems: 'center', gap: '0.3rem' }}>
            <input
              type="text"
              value={pageInput}
              onChange={(e) => setPageInput(e.target.value)}
              style={{
                width: 44,
                textAlign: 'center',
                padding: '0.25rem',
                fontSize: '0.85rem',
                borderRadius: 'var(--radius-sm)',
                border: '1px solid var(--border-color)',
                background: 'var(--bg-app)',
                color: 'var(--text-main)',
              }}
            />
            <span style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>/ {numPages}</span>
          </form>

          <button
            className="btn btn-secondary btn-sm"
            onClick={goToNextPage}
            disabled={currentPage >= numPages}
            title="Next Page (Right Arrow)"
          >
            <ChevronRight size={16} />
          </button>
        </div>

        {/* Center: Zoom & Fit */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
          <button className="btn btn-ghost btn-sm" onClick={zoomOut} title="Zoom Out">
            <ZoomOut size={16} />
          </button>
          <span style={{ fontSize: '0.8rem', minWidth: 42, textAlign: 'center', color: 'var(--text-secondary)' }}>
            {Math.round(scale * 100)}%
          </span>
          <button className="btn btn-ghost btn-sm" onClick={zoomIn} title="Zoom In">
            <ZoomIn size={16} />
          </button>
          <button className="btn btn-secondary btn-sm" onClick={fitToWidth} style={{ fontSize: '0.75rem' }}>
            Fit Width
          </button>
        </div>

        {/* Right: Bookmarks, Notes & Fullscreen */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
          <button
            className="btn btn-secondary btn-sm"
            onClick={() => onBookmarkClick(currentPage, selectedText)}
            title="Bookmark Current Page"
          >
            <Bookmark size={15} />
            <span style={{ display: 'none', md: 'inline' }}>Bookmark</span>
          </button>

          <button
            className="btn btn-secondary btn-sm"
            onClick={() => onAddNoteClick(currentPage, selectedText)}
            title="Add Note to Page"
          >
            <Edit3 size={15} />
            <span style={{ display: 'none', md: 'inline' }}>Note</span>
          </button>

          <button className="btn btn-ghost btn-sm" onClick={toggleFullscreen} title="Fullscreen">
            {isFullscreen ? <Minimize size={16} /> : <Maximize size={16} />}
          </button>
        </div>
      </div>

      {/* Floating Selection Tooltip */}
      {selectedText && selectionPosition && (
        <div
          style={{
            position: 'fixed',
            top: selectionPosition.top,
            left: selectionPosition.left,
            transform: 'translateX(-50%)',
            zIndex: 100,
            display: 'flex',
            gap: '0.4rem',
            backgroundColor: '#1e293b',
            padding: '0.35rem 0.6rem',
            borderRadius: 'var(--radius-full)',
            boxShadow: 'var(--shadow-xl)',
          }}
        >
          <button
            className="btn btn-sm"
            onClick={() => {
              if (onExplainSelection) onExplainSelection(selectedText, currentPage);
              setSelectedText('');
            }}
            style={{ color: '#fff', fontSize: '0.75rem', gap: '0.3rem', padding: '0.2rem 0.5rem' }}
          >
            <Sparkles size={13} style={{ color: '#60a5fa' }} />
            <span>Explain</span>
          </button>
          <button
            className="btn btn-sm"
            onClick={() => {
              if (onAddNoteClick) onAddNoteClick(currentPage, selectedText);
              setSelectedText('');
            }}
            style={{ color: '#fff', fontSize: '0.75rem', gap: '0.3rem', padding: '0.2rem 0.5rem' }}
          >
            <Edit3 size={13} style={{ color: '#34d399' }} />
            <span>Note</span>
          </button>
        </div>
      )}

      {/* Canvas Viewport */}
      <div
        style={{
          flex: 1,
          overflow: 'auto',
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'flex-start',
          padding: '1.5rem',
          backgroundColor: 'var(--reader-bg)',
        }}
      >
        {loading && (
          <div style={{ margin: 'auto', textAlign: 'center', padding: '3rem' }}>
            <div className="spinner" style={{ margin: '0 auto 1rem' }} />
            <p style={{ color: 'var(--text-muted)' }}>Rendering document page...</p>
          </div>
        )}

        {error && (
          <div style={{ margin: 'auto', textAlign: 'center', padding: '3rem', color: 'var(--danger)' }}>
            <p>{error}</p>
          </div>
        )}

        <canvas
          ref={canvasRef}
          style={{
            display: loading || error ? 'none' : 'block',
            boxShadow: 'var(--reader-page-shadow)',
            borderRadius: '4px',
            backgroundColor: '#ffffff',
          }}
        />
      </div>
    </div>
  );
};

export default PdfViewer;
