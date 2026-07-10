import { useSelector } from "react-redux";

export default function InteractionForm() {

    const form = useSelector(
        (state) => state.interactionForm
    );

    return (

        <div>

            <h2>🏥 HCP Interaction Dashboard</h2>

            <div className="form-grid">

                <input
                    value={form.hcpName}
                    readOnly
                    placeholder="HCP Name"
                />

                <input
                    value={form.interactionType}
                    readOnly
                    placeholder="Interaction Type"
                />

                <input
                    value={form.date}
                    readOnly
                    placeholder="Date"
                />

                <input
                    value={form.time}
                    readOnly
                    placeholder="Time"
                />

                <input
                    value={form.attendees}
                    readOnly
                    placeholder="Attendees"
                />

                <input
                    value={form.sentiment}
                    readOnly
                    placeholder="Sentiment"
                />

                <textarea
                    className="full-width"
                    value={form.topicsDiscussed}
                    readOnly
                    placeholder="Topics Discussed"
                />

                <textarea
                    className="full-width"
                    value={form.materialsShared}
                    readOnly
                    placeholder="Materials Shared"
                />

                <textarea
                    className="full-width"
                    value={form.outcomes}
                    readOnly
                    placeholder="Outcomes"
                />

                <textarea
                    className="full-width"
                    value={form.followUpActions}
                    readOnly
                    placeholder="Follow Up Actions"
                />

                <textarea
                    className="full-width"
                    value={form.aiSuggestedFollowUps}
                    readOnly
                    placeholder="AI Suggested Follow Ups"
                />

            </div>

        </div>

    );
}