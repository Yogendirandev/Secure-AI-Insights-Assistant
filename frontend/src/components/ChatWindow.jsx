import ChatMessage from "./ChatMessage";

export default function ChatWindow({ messages }) {
  return (
    <div className="chat-window">
      {messages.map((msg, index) => (
        <ChatMessage key={index} role={msg.role} text={msg.text} />
      ))}
    </div>
  );
}
