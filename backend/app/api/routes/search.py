from typing import List
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.book import Book
from app.models.reader import Note, Bookmark
from app.models.learning import Summary, Flashcard
from app.schemas.settings import GlobalSearchResponse, GlobalSearchResultItem

router = APIRouter(prefix="/search", tags=["Global Search"])


@router.get("", response_model=GlobalSearchResponse)
def global_search(
    q: str = Query(..., min_length=1),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query_term = q.strip()
    term = f"%{query_term}%"
    results: List[GlobalSearchResultItem] = []

    # 1. Search Books
    books = db.query(Book).filter(
        Book.user_id == current_user.id,
        or_(
            Book.title.ilike(term),
            Book.author.ilike(term),
            Book.description.ilike(term),
            Book.category.ilike(term),
            Book.tags.ilike(term)
        )
    ).limit(10).all()

    for b in books:
        results.append(
            GlobalSearchResultItem(
                id=b.id,
                type="book",
                title=b.title,
                snippet=f"By {b.author} | Category: {b.category}",
                target_id=b.id,
                book_id=b.id
            )
        )

    # 2. Search Notes
    notes = db.query(Note).filter(
        Note.user_id == current_user.id,
        or_(
            Note.title.ilike(term),
            Note.content.ilike(term)
        )
    ).limit(10).all()

    for n in notes:
        results.append(
            GlobalSearchResultItem(
                id=n.id,
                type="note",
                title=n.title,
                snippet=n.content[:100] + ("..." if len(n.content) > 100 else ""),
                target_id=n.id,
                book_id=n.book_id,
                page_number=n.page_number
            )
        )

    # 3. Search Summaries
    summaries = db.query(Summary).filter(
        Summary.user_id == current_user.id,
        or_(
            Summary.title.ilike(term),
            Summary.content.ilike(term)
        )
    ).limit(10).all()

    for s in summaries:
        results.append(
            GlobalSearchResultItem(
                id=s.id,
                type="summary",
                title=s.title,
                snippet=s.content[:100] + ("..." if len(s.content) > 100 else ""),
                target_id=s.id,
                book_id=s.book_id
            )
        )

    # 4. Search Flashcards
    flashcards = db.query(Flashcard).filter(
        Flashcard.user_id == current_user.id,
        or_(
            Flashcard.front.ilike(term),
            Flashcard.back.ilike(term)
        )
    ).limit(10).all()

    for fc in flashcards:
        results.append(
            GlobalSearchResultItem(
                id=fc.id,
                type="flashcard",
                title=fc.front[:60],
                snippet=fc.back[:100] + ("..." if len(fc.back) > 100 else ""),
                target_id=fc.id,
                book_id=fc.book_id,
                page_number=fc.source_page
            )
        )

    # 5. Search Bookmarks
    bookmarks = db.query(Bookmark).filter(
        Bookmark.user_id == current_user.id,
        or_(
            Bookmark.title.ilike(term),
            Bookmark.selected_text.ilike(term),
            Bookmark.description.ilike(term)
        )
    ).limit(10).all()

    for bm in bookmarks:
        results.append(
            GlobalSearchResultItem(
                id=bm.id,
                type="bookmark",
                title=bm.title,
                snippet=f"Page {bm.page_number}: {(bm.selected_text or bm.description or '')[:80]}",
                target_id=bm.id,
                book_id=bm.book_id,
                page_number=bm.page_number
            )
        )

    return GlobalSearchResponse(query=query_term, results=results)
