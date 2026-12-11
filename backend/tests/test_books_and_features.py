import io
import pymupdf as fitz
import pytest


@pytest.fixture
def auth_headers(client):
    login_res = client.post("/api/auth/login", json={
        "email": "tester@livingbooks.ai",
        "password": "securePassword123!"
    })
    token = login_res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def create_sample_pdf_bytes():
    doc = fitz.open()
    page1 = doc.new_page()
    page1.insert_text((50, 72), "Chapter 1: The Foundations of Intelligent Learning\n\nArtificial Intelligence enhances modern education by tailoring conceptual explanations and interactive quizzes directly to each student's needs. Machine learning systems analyze reading comprehension and generate spaced-repetition flashcards to ensure high retention.")
    page2 = doc.new_page()
    page2.insert_text((50, 72), "Chapter 2: Active Recall and Spaced Repetition\n\nActive recall requires retrieving information from memory without looking at the source. Research shows that testing yourself on difficult concepts yields dramatically higher long-term mastery than passive reading.")
    
    pdf_bytes = doc.write()
    doc.close()
    return pdf_bytes


def test_book_lifecycle_and_features(client, auth_headers):
    # 1. Upload sample PDF
    pdf_bytes = create_sample_pdf_bytes()
    upload_res = client.post(
        "/api/books/upload",
        files={"file": ("learning_guide.pdf", io.BytesIO(pdf_bytes), "application/pdf")},
        headers=auth_headers
    )
    assert upload_res.status_code == 201
    book = upload_res.json()
    book_id = book["id"]
    assert book["total_pages"] == 2
    assert book["is_processed"] is True

    # 2. List books
    list_res = client.get("/api/books", headers=auth_headers)
    assert list_res.status_code == 200
    assert list_res.json()["total"] >= 1

    # 3. Read extracted text
    text_res = client.get(f"/api/reader/books/{book_id}/text", headers=auth_headers)
    assert text_res.status_code == 200
    chunks = text_res.json()
    assert len(chunks) >= 2
    assert "Intelligent Learning" in chunks[0]["content"]

    # 4. Update reading progress
    prog_res = client.put(
        f"/api/reader/books/{book_id}/progress",
        json={"current_page": 2, "total_pages": 2, "status": "reading"},
        headers=auth_headers
    )
    assert prog_res.status_code == 200
    assert prog_res.json()["current_page"] == 2
    assert prog_res.json()["progress_percentage"] == 100.0

    # 5. Generate Summary
    sum_res = client.post(
        "/api/ai/summaries/generate",
        json={"book_id": book_id, "summary_type": "bullets"},
        headers=auth_headers
    )
    assert sum_res.status_code == 201
    assert "content" in sum_res.json()

    # 6. Ask Your Book (Chat)
    conv_res = client.post(
        "/api/ai/chat/conversations",
        json={"book_id": book_id, "title": "Test Chat"},
        headers=auth_headers
    )
    assert conv_res.status_code == 200
    conv_id = conv_res.json()["id"]

    chat_res = client.post(
        f"/api/ai/chat/conversations/{conv_id}/messages",
        json={"content": "What does Chapter 2 say about active recall?"},
        headers=auth_headers
    )
    assert chat_res.status_code == 200
    assert "content" in chat_res.json()

    # 7. Generate and Submit Quiz
    quiz_res = client.post(
        "/api/quizzes/generate",
        json={"book_id": book_id, "difficulty": "medium", "num_questions": 3},
        headers=auth_headers
    )
    assert quiz_res.status_code == 201
    quiz_data = quiz_res.json()
    quiz_id = quiz_data["id"]
    assert len(quiz_data["questions"]) >= 1

    # Verify answers are NOT exposed in public quiz view
    for q in quiz_data["questions"]:
        assert "correct_option_index" not in q
        assert "explanation" not in q

    # Submit answers
    answers_payload = {q["id"]: 0 for q in quiz_data["questions"]}
    submit_res = client.post(
        f"/api/quizzes/{quiz_id}/submit",
        json={"answers": answers_payload},
        headers=auth_headers
    )
    assert submit_res.status_code == 200
    sub_data = submit_res.json()
    assert "score" in sub_data
    assert "percentage" in sub_data
    assert "questions" in sub_data
    # Post-submission includes review explanations
    assert "correct_option_index" in sub_data["questions"][0]

    # 8. Flashcards
    fc_res = client.post(
        "/api/flashcards/generate",
        json={"book_id": book_id, "count": 3},
        headers=auth_headers
    )
    assert fc_res.status_code == 201
    cards = fc_res.json()
    assert len(cards) >= 1
    card_id = cards[0]["id"]

    # Mark flashcard as known
    status_res = client.patch(
        f"/api/flashcards/{card_id}/status",
        json={"review_status": "known"},
        headers=auth_headers
    )
    assert status_res.status_code == 200
    assert status_res.json()["review_status"] == "known"

    # 9. Bookmarks & Notes
    bm_res = client.post(
        "/api/bookmarks",
        json={"book_id": book_id, "page_number": 1, "title": "Intro Bookmark", "description": "Good introduction"},
        headers=auth_headers
    )
    assert bm_res.status_code == 201

    note_res = client.post(
        "/api/notes",
        json={"book_id": book_id, "page_number": 1, "title": "Key Insight", "content": "Active recall beats passive reading."},
        headers=auth_headers
    )
    assert note_res.status_code == 201

    # 10. Dashboard Analytics
    analytics_res = client.get("/api/analytics/dashboard", headers=auth_headers)
    assert analytics_res.status_code == 200
    dash_data = analytics_res.json()
    assert dash_data["total_books"] >= 1
    assert dash_data["total_quizzes_taken"] >= 1
    assert dash_data["total_notes"] >= 1
