import { useEffect, useRef, useState } from "react";
import { askQuestion, deleteDocument, getJobStatus, uploadDocuments } from "./api.js";

const POLL_INTERVAL_MS = 2000;
const FAILED_JOB_STATUSES = ["failed", "cancelled", "aborted"];
const BUSY_LABELS = { uploading: "Uploading", processing: "Processing", deleting: "Deleting" };

export default function App() {
  const [documents, setDocuments] = useState([]); // { document_id, job_id, name, status }
  // status: uploading | processing | ready | failed | deleting
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [asking, setAsking] = useState(false);
  const [askError, setAskError] = useState("");
  const fileInput = useRef(null);

  function setStatus(documentId, status) {
    setDocuments((prev) =>
      prev.map((d) => (d.document_id === documentId ? { ...d, status } : d))
    );
  }

  // Poll the ingestion jobs until each one has finished. A string, so the effect
  // only restarts when the set of unfinished jobs changes.
  const pendingJobs = documents
    .filter((d) => d.status === "processing")
    .map((d) => d.job_id)
    .join(",");

  useEffect(() => {
    if (!pendingJobs) return;
    let stopped = false;
    let timer;

    async function checkJob(jobId) {
      let jobStatus;
      try {
        jobStatus = await getJobStatus(jobId);
      } catch {
        return; // Temporary problem: try again on the next poll.
      }
      const failed = FAILED_JOB_STATUSES.includes(jobStatus);
      if (!failed && jobStatus !== "succeeded") return;
      setDocuments((prev) =>
        prev.map((d) =>
          String(d.job_id) === jobId && d.status === "processing"
            ? { ...d, status: failed ? "failed" : "ready" }
            : d
        )
      );
    }

    async function poll() {
      await Promise.all(pendingJobs.split(",").map(checkJob));
      if (!stopped) timer = setTimeout(poll, POLL_INTERVAL_MS);
    }

    poll();
    return () => {
      stopped = true;
      clearTimeout(timer);
    };
  }, [pendingJobs]);

  async function handleFiles(fileList) {
    const files = Array.from(fileList || []);
    if (files.length === 0 || uploading) return;

    // Show the files straight away under temporary ids until the backend assigns real ones.
    const placeholders = files.map((f) => ({
      document_id: `temp-${crypto.randomUUID()}`,
      name: f.name,
      status: "uploading",
    }));
    const isPlaceholder = (d) => placeholders.some((p) => p.document_id === d.document_id);

    setDocuments((prev) => [...prev, ...placeholders]);
    setUploading(true);
    setError("");
    try {
      const results = await uploadDocuments(files);
      // Keyed by id, because uploading the same content twice returns the same document.
      const uploaded = new Map(
        results.map((r, i) => [r.document_id, { ...r, name: files[i].name, status: "processing" }])
      );
      setDocuments((prev) => [
        ...prev.filter((d) => !isPlaceholder(d) && !uploaded.has(d.document_id)),
        ...uploaded.values(),
      ]);
    } catch (e) {
      setDocuments((prev) => prev.filter((d) => !isPlaceholder(d)));
      setError(e.message);
    } finally {
      setUploading(false);
      if (fileInput.current) fileInput.current.value = "";
    }
  }

  async function handleDelete(doc) {
    setError("");
    setStatus(doc.document_id, "deleting");
    try {
      await deleteDocument(doc.document_id);
      setDocuments((prev) => prev.filter((d) => d.document_id !== doc.document_id));
    } catch (e) {
      setStatus(doc.document_id, doc.status);
      setError(e.message);
    }
  }

  async function handleAsk(e) {
    e.preventDefault();
    if (!question.trim()) return;
    setAsking(true);
    setAskError("");
    setAnswer("");
    try {
      const res = await askQuestion(question);
      setAnswer(res.answer);
    } catch (e) {
      setAskError(e.message);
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
                {BUSY_LABELS[doc.status] && (
                  <span
                    className="spinner"
                    role="status"
                    aria-label={`${BUSY_LABELS[doc.status]} ${doc.name}`}
                    title={BUSY_LABELS[doc.status]}
                  />
                )}
                <span className="file-name" title={doc.name}>
                  {doc.name}
                </span>
                {doc.status === "failed" && <span className="failed">Failed</span>}
                <button
                  className="delete"
                  onClick={() => handleDelete(doc)}
                  disabled={doc.status === "uploading" || doc.status === "deleting"}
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

        {askError && <p className="error">{askError}</p>}
        {answer && <div className="answer">{answer}</div>}
      </main>
    </div>
  );
}
