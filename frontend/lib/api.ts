// Thin client for calling the FastAPI backend from the frontend.
const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function getProblems(track?: string) {
  const url = track ? `${API_BASE}/api/problems?track=${track}` : `${API_BASE}/api/problems`;
  const res = await fetch(url);
  return res.json();
}
