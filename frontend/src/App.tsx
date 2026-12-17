import { useCallback, useEffect, useState } from "react";
import type { FormEvent } from "react";
import { createTransaction, fetchSummary, fetchTransactions } from "./api";
import type { Summary, Transaction, TransactionType } from "./types";
import "./App.css";

function App() {
  const [transactions, setTransactions] = useState<Transaction[]>([]);
  const [summary, setSummary] = useState<Summary | null>(null);
  const [type, setType] = useState<TransactionType>("expense");
  const [amount, setAmount] = useState("");
  const [category, setCategory] = useState("");
  const [description, setDescription] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const loadData = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const [txs, sum] = await Promise.all([
        fetchTransactions(),
        fetchSummary(),
      ]);
      setTransactions(txs);
      setSummary(sum);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Bilinmeyen hata");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect
    void loadData();
  }, [loadData]);

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    const parsedAmount = Number(amount);
    if (!parsedAmount || parsedAmount <= 0) {
      setError("Tutar 0'dan büyük olmalı.");
      return;
    }
    if (!category.trim()) {
      setError("Kategori boş olamaz.");
      return;
    }

    try {
      setError(null);
      await createTransaction({
        type,
        amount: parsedAmount,
        category: category.trim(),
        description: description.trim(),
      });
      setAmount("");
      setCategory("");
      setDescription("");
      await loadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "İşlem eklenemedi");
    }
  }

  const formatTL = (value: number) =>
    new Intl.NumberFormat("tr-TR", { style: "currency", currency: "TRY" }).format(value);

  return (
    <div className="container">
      <h1>Kişisel Bütçe Takibi</h1>

      {summary && (
        <div className="summary-grid">
          <div className="card income">
            <span>Gelir</span>
            <strong>{formatTL(summary.income)}</strong>
          </div>
          <div className="card expense">
            <span>Gider</span>
            <strong>{formatTL(summary.expense)}</strong>
          </div>
          <div className="card balance">
            <span>Bakiye</span>
            <strong>{formatTL(summary.balance)}</strong>
          </div>
        </div>
      )}

      {error && <p className="error">{error}</p>}

      <form className="transaction-form" onSubmit={handleSubmit}>
        <select value={type} onChange={(e) => setType(e.target.value as TransactionType)}>
          <option value="expense">Gider</option>
          <option value="income">Gelir</option>
        </select>
        <input
          type="number"
          step="0.01"
          min="0"
          placeholder="Tutar"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
        />
        <input
          type="text"
          placeholder="Kategori (ör. Market)"
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        />
        <input
          type="text"
          placeholder="Açıklama (opsiyonel)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <button type="submit">Ekle</button>
      </form>

      <h2>İşlemler</h2>
      {loading ? (
        <p>Yükleniyor...</p>
      ) : transactions.length === 0 ? (
        <p>Henüz işlem yok.</p>
      ) : (
        <ul className="transaction-list">
          {transactions.map((tx) => (
            <li key={tx.id} className={tx.type}>
              <div>
                <strong>{tx.category}</strong>
                {tx.description && <span className="desc"> — {tx.description}</span>}
              </div>
              <span className="amount">
                {tx.type === "income" ? "+" : "-"}
                {formatTL(tx.amount)}
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default App;