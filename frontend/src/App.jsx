import { useState, useRef, useEffect } from "react";

import Sidebar from "./components/Sidebar";
import Header from "./components/Header";
import HeroSection from "./components/HeroSection";
import ChatWindow from "./components/ChatWindow";
import QueryInput from "./components/QueryInput";
import LoadingAnimation from "./components/LoadingAnimation";
import SourceTrace from "./components/SourceTrace";
import ChartRenderer from "./components/ChartRenderer";

import { sendQuery } from "./services/api";

import "./index.css";

export default function App() {
  const [messages, setMessages] = useState([]);

  const [loading, setLoading] = useState(false);

  const [sources, setSources] = useState([]);

  const [chartData, setChartData] = useState(null);

  const abortRef = useRef(false);

  /*
    NEW CHAT FEATURE
  */

  useEffect(() => {
    const startNewChat = () => {
      setMessages([]);

      setSources([]);

      setChartData(null);

      setLoading(false);
    };

    window.addEventListener("new-chat", startNewChat);

    return () => {
      window.removeEventListener("new-chat", startNewChat);
    };
  }, []);

  /*
    CLEAR CHAT FEATURE
  */

  useEffect(() => {
    const clearAll = () => {
      setMessages([]);

      setSources([]);

      setChartData(null);
    };

    window.addEventListener("clear-chat", clearAll);

    return () => {
      window.removeEventListener("clear-chat", clearAll);
    };
  }, []);

  /*
    SEND QUERY
  */

  const handleSend = async (query) => {
    abortRef.current = false;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        text: query,
      },
    ]);

    setLoading(true);

    try {
      const response = await sendQuery(query);

      if (abortRef.current) return;

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: response.answer || "No response generated.",
        },
      ]);

      setSources([`Agent Used: ${response.source || "Unknown"}`]);

      setChartData(response.chart || null);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "Error fetching response.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  /*
    STOP BUTTON
  */

  const stopRequest = () => {
    abortRef.current = true;

    setLoading(false);
  };

  return (
    <div className="app-container">
      <Sidebar />

      <div className="main-content">
        <Header />

        <HeroSection />

        <ChatWindow messages={messages} />

        {loading && <LoadingAnimation />}

        <ChartRenderer chartData={chartData} />

        <SourceTrace sources={sources} />

        <QueryInput
          onSend={handleSend}
          loading={loading}
          onStop={stopRequest}
        />
      </div>
    </div>
  );
}
