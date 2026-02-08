import React from 'react';

export default function RetroTerminal({ children }) {
  return (
    <div className="relative min-h-screen bg-black overflow-hidden selection:bg-[#00FF41] selection:text-black">
      {/* The CRT Scanline Layer */}
      <div className="pointer-events-none fixed inset-0 z-50 overflow-hidden">
        <div className="absolute inset-0 bg-[linear-gradient(rgba(18,16,16,0)_50%,rgba(0,0,0,0.25)_50%),linear-gradient(90deg,rgba(255,0,0,0.06),rgba(0,255,0,0.02),rgba(0,0,255,0.06))] bg-[length:100%_2px,3px_100%]" />
      </div>
      
      {/* Subtle Flickering Effect */}
      <div className="animate-[flicker_0.15s_infinite] opacity-[0.03] pointer-events-none fixed inset-0 z-40 bg-white" />

      {/* Main Content Content Container */}
      <div className="relative z-10">
        {children}
      </div>

      <style jsx global>{`
        @keyframes flicker {
          0% { opacity: 0.02739; }
          5% { opacity: 0.01521; }
          10% { opacity: 0.03421; }
          100% { opacity: 0.02423; }
        }
      `}</style>
    </div>
  );
}