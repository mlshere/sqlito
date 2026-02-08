import React from 'react';

export default function ModelSelector({ currentModel, onModelChange }) {
  const models = [
    { id: 'gpt-4o', name: 'GPT-4o (Senior Analyst)', desc: 'High accuracy, deep reasoning' },
    { id: 'gpt-4o-mini', name: 'GPT-4o-Mini (Fast Audit)', desc: 'Speed-optimized, efficient' }
  ];

  return (
    <div className="border border-[#00FF41] p-3 bg-black/80 mb-4">
      <h4 className="text-[10px] uppercase text-zinc-500 mb-2 tracking-widest">Select_Processing_Unit</h4>
      <div className="flex flex-col gap-2">
        {models.map((m) => (
          <button
            key={m.id}
            onClick={() => onModelChange(m.id)}
            className={`text-left p-2 border transition-all ${
              currentModel === m.id 
                ? 'bg-[#00FF41] text-black border-[#00FF41]' 
                : 'bg-black text-[#00FF41] border-[#00FF41]/30 hover:bg-green-900/20'
            }`}
          >
            <div className="text-xs font-bold uppercase">{m.name}</div>
            <div className={`text-[10px] ${currentModel === m.id ? 'text-black/70' : 'text-zinc-500'}`}>
              {m.desc}
            </div>
          </button>
        ))}
      </div>
    </div>
  );
}