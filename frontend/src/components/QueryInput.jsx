import { useState } from "react";

export default function QueryInput({ onSend, loading, onStop }) {
  const [query, setQuery] = useState("");

  const handleSend = () => {
    if (!query.trim()) return;

    onSend(query);

    // CLEAR INPUT
    setQuery("");
  };

  return (
    <div className="query-input-container">
      <input
        type="text"
        placeholder="Ask business insights..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            handleSend();
          }
        }}
      />

      <button
        onClick={handleSend}
        disabled={!query.trim()}
        className={!query.trim() ? "disabled-btn" : ""}
      >
        Send
      </button>

      <button className="clear-btn" onClick={() => setQuery("")}>
        Clear
      </button>

      {loading && (
        <button className="stop-btn" onClick={onStop}>
          Stop
        </button>
      )}
    </div>
  );
}
