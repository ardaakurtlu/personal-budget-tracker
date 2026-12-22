import type { Summary, Transaction, TransactionCreate } from "./types";

declare global {
  interface Window {
    __CONFIG__?: { apiUrl?: string };
  }
}

// Set at container start (/config.js). The fallbacks are for the Vite dev server.
const API_URL =
  window.__CONFIG__?.apiUrl ?? import.meta.env.VITE_API_URL ?? "http://localhost:8000";

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API hatası (${res.status}): ${text}`);
  }
  return res.json() as Promise<T>;
}

export async function fetchTransactions(): Promise<Transaction[]> {
  const res = await fetch(`${API_URL}/transactions`);
  return handleResponse<Transaction[]>(res);
}

export async function createTransaction(
  data: TransactionCreate
): Promise<Transaction> {
  const res = await fetch(`${API_URL}/transactions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<Transaction>(res);
}

export async function fetchSummary(): Promise<Summary> {
  const res = await fetch(`${API_URL}/summary`);
  return handleResponse<Summary>(res);
}