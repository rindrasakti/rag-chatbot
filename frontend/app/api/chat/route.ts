const API_URL = process.env.BACKEND_URL ?? "http://localhost:8000";
 
export const runtime = "nodejs";
 
export async function POST(req: Request) {
  const body = await req.text();
 
  const upstream = await fetch(`${API_URL}/api/chat/stream`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body,
  });
 
  if (!upstream.ok || !upstream.body) {
    return new Response(
      JSON.stringify({ error: `Backend membalas ${upstream.status}` }),
      { status: 502, headers: { "Content-Type": "application/json" } },
    );
  }
 
  return new Response(upstream.body, {
    headers: {
      "Content-Type": "text/event-stream",
      "Cache-Control": "no-cache",
      Connection: "keep-alive",
    },
  });
}
