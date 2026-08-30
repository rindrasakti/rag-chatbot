import type { ChatMessage } from "@/lib/types";
 
export default function MessageBubble({ message }: { message: ChatMessage }) {
  const isUser = message.role === "user";
 
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"} mb-4`}>
      <div
        className={`max-w-[80%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${
          isUser
            ? "bg-teal-600 text-white rounded-br-sm"
            : "bg-slate-100 text-slate-900 rounded-bl-sm"
        }`}
      >
        <p className="whitespace-pre-wrap">{message.content}</p>
 
        {message.sources && message.sources.length > 0 && (
          <div className="mt-3 flex flex-wrap gap-1.5 border-t border-slate-300/60 pt-2">
            {message.sources.map((s, i) => (
              <span
                key={`${s.source}-${s.chunk_index}`}
                title={`Skor kemiripan: ${s.score.toFixed(3)}`}
                className="rounded-full bg-white px-2 py-0.5 text-xs text-slate-600 ring-1 ring-slate-300"
              >
                [{i + 1}] {s.source}
              </span>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
