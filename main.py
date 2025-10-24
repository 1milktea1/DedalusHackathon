import os

from dotenv import load_dotenv

from dedalus_labs import Dedalus, DedalusRunner
from dedalus_labs.utils.streaming import stream_sync

load_dotenv()

def main():
    client = Dedalus()
    runner = DedalusRunner(client) 

    userinput = input("Please enter a basic outline of your startup idea: ")

    prompt = f"""The user has provided a very basic outline of a startup idea "{userinput}"

    Your goal is to collaboratively develop this idea into a fully realized startup plan through a multi-model workflow. 
    Each model should build upon and refine the work of the previous one.

    Don't ask me any questions. Just do it and hand off. DON'T STOP. COMPLETE EVERYTHING and all handoffs, prints, tasks, and slides!

    Your tasks: Develop a comprehensive foundation for this startup idea, addressing all critical aspects of 
    launching a startup, including marketing, feasibility, financial planning, cybersecurity, and more. Use your tools. 

    1. Use yourself to Develop a comprehensive foundation for the startup.
    - Expand the user’s idea into a structured startup concept.
    - Cover all critical areas: problem definition, feasibility, market opportunity, business model, marketing, finance, cybersecurity, and operations.
    -  Output should include: A structured summary of findings and Key assumptions and open questions for later models to refine

    Force continue
    
    2. Handoff to Claude/Anthropic and give output from claude (build off output from GPT): 
    - Objective: Focus on technical feasibility and product design. Focus on software development and technical feasibility. 
    - Analyze software architecture, tech stack options, and implementation roadmap.
    - Identify technical challenges, risks, and scalability considerations.
    - Analyze implementation requirements, potential technical challenges, and scalability. 
    - Output should:
        - Reference specific details from GPT’s foundation
        - Highlight trade-offs or dependencies for Gemini to evaluate

    force continue
    
    3. Handoff to Claude and give output from Claude (build off the previous results) from GPT and Claude: 
    - Objective: Focus on ethics, market analysis, and idea improvement. 
    - Evaluate market fit, competitors, and differentiation.
    - Suggest refinements or pivots to improve the concept’s viability.
    - Compare the idea against existing companies and startups to identify overlaps. 
    - Evaluate for potential legal, ethical, or regulatory issues. 
    - Suggest enhancements based on existing sources and market insights. 
    - Output should:
        - Summarize insights from prior steps
        - Include evidence-backed recommendations

    force continue
    
    4. Convert all gathered information into a structured slideshow pitch deck with the following structure. GIVE ME IDEAS FOR EACH SLIDE:
    - Objective: Consolidate all findings into a professional pitch presentation.
    - If any information is incomplete or inconsistent, research to fill gaps.

    - Create:
        1. A **10-slide pitch deck** following this structure. Put exactly what the slide needs including facts 
        and statistics and everything that a pitch deck includes. Don't give me suggestions, give me the EXACT text on my slides:
            1. Title & Tagline  
            2. Problem Statement  
            3. Market Opportunity  
            4. Solution / Product  
            5. Business Model & Revenue  
            6. Go-to-Market Strategy  
            7. Technical Architecture / Roadmap  
            8. Risks & Mitigation  
            9. Team & Funding Ask  
            10. Financial Projections & KPIs  
        2. A **reference document** providing deeper insights and sources for each slide.  
     - Add a link to the reference document in the bottom-right corner of each corresponding slide.

    force continue

**Final Output:**
- The complete slideshow presentation  
Be explicit, structured, and research-backed throughout.
 """

    result = runner.run(
        
        input= prompt,
        model=[ "openai/gpt-4.1", "anthropic/claude-sonnet-4-20250514" ],
        mcp_servers=["windsor/brave-search-mcp"],
        stream=True,

    )
    stream_sync(result)
    print()

if __name__ == "__main__":
    main()


