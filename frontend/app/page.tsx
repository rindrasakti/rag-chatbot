"use client";

import { useEffect, useRef, useState } from "react";

import ChatInput from "@/components/ChatInput";
import MessageBubble from "@/components/MessageBubble";
import type { ChatMessage } from "@/lib/types";
import { streamChat } from "@/lib/chat";

export default function Home() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [loading, setLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number>(0);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSend(text: string) {
    const botId = crypto.randomUUID();

    setMessages((prev) => [
      ...prev,
      { id: crypto.randomUUID(), role: "user", content: text },
      { id: botId, role: "assistant", content: "", streaming: true },
    ]);
    setLoading(true);

    const perbarui = (ubah: (m: ChatMessage) => ChatMessage) =>
      setMessages((prev) => prev.map((m) => (m.id === botId ? ubah(m) : m)));

    await streamChat(text, conversationId, {
      onConversationId: (id) => setConversationId(id),
      onSources: (sources) => perbarui((m) => ({ ...m, sources })),
      onDelta: (delta) => perbarui((m) => ({ ...m, content: m.content + delta })),
      onError: (pesan) =>
        perbarui((m) => ({ ...m, content: `⚠ ${pesan}`, streaming: false })),
    });

    perbarui((m) => ({ ...m, streaming: false }));
    setLoading(false);
  }

 
  return (
    <main className="mx-auto flex h-screen max-w-3xl flex-col bg-white shadow-sm">
      <header className="border-b px-6 py-4">
        <h1 className="text-lg font-semibold text-slate-800">Asisten Dokumen Internal</h1>
        <p className="text-xs text-slate-500">Menjawab berdasarkan dokumen yang telah diunggah</p>
      </header>
 
      <section className="flex-1 overflow-y-auto px-6 py-6">
        {messages.length === 0 && (
          <p className="mt-10 text-center text-sm text-slate-400">
            Mulai dengan menanyakan sesuatu tentang dokumen Anda.
          </p>
        )}
        {messages.map((m) => (
          <MessageBubble key={m.id} message={m} />
        ))}
        <div ref={bottomRef} />
      </section>
 
      <ChatInput onSend={handleSend} disabled={loading} />
    </main>
  );
}
