from typing import TypedDict
from google import genai
from google.genai.types import GenerateContentResponse
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    images: list
    mockup_style : str
    improved_prompt: str
    response: GenerateContentResponse
    validated_images: list
    error_message: str

def validate_inputs(state: AgentState):
    """Validate uploaded images and mockup style selection"""
    if not state.get('images'):
        state['error_message'] = "No images uploaded"
        return state
    
    if not state.get('mockup_style'):
        state['error_message'] = "No mockup style selected"
        return state
    
    # Basic image validation
    valid_images = []
    for img in state['images']:
        if hasattr(img, 'size') and img.size[0] > 0 and img.size[1] > 0:
            valid_images.append(img)
    
    if not valid_images:
        state['error_message'] = "No valid images found"
        return state
        
    state['validated_images'] = valid_images
    state['error_message'] = ""
    return state

def enhance_prompt(state: AgentState):
    """Enhance the mockup style description into a detailed image generation prompt"""
    
    prompt = """For the following style description, rewrite it into a prompt suitable 
    for generating an image or set of images. Word the prompt as if a user is 
    directly commanding an AI to apply the style to a product. Always request 3-4 
    different images for variety and options."""

    client = genai.Client()
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            state['mockup_style'],
        ] + state['validated_images']
    )
    state['improved_prompt'] = res.candidates[0].content.parts[0].text
    return state

def generate_mockups(state: AgentState):
    """Generate mockup images based on the enhanced prompt and uploaded images"""
    
    client = genai.Client()

    res = client.models.generate_content(
        model="gemini-2.5-flash-image-preview",
        contents=[state['improved_prompt']] + state['validated_images']
    )

    state['response'] = res
    return state

def should_continue(state: AgentState):
    """Decision node to check if we should continue or stop due to errors"""
    if state.get('error_message'):
        return "error_handler"
    return "enhance_prompt"

def error_handler(state: AgentState):
    """Handle validation errors"""
    print(f"Error: {state['error_message']}")
    return state

workflow = StateGraph(AgentState)

workflow.add_node("validate_inputs", validate_inputs)
workflow.add_node("enhance_prompt", enhance_prompt)
workflow.add_node("generate_mockups", generate_mockups)
workflow.add_node("error_handler", error_handler)

workflow.add_conditional_edges(
    "validate_inputs",
    should_continue,
    {
        "enhance_prompt": "enhance_prompt",
        "error_handler": "error_handler"
    }
)

workflow.set_entry_point("validate_inputs")
workflow.add_edge("enhance_prompt", "generate_mockups")
workflow.add_edge("generate_mockups", END)
workflow.add_edge("error_handler", END)

mockup_agent = workflow.compile()

