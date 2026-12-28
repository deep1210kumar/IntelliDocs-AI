
import streamlit as st
from pathlib import Path
import uuid

from utils.document_processor import (
    load_pdf,
    load_image,
    understand_image
)

from utils.vector_store import add_documents
from utils.agent import generate_answer


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Document Intelligence Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Document Intelligence Assistant")

st.caption(
    "Upload multiple PDFs and images, then ask questions about them."
)


# --------------------------------
# 2. CREATE UPLOAD FOLDERS
# --------------------------------

PDF_FOLDER = Path("uploads/pdfs")
IMAGE_FOLDER = Path("uploads/images")

PDF_FOLDER.mkdir(parents=True, exist_ok=True)
IMAGE_FOLDER.mkdir(parents=True, exist_ok=True)


# --------------------------------
# 3. SESSION STATE
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_sources" not in st.session_state:
    st.session_state.current_sources = []

if "active_session_id" not in st.session_state:
    st.session_state.active_session_id = None


# --------------------------------
# 4. SIDEBAR FILE UPLOAD
# --------------------------------

with st.sidebar:

    st.header("📁 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDFs or Images",
        type=["pdf", "png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    process_button = st.button(
        "Process Documents",
        use_container_width=True
    )

    if process_button:

        if not uploaded_files:

            st.warning("Please upload at least one document.")

        else:

            # Create a new session for this group of documents
            new_session_id = str(uuid.uuid4())

            new_sources = []
            all_documents = []

            try:

                st.session_state.messages = []

                with st.spinner("Processing your documents..."):

                    for uploaded_file in uploaded_files:

                        file_extension = Path(
                            uploaded_file.name
                        ).suffix.lower()

                        # Unique filename for every uploaded file
                        unique_name = (
                            f"{new_session_id}_{uploaded_file.name}"
                        )

                        if file_extension == ".pdf":

                            save_path = PDF_FOLDER / unique_name

                            with open(save_path, "wb") as file:
                                file.write(uploaded_file.getbuffer())

                            documents = load_pdf(save_path)

                        else:

                            save_path = IMAGE_FOLDER / unique_name

                            with open(save_path, "wb") as file:
                                file.write(uploaded_file.getbuffer())

                            image_data = load_image(save_path)

                            image_description = understand_image(
                                save_path
                            )

                            documents = [{
                                "content": image_description,
                                "metadata": image_data["metadata"]
                            }]

                        # Add session ID to every document chunk
                        for document in documents:

                            document["metadata"]["session_id"] = (
                                new_session_id
                            )

                        all_documents.extend(documents)

                        new_sources.append(unique_name)

                    # Store all uploaded documents in ChromaDB
                    add_documents(all_documents)

                # Activate only the newly uploaded document group
                st.session_state.current_sources = new_sources
                st.session_state.active_session_id = new_session_id

                st.success(
                    f"{len(new_sources)} document(s) processed successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(f"Error processing documents: {e}")


# --------------------------------
# 5. ACTIVE DOCUMENTS
# --------------------------------

if st.session_state.current_sources:

    st.sidebar.success("Active documents:")

    for source in st.session_state.current_sources:

        st.sidebar.write(f"📄 {source.split('_', 1)[-1]}")

else:

    st.info(
        "Please upload and process documents to start chatting."
    )


# --------------------------------
# 6. DISPLAY CHAT HISTORY
# --------------------------------

st.subheader("💬 Chat with Your Documents")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------
# 7. CHAT INPUT AND AI RESPONSE
# --------------------------------

question = st.chat_input(
    "Ask anything about your uploaded documents...",
    disabled=not st.session_state.current_sources
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating answer..."):

            try:

                chat_history = st.session_state.messages[:-1]

                answer = generate_answer(
                    question,
                    chat_history,
                    st.session_state.active_session_id
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# --------------------------------
# 8. CLEAR CHAT
# --------------------------------

with st.sidebar:

    st.divider()

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()
