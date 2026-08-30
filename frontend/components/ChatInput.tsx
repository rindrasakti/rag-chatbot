"use client";
 
import { useState } from "react";
 
type Props = {
  onSend: (text: string) => void;
  disabled?: boolean;
};
 
export default function ChatInput({ onSend, disabled }: Props) {
  const [text, setText] = useState("");
 
  function submit(e: React.FormEvent) {
    e.preventDefault();
    const trimmed = text.trim();
    if (!trimmed || disabled) return;
    onSend(trimmed);
    setText("");
  }
 
  return (
    <form onSubmit={submit} className="flex gap-2 border-t bg-white p-4">
      <label htmlFor="pesan" className="sr-only">Tulis pertanyaan</label>
      <input
        id="pesan"
        value={text}
        onChange={(e) => setText(e.target.value)}
        disabled={disabled}
        placeholder="Tanyakan sesuatu tentang dokumen Anda..."
        className="flex-1 rounded-xl border border-slate-300 px-4 py-2.5 text-sm focus:border-teal-500 focus:outline-none"
      />
      <button
        type="submit"
        disabled={disabled || !text.trim()}
        className="rounded-xl bg-teal-600 px-5 py-2.5 text-sm font-medium text-white hover:bg-teal-700 disabled:opacity-40"
      >
        Kirim
      </button>
    </form>
  );
}
