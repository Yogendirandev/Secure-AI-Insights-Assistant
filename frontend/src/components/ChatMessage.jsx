import ReactMarkdown from "react-markdown";

export default function ChatMessage({ role, text }) {
  return (
    <div
      style={{
        marginBottom: "16px",
        display: "flex",
        justifyContent: role === "user" ? "flex-end" : "flex-start",
      }}
    >
      <div
        style={{
          background: role === "user" ? "#2563eb" : "#1f2937",

          color: "white",

          padding: "12px 16px",

          borderRadius: "12px",

          maxWidth: "80%",

          overflowWrap: "break-word",
        }}
      >
        <ReactMarkdown>{text || ""}</ReactMarkdown>
      </div>
    </div>
  );
}
