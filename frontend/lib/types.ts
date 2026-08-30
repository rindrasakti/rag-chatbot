export type Source = {
  source: string;
  chunk_index: number;
  score: number;
};
 
export type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  sources?: Source[];
  streaming?: boolean;
};
