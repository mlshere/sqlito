export default function DataDisplay({ currentResult }) {
  if (!currentResult) return (
    <div className="border-4 border-[#00FF41] h-full flex items-center justify-center bg-black/40">
      <div className="animate-pulse tracking-[0.2em] underline">LINK_IDLE: AWAITING_STREAM</div>
    </div>
  );

  return (
    <div className="flex flex-col h-full gap-2 p-1">
      {/* 1. SQL Box (Mandatory Output) [cite: 41] */}
      <div className="border-2 border-[#00FF41] bg-black p-2">
        <div className="bg-[#00FF41] text-black text-[10px] font-bold px-2 py-0.5 mb-2 w-fit">SQL_QUERY_GENERATED</div>
        <pre className="text-blue-400 text-xs overflow-x-auto whitespace-pre-wrap">{currentResult.sql}</pre>
        <div className="text-[10px] mt-1 italic text-zinc-500">// {currentResult.explanation} [cite: 33]</div>
      </div>

      {/* 2. Insight Narrative (Strategic Value) [cite: 43] */}
      <div className="border-2 border-amber-500 bg-black p-2">
        <div className="bg-amber-500 text-black text-[10px] font-bold px-2 py-0.5 mb-1 w-fit">EXECUTIVE_SUMMARY</div>
        <p className="text-amber-200 text-sm italic font-serif">"{currentResult.insight}"</p>
      </div>

      {/* 3. Data Table (Raw Output) [cite: 42] */}
      <div className="flex-1 border-2 border-[#00FF41] bg-black overflow-auto p-2">
        <div className="bg-[#00FF41] text-black text-[10px] font-bold px-2 py-0.5 mb-2 w-fit">RAW_DATA_STRUCTURE</div>
        <table className="w-full text-[10px] text-left border-collapse">
          <thead className="sticky top-0 bg-zinc-900 border-b border-[#00FF41]/30">
            <tr>{Object.keys(currentResult.data[0] || {}).map(k => <th key={k} className="p-1 uppercase text-[#00FF41]">{k}</th>)}</tr>
          </thead>
          <tbody>
            {currentResult.data.map((row, i) => (
              <tr key={i} className="border-b border-[#00FF41]/10 hover:bg-green-950/30">
                {Object.values(row).map((v, j) => <td key={j} className="p-1 text-zinc-300">{String(v)}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}