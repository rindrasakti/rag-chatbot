import type { Source } from "@/lib/types";

type Handlers = {
  onConversationId?: (id: number) => void;
  onSources: (sources: Source[]) => void;
  onDelta: (text: string) => void;
  onError: (message: string) => void;
};

export async function streamChat(
  message: string,
  conversationId: number,
  h: Handlers,
) {
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, conversation_id: conversationId }),
  });

  if (!res.ok || !res.body) {
    h.onError("Tidak dapat terhubung ke server. Coba lagi sebentar lagi.");
    return;
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const parts = buffer.split("\n\n");
    buffer = parts.pop() ?? "";      // sisa potongan yang belum lengkap

    for (const part of parts) {
      if (!part.startsWith("data: ")) continue;
      const payload = part.slice(6).trim();
      if (payload === "[DONE]") return;

      try {
        const evt = JSON.parse(payload);
        if (evt.type === "conversation_id" && h.onConversationId) {
          h.onConversationId(evt.conversation_id);
        } else if (evt.type === "sources") {
          h.onSources(evt.sources);
        } else if (evt.type === "delta") {
          h.onDelta(evt.text);
        } else if (evt.type === "error") {
          h.onError(evt.message);
        }
      } catch {
        // abaikan potongan yang belum utuh
      }
    }
  }
}
