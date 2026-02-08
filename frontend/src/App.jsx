import React, { useState } from 'react';
import axios from 'axios';
import Header from './components/Header';
import ChatInterface from './components/ChatInterface';
import DataDisplay from './components/DataDisplay';
import ModelSelector from './components/ModelSelector';
import RetroTerminal from './components/RetroTerminal';

function App() {
  const [model, setModel] = useState("gpt-4o-mini");
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleQuery = async (question) => {
    setLoading(true);
    try {
      const apiUrl = import.meta.env.VITE_API_URL || "http://localhost:8000";
      const res = await axios.post(`${apiUrl}/ask`, {
        question,
        model_name: model,
        session_id: "user_contest_session"
      });
      // Add result to history to maintain context [cite: 37]
      setHistory(prev => [...prev, { question, ...res.data.output }]);
    } catch (err) {
      console.error("Link Failure:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <RetroTerminal>
      <div className="p-6 max-w-7xl mx-auto">
        <Header />
        <div className="grid grid-cols-12 gap-6 mt-6">
          <aside className="col-span-12 lg:col-span-3">
            <ModelSelector currentModel={model} onModelChange={setModel} />
            <div className="border border-[#00FF41]/30 p-3 text-[10px] text-zinc-500 italic">
              System_Logs: Connection established with SQLite node. Ready for natural language parsing. [cite: 14]
            </div>
          </aside>
          
          <div className="col-span-12 lg:col-span-4">
            <ChatInterface onSend={handleQuery} history={history} loading={loading} />
          </div>

          <div className="col-span-12 lg:col-span-5">
            <DataDisplay currentResult={history[history.length - 1]} />
          </div>
        </div>
      </div>
    </RetroTerminal>
  );
}

export default App;