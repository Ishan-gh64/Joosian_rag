const API_BASE = "/api/v1";

// Uploads files to the backend. Returns [{ document_id, job_id }] in the same order as `files`.
export async function uploadDocuments(files) {
  const form = new FormData();
  for (const file of files) form.append("files", file);

  const res = await fetch(`${API_BASE}/documents/upload`, { method: "POST", body: form });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Upload failed (${res.status}): ${text}`);
  }
  const data = await res.json();
  return data.documents;
}

// Deletes a document, its embeddings and its stored file.
export async function deleteDocument(documentId) {
  const res = await fetch(`${API_BASE}/documents/${documentId}`, { method: "DELETE" });
  // 404 means it's already gone, which is what we wanted.
  if (!res.ok && res.status !== 404) {
    const text = await res.text();
    throw new Error(`Delete failed (${res.status}): ${text}`);
  }
}

// Returns the ingestion job's status: todo | doing | succeeded | failed | cancelled | aborted
export async function getJobStatus(jobId) {
  const res = await fetch(`${API_BASE}/jobs/${jobId}`);
  if (res.status === 404) return "failed";
  if (!res.ok) throw new Error(`Status check failed (${res.status})`);
  const data = await res.json();
  return data.status;
}

// Asks a question about all ingested documents. Returns { answer }.
export async function askQuestion(question) {
  const params = new URLSearchParams({ query: question });
  const res = await fetch(`${API_BASE}/ask/?${params}`);
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Question failed (${res.status}): ${text}`);
  }
  return res.json();
}
