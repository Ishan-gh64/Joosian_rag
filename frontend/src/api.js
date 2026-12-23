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

// TODO: wire up once the backend has a delete endpoint.
export async function deleteDocument(documentId) {
  return Promise.resolve();
}

// TODO: wire up once the backend has a query endpoint.
export async function askQuestion(question, documentIds) {
  return Promise.resolve({
    answer: "Answering questions isn't implemented yet. This is a placeholder response.",
  });
}
