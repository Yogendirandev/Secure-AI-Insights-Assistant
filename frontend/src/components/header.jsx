import { ShieldCheck } from "lucide-react";

export default function Header() {
  return (
    <div className="header">
      <div className="header-left">
        <ShieldCheck size={28} />
        <h2>Secure AI Insights Assistant</h2>
      </div>
    </div>
  );
}
