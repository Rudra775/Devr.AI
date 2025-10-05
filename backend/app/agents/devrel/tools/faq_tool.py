import logging
from typing import Optional, Any, Dict
from app.agents.state import AgentState
from app.agents.devrel.handlers.faq import handle_faq_node

logger = logging.getLogger(__name__)

class FAQTool:
    """
    Dynamic FAQ handling tool — wrapper around `handle_faq_node`.
    This replaces the old static logic.
    """

    def __init__(self, search_tool: Any, llm: Any):
        self.search_tool = search_tool
        self.llm = llm

    async def get_response(self, state: AgentState) -> Optional[Dict[str, Any]]:
        """
        Fetch FAQ response dynamically using search and LLM synthesis.
        """
        try:
            response = await handle_faq_node(state, self.search_tool, self.llm)
            return response
        except Exception as e:
            logger.error(f"[FAQ_TOOL] Failed to get FAQ response: {e}")
            return {
                "task_result": {
                    "type": "faq",
                    "response": f"Sorry, something went wrong while handling your FAQ request: {e}",
                    "source": "error"
                },
                "current_task": "faq_failed"
            }
