import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";

import { updateFormFields } from "../../redux/interactionFormSlice";
import { addMessage } from "../../redux/chatSlice";

import { sendMessage } from "../../api/chatApi";

export default function ChatInput() {

    const [text, setText] = useState("");

    const dispatch = useDispatch();

    const currentForm = useSelector(
        state => state.interactionForm
    );

    const startVoice = () => {

        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            alert("Speech Recognition not supported");
            return;
        }

        const recognition =
            new SpeechRecognition();

        recognition.lang = "en-US";

        recognition.start();

        recognition.onresult = (event) => {

            const transcript =
                event.results[0][0].transcript;

            setText(transcript);
        };
    };

    const handleSend = async () => {

        if (!text.trim()) return;

        try {

            dispatch(
                addMessage({
                    sender: "user",
                    text: text
                })
            );

            const data = await sendMessage(
                text,
                currentForm
            );

            dispatch(
                updateFormFields(
                    data.fields
                )
            );

            dispatch(
                addMessage({
                    sender: "ai",
                    text: data.message
                })
            );

            setText("");

        } catch (error) {

            console.error(error);

            dispatch(
                addMessage({
                    sender: "ai",
                    text: "❌ Something went wrong."
                })
            );
        }
    };

    return (

        <div className="chat-input-container">

            <button
                className="icon-btn"
                title="Attach File"
            >
                ➕
            </button>

            <button
                className="icon-btn"
                onClick={startVoice}
                title="Voice Input"
            >
                🎤
            </button>

            <input
                value={text}
                onChange={(e) =>
                    setText(e.target.value)
                }
                placeholder="Describe interaction, ask for summary, follow ups..."
            />

            <button
                className="send-btn"
                onClick={handleSend}
            >
                ➤
            </button>

        </div>

    );
}