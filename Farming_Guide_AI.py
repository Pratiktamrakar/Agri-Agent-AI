import os
from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END

from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_groq import ChatGroq # ⚡ Groq Engine Imported

# 1. Load keys securely from .env file
load_dotenv()

# 2. State Definition (Agent ki Memory)
class AgentState(TypedDict):
    query: str
    web_data: str
    yt_data: str
    final_report: str

# 3. Web Agent (Articles aur Steps dhundhega)
def web_research(state: AgentState):
    print(f"🌍 [Web Agent] Searching articles & steps for: '{state['query']}'...")
    search = TavilySearchResults(max_results=3)
    results = search.invoke(f"Detailed step by step farming guide for {state['query']}")
    return {"web_data": str(results)}

# 4. YouTube Agent (Sirf Video Links nikalega)
def yt_research(state: AgentState):
    print(f"📺 [YT Agent] Hunting video tutorials for: '{state['query']}'...")
    search = TavilySearchResults(max_results=3)
    results = search.invoke(f"{state['query']} farming tutorial step by step site:youtube.com")
    return {"yt_data": str(results)}

# 5. Groq Synthesis Agent (Lightning Fast & Stable)
def synthesize_report(state: AgentState):
    print(f"⚡ [Groq Agent] Synthesizing data using Llama 3.3 Versatile...")
    # 'versatile' is the stable production-grade model on Groq
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)
    
    prompt = f"""
    You are an elite Agricultural Consultant. 
    Create a comprehensive and highly professional farming guide for: {state['query']}
    
    Web Research Data: {state['web_data']}
    YouTube Video Links: {state['yt_data']}
    
    Format the output STRICTLY in this beautiful Markdown structure:
    ## 🌾 {state['query'].title()} - Strategic Farming Guide
    
    ### 📋 1. Executive Summary
    (Provide a brief overview of the crop, ideal climate, and soil requirements)
    
    ### 🛠️ 2. Step-by-Step Cultivation Process
    (Use clean bullet points detailing Preparation, Sowing, Maintenance, and Harvesting)
    
    ### 🌐 3. Reference Articles
    (List the exact URLs found in Web Research Data as clickable links)
    
    ### 🎬 4. Video Tutorials
    (List the exact YouTube URLs found in YouTube Video Links. Format: [Video Title](URL))
    """
    
    response = llm.invoke(prompt)
    return {"final_report": response.content}

# 6. Build the LangGraph Workflow
workflow = StateGraph(AgentState)

workflow.add_node("web_research", web_research)
workflow.add_node("yt_research", yt_research)
workflow.add_node("synthesize_report", synthesize_report)

workflow.add_edge(START, "web_research")
workflow.add_edge("web_research", "yt_research")
workflow.add_edge("yt_research", "synthesize_report")
workflow.add_edge("synthesize_report", END)

farming_agent = workflow.compile()

# ==========================================
# 🚀 TEST RUNNER 
# ==========================================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 Farming_Guide_AI Initialized (Powered by GROQ)")
    print("="*50 + "\n")
    
    user_input = "Organic Tomato Farming" 
    
    result = farming_agent.invoke({"query": user_input})
    
    print("\n✅ PROCESS COMPLETE. HERE IS THE FINAL REPORT:\n")
    print("*" * 60)
    print(result["final_report"])
    print("*" * 60 + "\n")