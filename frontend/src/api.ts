import type { Summary, Transaction, TransactionCreate } from "./types";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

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