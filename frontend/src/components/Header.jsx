import React from 'react';

export default function Header({ model, setModel }) {
  return (
    <header className="border-b-2 border-[#00FF41] pb-4 flex justify-between items-end">
      <div>
        <h1 className="text-3xl font-black tracking-tighter text-white">
          SQL_QUERY_BUDDY_v1.0 [cite: 1, 11]
        </h1>
        <p className="text-xs opacity-70 mt-1">
          STATUS: <span className="animate-pulse">● ONLINE</span> | 
          LOC: RETAIL_COMMERCE_DB [cite: 74]
        </p>
      </div>
      
      <div className="flex flex-col items-end gap-1">
        <label className="text-[10px] uppercase text-zinc-500">Analysis_Engine</label>
        <select 
          value={model}
          onChange={(e) => setModel(e.target.value)}
          className="bg-black border border-[#00FF41] text-[#00FF41] text-xs p-1 outline-none hover:bg-green-950 transition-colors"
        >
          <option value="gpt-4o">GPT-4o (Senior Analyst)</option>
          <option value="gpt-4o-mini">GPT-4o-Mini (Quick Audit)</option>
        </select>
      </div>
    </header>
  );
}