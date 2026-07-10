import { createSlice } from "@reduxjs/toolkit";

const initialState = {
    hcpName: "",
    interactionType: "",
    date: "",
    time: "",
    attendees: "",
    topicsDiscussed: "",
    materialsShared: "",
    samplesDistributed: "",
    sentiment: "",
    outcomes: "",
    followUpActions: "",
    aiSuggestedFollowUps: "",
};

const interactionFormSlice = createSlice({
    name: "interactionForm",
    initialState,

    reducers: {
        updateFormFields: (state, action) => {
            Object.assign(state, action.payload);
        },
    },
});

export const { updateFormFields } =
    interactionFormSlice.actions;

export default interactionFormSlice.reducer;