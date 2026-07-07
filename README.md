# 🏠 HomeHunter AI — Multi-Agent Real Estate Assistant

HomeHunter AI is a multi-agent AI system that helps users find, evaluate, and select real estate properties using LLM reasoning, tools, and orchestration.

It demonstrates a real-world agent architecture where multiple specialized agents collaborate to solve a user request.

## 🚀 What It Does

Given a user request like:
> "I want a 2 bedroom apartment in California under $800,000 near good schools"

The system:
1. **Converts** the request into structured requirements (Planner Agent)
2. **Searches** a local property dataset (Property Search Tool)
3. **Filters and ranks** listings (Listing Agent)
4. **Generates** negotiation strategies (Negotiation Agent)
5. **Produces** a final AI recommendation (Recommendation Agent)

## 🧠 System Architecture

```text
                ┌──────────────────────────────┐
                │        USER INPUT            │
                │ "2 BHK in California..."     │
                └─────────────┬────────────────┘
                              │
                              ▼
                ┌──────────────────────────────┐
                │     ORCHESTRATOR LAYER       │
                │ HomeHunterOrchestrator       │
                └─────────────┬────────────────┘
                              │
      ┌───────────────────────┼────────────────────────┐
      │                       │                        │
      ▼                       ▼                        ▼
┌──────────────┐    ┌────────────────┐    ┌────────────────────┐
│ PLANNER AGENT │    │ LISTING AGENT  │    │ NEGOTIATION AGENT  │
│ (Gemini LLM)  │    │ (Rules/Filter) │    │ (Pricing Strategy) │
└──────┬────────┘    └──────┬─────────┘    └────────┬───────────┘
       │                   │                        │
       ▼                   ▼                        ▼
Structured JSON     Filtered Properties     Offer Recommendations

                              │
                              ▼
                ┌──────────────────────────────┐
                │ RECOMMENDATION AGENT         │
                │ (Gemini LLM reasoning)       │
                └─────────────┬────────────────┘
                              │
                              ▼
                ┌──────────────────────────────┐
                │ FINAL RESPONSE GENERATION    │
                │ Best Property + Explanation  │
                └─────────────┬────────────────┘
                              │
                              ▼
                ┌──────────────────────────────┐
                │     STREAMLIT FRONTEND       │
                │  Cards + Tables + UI View    │
                └──────────────────────────────┘
```

## 🧩 Key Components

1. **Planner Agent**
   - Uses Gemini to convert user input into structured JSON.
   - Extracts: `budget`, `location`, `property_type`, `constraints`, and `search_strategy`.

2. **Property Search Tool**
   - Searches a local JSON dataset.
   - Filters properties based on budget and property type.

3. **Listing Agent**
   - Ranks properties using metrics like `school_score` and `transit_score`.

4. **Negotiation Agent**
   - Generates pricing strategies for each property and suggests optimal offer amounts.

5. **Recommendation Agent**
   - Uses LLM reasoning to select the best property, explain tradeoffs, and provide a final recommendation.

6. **Orchestrator**
   - Coordinates all agents, controls execution flow, and aggregates the final output.

## 📂 Project Structure

```text
homehunter-ai/
│
├── app.py
├── orchestrator.py
├── streamlit_app.py
│
├── agents/
│   ├── planner_agent.py
│   ├── listing_agent.py
│   ├── negotiation_agent.py
│   └── recommendation_agent.py
│
├── tools/
│   └── property_search.py
│
├── data/
│   └── sample_properties.json
│
└── README.md
```

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install google-genai python-dotenv streamlit
```

### 2. Set up environment variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Run CLI version
```bash
python app.py
```

## 4. Run Streamlit UI

### Recommended (works in most environments):
```bash
streamlit run streamlit_app.py
```
Alternative (if `streamlit` command is not found):
```bash
python3 -m streamlit run streamlit_app.py
```

## 🧪 Example Input
> "I want a 2 bedroom apartment in California under $800,000 near good schools and public transport"

## 📊 Example Output
- Top-ranked property listings.
- Negotiation strategy per property.
- Final AI recommendation with reasoning and explanation.

## 🧠 Concepts Demonstrated
- Multi-agent systems.
- AI orchestration patterns.
- Tool usage in agent design.
- Structured JSON outputs.
- Hybrid reasoning (rules + LLMs).
- Real-world agent architecture design.

---

### 📌 Summary
HomeHunter AI demonstrates how multiple AI agents can collaborate using tools and structured reasoning to solve complex decision-making tasks in real estate.
