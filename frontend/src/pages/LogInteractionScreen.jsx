import InteractionForm from "../components/InteractionForm/InteractionForm";

import ChatPanel from "../components/AiAssistant/ChatPanel";

export default function LogInteractionScreen() {
  return (
    <div className="container">

      <div className="left">
        <InteractionForm />
      </div>

      <div className="right">
        <ChatPanel />
      </div>

    </div>
  );
}