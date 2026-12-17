export type TransactionType = "income" | "expense";

export interface Transaction {
  id: number;
  type: TransactionType;
  amount: number;
  category: string;
  description: string;
}

export interface TransactionCreate {
  type: TransactionType;
  amount: number;
  category: string;
  description?: string;
}

export interface Summary {
  income: number;
  expense: number;
  balance: number;
}