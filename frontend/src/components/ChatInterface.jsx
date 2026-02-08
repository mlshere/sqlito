import React, { useState, useRef, useEffect } from 'react';

export default function ChatInterface({ onSend, history, loading }) {
  const [input, setInput] = useState("");
  const scrollRef = useRef(null);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [history]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;
    onSend(input);
    setInput("");
  };

  return (
    <div className="flex flex-col h-[600px] border border-[#00FF41] bg-black/40">
      <div className="flex-1 overflow-y-auto p-4 space-y-4 custom-scrollbar">
        {/* Sample Questions Hint [cite: 44-55] */}
        {history.length === 0 && (
          <div className="text-[10px] text-zinc-500 border border-zinc-800 p-2">
            SYSTEM READY. SUGGESTED QUERIES: <br/>
            - "Show top 5 customers by purchase amount" [cite: 46] <br/>
            - "Which category made most revenue this quarter?" [cite: 47]
          </div>
        )}

        {history.map((msg, i) => (
          <div key={i} className="space-y-2">
            <div className="flex gap-2">
              <span className="text-white opacity-50 shrink-0">USER_ID:</span>
              <span className="text-white font-bold">{msg.question} </span>
            </div>
          </div>
        ))}
        {loading && <div className="text-xs animate-pulse">BUDDY_IS_THINKING...</div>}
        <div ref={scrollRef} />
      </div>

      <form onSubmit={handleSubmit} className="border-t border-[#00FF41] p-2 bg-black flex gap-2">
        <span className="text-xl font-bold">{'>'}</span>
        <input 
          autoFocus
          value={input}
          onChange={(e) => setInput(e.target.value)}
          className="bg-transparent border-none outline-none flex-1 text-[#00FF41] placeholder:opacity-30"
          placeholder="ENTER NATURAL LANGUAGE COMMAND..."
        />
      </form>
    </div>
  );
}