
"use client";

import { useState, useRef, useEffect, FormEvent } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import "./chat.css";

interface Message {
    role: "user" | "model" | "error";
    content: string;
}

interface ChatResponse {
    user_message: string;
    bot_response: string;
}

export default function Home() {

    const [message, setMessage] = useState<string>("");
    const [messages, setMessages] = useState<Message[]>([]);
    const [loading, setLoading] = useState<boolean>(false);

    const bottomRef = useRef<HTMLDivElement>(null);

    // Automatically scroll to latest message
    useEffect(() => {
        bottomRef.current?.scrollIntoView({
            behavior: "smooth"
        });
    }, [messages, loading]);


    // Send message to FastAPI
    const sendMessage = async (e: FormEvent<HTMLFormElement>) => {

        e.preventDefault();

        if (!message.trim() || loading) return;

        const userMessage = message.trim();

        setMessages((previous) => [
            ...previous,
            {
                role: "user",
                content: userMessage
            }
        ]);

        setMessage("");
        setLoading(true);

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/chat",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        message: userMessage
                    })
                }
            );

            const data: ChatResponse = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.user_message || "Failed to get chatbot response"
                );
            }

            setMessages((previous) => [
                ...previous,
                {
                    role: "model",
                    content: data.bot_response
                }
            ]);

        } catch (error) {

            const errorMessage =
                error instanceof Error
                    ? error.message
                    : "Something went wrong.";

            setMessages((previous) => [
                ...previous,
                {
                    role: "error",
                    content: errorMessage
                }
            ]);

        } finally {

            setLoading(false);

        }
    };


    // Clear current screen
    const clearChat = () => {

        if (loading) return;

        setMessages([]);

    };


    return (

        <main className="chat-page">

            <section className="chat-container">

                {/* Header */}
                <header className="chat-header">

                    <div className="brand">

                        <div className="brand-icon">
                            AI
                        </div>

                        <div>
                            <h1>Astra AI</h1>

                            <p>
                                <span className="online-dot"></span>
                                Gemini AI Assistant
                            </p>
                        </div>

                    </div>

                    <button
                        className="clear-button"
                        onClick={clearChat}
                        disabled={loading}
                    >
                        New Chat
                    </button>

                </header>


                {/* Chat messages */}
                <div className="chat-body">

                    {messages.length === 0 && (

                        <div className="welcome">

                            <div className="welcome-icon">
                                ✨
                            </div>

                            <h2>How can I help you today?</h2>

                            <p>
                                Ask me anything. I'm here to help you
                                learn, create and solve problems.
                            </p>

                            <div className="suggestions">

                                <button
                                    type="button"
                                    onClick={() => setMessage("Explain Python in simple words")}
                                >
                                    Explain Python
                                </button>

                                <button
                                    type="button"
                                    onClick={() => setMessage("What is artificial intelligence?")}
                                >
                                    What is AI?
                                </button>

                                <button
                                    type="button"
                                    onClick={() => setMessage("Give me a beginner project idea")}
                                >
                                    Project ideas
                                </button>

                            </div>

                        </div>

                    )}


                    {messages.map((msg, index) => (

                        <div
                            key={index}
                            className={`message-row ${msg.role}`}
                        >

                            <div className="avatar">

                                {msg.role === "user"
                                    ? "You"
                                    : msg.role === "error"
                                        ? "!"
                                        : "AI"}

                            </div>

                            <div className="message-content">

                                <span className="sender">

                                    {msg.role === "user"
                                        ? "You"
                                        : msg.role === "error"
                                            ? "Error"
                                            : "Astra AI"}

                                </span>

                                <div className="message-bubble">

                                    {msg.role === "model" ? (

                                        <ReactMarkdown remarkPlugins={[remarkGfm]}>
                                            {msg.content
                                                .replace(/\\n/g, "\n")
                                                .replace(/&#x20;/g, " ")}
                                        </ReactMarkdown>

                                    ) : (
                                        msg.content
                                    )}

                                </div>

                            </div>

                        </div>

                    ))}


                    {/* Loading animation */}
                    {loading && (

                        <div className="message-row model">

                            <div className="avatar">
                                AI
                            </div>

                            <div className="message-content">

                                <span className="sender">
                                    Astra AI
                                </span>

                                <div className="message-bubble typing">

                                    <span></span>
                                    <span></span>
                                    <span></span>

                                </div>

                            </div>

                        </div>

                    )}

                    <div ref={bottomRef}></div>

                </div>


                {/* Message input */}
                <form
                    className="chat-input-area"
                    onSubmit={sendMessage}
                >

                    <input
                        type="text"
                        placeholder="Message Astra AI..."
                        value={message}
                        onChange={(e) => setMessage(e.target.value)}
                        disabled={loading}
                    />

                    <button
                        type="submit"
                        disabled={!message.trim() || loading}
                    >
                        {loading ? "..." : "➤"}
                    </button>

                </form>

                <p className="footer-text">
                    Astra AI can make mistakes. Verify important information.
                </p>

            </section>

        </main>
    );
}
