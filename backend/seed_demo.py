import os
import shutil
import datetime
from sqlalchemy.orm import Session

from app.database.connection import engine, SessionLocal
from app.database.base import Base
from app.core.security import hash_password
from app.models import (
    User,
    Book,
    DocumentChunk,
    ReadingProgress,
    ReadingSession,
    Bookmark,
    Note,
    Summary,
    Conversation,
    Message,
    Quiz,
    QuizQuestion,
    QuizAttempt,
    QuizAnswer,
    Flashcard,
    UserPreference,
    LearningActivity,
)
from app.services.pdf_service import PDFService
from app.core.config import settings

def seed():
    print("Initializing LivingBooks AI database schema...")
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    try:
        # 1. Create or retrieve demo user
        demo_email = "demo@livingbooks.ai"
        user = db.query(User).filter(User.email == demo_email).first()
        if not user:
            print(f"Creating demo user: {demo_email}")
            user = User(
                email=demo_email,
                full_name="Alex Vance",
                hashed_password=hash_password("Password123!"),
                is_active=True,
            )
            db.add(user)
            db.commit()
            db.refresh(user)

            # Create default user preference
            pref = UserPreference(
                user_id=user.id,
                reader_theme="sepia",
                reader_font_size="medium",
                preferred_summary_type="bullets",
                daily_reading_goal_minutes=30
            )
            db.add(pref)
            db.commit()
        else:
            print(f"Demo user already exists: {demo_email}")

        # 2. Check if sample book is already added
        sample_pdf_path = os.path.join(os.path.dirname(__file__), "sample_books", "sample_ebook.pdf")
        if not os.path.exists(sample_pdf_path):
            from create_sample_pdf import generate_sample_book
            generate_sample_book(sample_pdf_path)

        book = db.query(Book).filter(Book.user_id == user.id, Book.title.like("%Foundations of Artificial Intelligence%")).first()
        if not book:
            print("Importing sample eBook into personal library...")
            pdf_dir = os.path.join(settings.UPLOAD_DIR, "pdfs")
            os.makedirs(pdf_dir, exist_ok=True)
            stored_filename = f"sample_{user.id}_ai_foundations.pdf"
            dest_pdf_path = os.path.join(pdf_dir, stored_filename)
            shutil.copyfile(sample_pdf_path, dest_pdf_path)

            file_size = os.path.getsize(dest_pdf_path)
            doc_info = PDFService.extract_document_info(dest_pdf_path, settings.UPLOAD_DIR)
            total_pages = doc_info["total_pages"]
            cover_filename = doc_info["cover_image_filename"]

            book = Book(
                user_id=user.id,
                title="The Foundations of Artificial Intelligence & Knowledge Systems",
                author="Dr. Arthur Vance",
                description="A comprehensive introduction to intelligent agents, neural representations, transformers, RAG, and cognitive learning systems.",
                file_path=dest_pdf_path,
                original_filename="sample_ebook.pdf",
                file_size=file_size,
                total_pages=total_pages,
                cover_image_path=cover_filename,
                category="Computer Science",
                tags="AI, Machine Learning, RAG, Knowledge Systems",
                is_favorite=True,
                reading_status="reading",
                is_processed=True,
                processing_error=None
            )
            db.add(book)
            db.commit()
            db.refresh(book)

            # Save document chunks
            print("Indexing document chunks and generating cover thumbnail...")
            for c in doc_info["chunks"]:
                chunk = DocumentChunk(
                    book_id=book.id,
                    chunk_index=c["chunk_index"],
                    page_number=c["page_number"],
                    content=c["content"],
                    token_count=c["token_count"]
                )
                db.add(chunk)
            db.commit()

            # 3. Reading Progress & Sessions
            print("Seeding reading progress and analytics...")
            progress = ReadingProgress(
                user_id=user.id,
                book_id=book.id,
                current_page=3,
                total_pages=total_pages,
                progress_percentage=round((3 / total_pages) * 100, 2),
                status="reading"
            )
            db.add(progress)

            # Add recent reading sessions
            now = datetime.datetime.utcnow()
            sessions = [
                ReadingSession(
                    user_id=user.id,
                    book_id=book.id,
                    duration_seconds=1200,
                    pages_read=2,
                    start_time=now - datetime.timedelta(days=2),
                    session_date=(now - datetime.timedelta(days=2)).date()
                ),
                ReadingSession(
                    user_id=user.id,
                    book_id=book.id,
                    duration_seconds=1800,
                    pages_read=3,
                    start_time=now - datetime.timedelta(days=1),
                    session_date=(now - datetime.timedelta(days=1)).date()
                ),
                ReadingSession(
                    user_id=user.id,
                    book_id=book.id,
                    duration_seconds=900,
                    pages_read=1,
                    start_time=now,
                    session_date=now.date()
                )
            ]
            db.add_all(sessions)

            # 4. Bookmarks
            print("Seeding bookmarks...")
            bookmarks = [
                Bookmark(
                    user_id=user.id,
                    book_id=book.id,
                    page_number=2,
                    title="The Rationality Principle",
                    selected_text="A rational agent is one that acts to maximize its expected performance measure, given the evidence provided by the percept sequence.",
                    description="Essential definition to remember for AI system design."
                ),
                Bookmark(
                    user_id=user.id,
                    book_id=book.id,
                    page_number=4,
                    title="RAG Architecture Steps",
                    selected_text="Retrieval-Augmented Generation solves this limitation: 1. Indexing, 2. Retrieval, 3. Generation.",
                    description="Three-stage architecture for document grounding."
                )
            ]
            db.add_all(bookmarks)

            # 5. Notes
            print("Seeding personal notes...")
            notes = [
                Note(
                    user_id=user.id,
                    book_id=book.id,
                    page_number=2,
                    title="PEAS Framework Breakdown",
                    content="Performance, Environment, Actuators, Sensors.\nWhen formulating an agent problem, always define the performance metric first before choosing the model architecture.",
                    color="blue"
                ),
                Note(
                    user_id=user.id,
                    book_id=book.id,
                    page_number=3,
                    title="Chain Rule in Deep Learning",
                    content="Backpropagation applies the calculus chain rule backward from the output layer to calculate partial derivatives of loss with respect to all internal weights.",
                    color="yellow"
                ),
                Note(
                    user_id=user.id,
                    book_id=book.id,
                    page_number=5,
                    title="Active Recall & Spaced Repetition",
                    content="Passive reading creates a false sense of fluency. Genuine retention occurs when forcing retrieval via quizzes and flashcards.",
                    color="purple"
                )
            ]
            db.add_all(notes)

            # 6. Summaries
            print("Seeding AI summaries...")
            summary = Summary(
                user_id=user.id,
                book_id=book.id,
                title="Comprehensive Synthesis: Chapters 1 through 4",
                summary_type="bullets",
                content="""• Intelligent Agents: Defined by sensors, actuators, and rational decision policies that maximize expected performance measures under uncertainty.
• PEAS Model: Systems engineering framework specifying Performance measure, Environment dynamics, Actuator interfaces, and Sensor modalities.
• Connectionist Deep Learning: Multilayer perceptrons optimize high-dimensional parameter spaces via backpropagation and gradient descent, discovering hierarchical representations automatically.
• Attention & Transformers: Scaled Dot-Product Self-Attention enables concurrent contextual token processing, overcoming sequential recurrence limitations.
• Retrieval-Augmented Generation (RAG): Combines vector similarity retrieval with generative LLMs to ground outputs in factual document sources.
• Cognitive Science: Active recall and spaced repetition schedules (SRS) mitigate the Ebbinghaus forgetting curve, transforming readers into active knowledge architects.""",
                source_chapter_or_page="Chapters 1-4"
            )
            db.add(summary)

            # 7. Book Chat Conversation & Messages
            print("Seeding interactive Ask Your Book conversation...")
            conv = Conversation(
                user_id=user.id,
                book_id=book.id,
                title="RAG Architecture and Grounded Retrieval"
            )
            db.add(conv)
            db.commit()
            db.refresh(conv)

            messages = [
                Message(
                    conversation_id=conv.id,
                    sender="user",
                    content="How does Retrieval-Augmented Generation prevent hallucinations compared to raw language models?"
                ),
                Message(
                    conversation_id=conv.id,
                    sender="assistant",
                    content="According to Chapter 3 (Page 4), standard language models rely solely on their internal parametric memory acquired during training, which can lead to hallucinations and lacks private document access.\n\nRetrieval-Augmented Generation (RAG) resolves this by implementing a three-stage pipeline:\n1. Indexing: Text is split into chunks and indexed with dense vectors or TF-IDF representations.\n2. Retrieval: Relevant passages are fetched based on cosine similarity with the user query.\n3. Generation: The retrieved passages are injected directly into the LLM context prompt, forcing the model to produce factual, source-attributed responses grounded directly in your book's text.",
                    source_pages="Page 4"
                )
            ]
            db.add_all(messages)

            # 8. Quiz & Attempt
            print("Seeding quiz and student attempt...")
            quiz = Quiz(
                user_id=user.id,
                book_id=book.id,
                title="Foundations of AI & Knowledge Systems - Mastery Check",
                difficulty="medium",
                topic_or_chapter="Chapters 1-4"
            )
            db.add(quiz)
            db.commit()
            db.refresh(quiz)

            q1 = QuizQuestion(
                quiz_id=quiz.id,
                question_text="What does the PEAS framework stand for in intelligent agent design?",
                question_type="multiple_choice",
                options=["Performance, Environment, Actuators, Sensors", "Perception, Evaluation, Action, State", "Probability, Execution, Algorithm, Structure", "Planning, Estimation, Architecture, Signals"],
                correct_option_index=0,
                explanation="PEAS stands for Performance Measure, Environment, Actuators, and Sensors.",
                source_page=2
            )
            q2 = QuizQuestion(
                quiz_id=quiz.id,
                question_text="Why were single-layer perceptrons historically limited?",
                question_type="multiple_choice",
                options=["They could only compute linear decision boundaries", "They were too computationally expensive", "They lacked backpropagation algorithms", "They could not process numerical inputs"],
                correct_option_index=0,
                explanation="Single-layer perceptrons cannot separate non-linearly separable functions like XOR, as proved by Minsky & Papert.",
                source_page=3
            )
            q3 = QuizQuestion(
                quiz_id=quiz.id,
                question_text="Which mechanism replaced sequential recurrence in the Transformer architecture?",
                question_type="multiple_choice",
                options=["Convolutional pooling", "Scaled Dot-Product Self-Attention", "Recurrent gating units", "Hebbian learning"],
                correct_option_index=1,
                explanation="Vaswani et al. introduced Scaled Dot-Product Self-Attention in 'Attention Is All You Need' (2017).",
                source_page=4
            )
            q4 = QuizQuestion(
                quiz_id=quiz.id,
                question_text="What are the three core stages of a Retrieval-Augmented Generation (RAG) system?",
                question_type="multiple_choice",
                options=["Pretraining, Fine-tuning, Deployment", "Indexing, Retrieval, Generation", "Tokenization, Parsing, Evaluation", "Clustering, Classification, Regression"],
                correct_option_index=1,
                explanation="RAG consists of Indexing document chunks, Retrieving relevant passages, and Generating grounded answers.",
                source_page=4
            )
            q5 = QuizQuestion(
                quiz_id=quiz.id,
                question_text="According to cognitive science, why is self-testing superior to passive re-reading?",
                question_type="multiple_choice",
                options=["It requires less time and zero concentration", "Active retrieval strengthens neural memory pathways", "It replaces the need for sleep and rest", "It eliminates forgetting entirely with one attempt"],
                correct_option_index=1,
                explanation="The testing effect shows that active retrieval reconstructs and strengthens memory traces far more effectively than passive review.",
                source_page=5
            )
            db.add_all([q1, q2, q3, q4, q5])
            db.commit()
            db.refresh(q1)
            db.refresh(q2)
            db.refresh(q3)
            db.refresh(q4)
            db.refresh(q5)

            # Record an 80% attempt
            attempt = QuizAttempt(
                quiz_id=quiz.id,
                user_id=user.id,
                score=4,
                total_questions=5,
                percentage=80.0
            )
            db.add(attempt)
            db.commit()
            db.refresh(attempt)

            # 9. Flashcards
            print("Seeding interactive flashcards...")
            flashcards = [
                Flashcard(
                    user_id=user.id,
                    book_id=book.id,
                    front="What is a Rational Agent in Artificial Intelligence?",
                    back="An agent that acts to maximize its expected performance measure, given its percept sequence and built-in knowledge.",
                    source_page=2,
                    review_status="known"
                ),
                Flashcard(
                    user_id=user.id,
                    book_id=book.id,
                    front="How does Backpropagation optimize neural network parameters?",
                    back="By applying the calculus chain rule backward from the loss function, computing gradients to adjust weights via gradient descent.",
                    source_page=3,
                    review_status="known"
                ),
                Flashcard(
                    user_id=user.id,
                    book_id=book.id,
                    front="What is the key advantage of Self-Attention over RNNs?",
                    back="It processes all sequence tokens concurrently, dynamically weighing relationships across the entire sequence with massive parallelization.",
                    source_page=4,
                    review_status="needs_revision"
                ),
                Flashcard(
                    user_id=user.id,
                    book_id=book.id,
                    front="What problem does Retrieval-Augmented Generation solve for LLMs?",
                    back="It mitigates hallucinations and stale training data by grounding generated answers in verified document passages.",
                    source_page=4,
                    review_status="known"
                ),
                Flashcard(
                    user_id=user.id,
                    book_id=book.id,
                    front="What is Spaced Repetition (SRS)?",
                    back="A learning technique where review intervals expand progressively just as memory decay begins, maximizing long-term retention.",
                    source_page=5,
                    review_status="new"
                )
            ]
            db.add_all(flashcards)

            # 10. Learning Activities
            print("Seeding learning activities...")
            activities = [
                LearningActivity(user_id=user.id, activity_type="read", description=f"Read pages 1-3 in '{book.title}'", entity_id=book.id),
                LearningActivity(user_id=user.id, activity_type="summary", description=f"Generated AI summary for '{book.title}'", entity_id=summary.id),
                LearningActivity(user_id=user.id, activity_type="quiz", description=f"Completed quiz with 80% score in '{book.title}'", entity_id=quiz.id),
                LearningActivity(user_id=user.id, activity_type="flashcard", description=f"Reviewed 5 flashcards for '{book.title}'", entity_id=book.id),
            ]
            db.add_all(activities)

            db.commit()
            print("Successfully populated rich sample dataset for demo user!")
        else:
            print("Sample book already populated.")

    finally:
        db.close()

    print("\n" + "=" * 60)
    print(" LivingBooks AI - Demo Seed Completed Successfully!")
    print("=" * 60)
    print(" Demo Login Credentials:")
    print("   Email:    demo@livingbooks.ai")
    print("   Password: Password123!")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    seed()
