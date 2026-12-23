import { useRef, useState } from "react";
import { askQuestion, deleteDocument, uploadDocuments } from "./api.js";

export default function App() {
  const [documents, setDocuments] = useState([]); // { document_id, job_id, name }
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [asking, setAsking] = useState(false);
  const fileInput = useRef(null);

  async function handleFiles(fileList) {
    const files = Array.from(fileList || []);
    if (files.length === 0) return;

    setUploading(true);
    setError("");
    try {
      const results = await uploadDocuments(files);
      const uploaded = results.map((r, i) => ({ ...r, name: files[i].name }));
      setDocuments((prev) => [...prev, ...uploaded]);
    } catch (e) {
      setError(e.message);
    } finally {
      setUploading(false);
      if (fileInput.current) fileInput.current.value = "";
    }
  }

  async function handleDelete(documentId) {
    await deleteDocument(documentId);
    setDocuments((prev) => prev.filter((d) => d.document_id !== documentId));
  }

  async function handleAsk(e) {
    e.preventDefault();
    if (!question.trim()) return;
    setAsking(true);
    try {
      const res = await askQuestion(question, documents.map((d) => d.document_id));
      setAnswer(res.answer);
    } finally {
      setAsking(false);
    }
  }

  return (
    <div className="layout">
      <aside className="sidebar">
        <h2>Your files</h2>
        {documents.length === 0 ? (
          <p className="muted">No files uploaded yet.</p>
        ) : (
          <ul className="file-list">
            {documents.map((doc) => (
              <li key={doc.document_id}>
                <span className="file-name" title={doc.name}>
                  {doc.name}
                </span>
                <button
                  className="delete"
                  onClick={() => handleDelete(doc.document_id)}
                  aria-label={`Delete ${doc.name}`}
                >
                  Delete
                </button>
              </li>
            ))}
          </ul>
        )}
      </aside>

      <main className="main">
        <h1>AgentRag</h1>

        <section
          className="dropzone"
          onDragOver={(e) => e.preventDefault()}
          onDrop={(e) => {
            e.preventDefault();
            handleFiles(e.dataTransfer.files);
          }}
        >
          <p>Drag files here, or</p>
          <button onClick={() => fileInput.current?.click()} disabled={uploading}>
            {uploading ? "Uploading…" : "Choose files"}
          </button>
          <input
            ref={fileInput}
            type="file"
            multiple
            hidden
            onChange={(e) => handleFiles(e.target.files)}
          />
          {error && <p className="error">{error}</p>}
        </section>

        <form className="ask" onSubmit={handleAsk}>
          <input
            type="text"
            placeholder="Ask me anything about these files"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />
          <button type="submit" disabled={asking || !question.trim()}>
            {asking ? "Asking…" : "Ask"}
          </button>
        </form>

        {answer && <div className="answer">{answer}</div>}
      </main>
    </div>
  );
}
