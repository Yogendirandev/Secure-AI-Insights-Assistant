import { Database, FileText, BarChart3, Shield, Plus } from "lucide-react";

export default function Sidebar() {
  const handleNewChat = () => {
    window.dispatchEvent(new Event("new-chat"));
  };

  return (
    <div className="sidebar">
      <h2>Modules</h2>

      <button className="new-chat-btn" onClick={handleNewChat}>
        <Plus size={18} />
        New Chat
      </button>

      <div className="sidebar-item">
        <Database size={18} />
        SQL Agent
      </div>

      <div className="sidebar-item">
        <FileText size={18} />
        PDF Agent
      </div>

      <div className="sidebar-item">
        <BarChart3 size={18} />
        Visualization
      </div>

      <div className="sidebar-item">
        <Shield size={18} />
        Security Layer
      </div>
    </div>
  );
}
