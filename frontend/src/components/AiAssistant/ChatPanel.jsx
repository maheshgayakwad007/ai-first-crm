import { useSelector } from "react-redux";
import ChatInput from "./ChatInput";

export default function ChatPanel() {

    const messages = useSelector(
        state => state.chat.messages
    );

    return (
        <div className="chat-panel">

            <div className="chat-header">

                <h2>🤖 AI CRM Assistant</h2>

                <p>We are online!</p>

            </div>

            <div className="chat-history">

                <div className="ai-message">

                    👋 Hi Mahesh! <br />

                    I can help you log HCP interactions,
                    generate follow-ups and summaries.

                </div>

                {
                    messages.map((msg, index) => (

                        <div
                            key={index}
                            className={
                                msg.sender === "user"
                                    ? "user-message"
                                    : "ai-message"
                            }
                        >
                            {msg.text}
                        </div>

                    ))
                }

            </div>

            <ChatInput />

        </div>
    );
}