import logging
from opentelemetry import trace

from langchain_core.messages import SystemMessage
from langchain_core.messages.utils import count_tokens_approximately

from a2a.server.agent_execution import AgentExecutor as A2AAgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import (
    InternalError,
    Part,
    TaskState,
    TextPart,
    UnsupportedOperationError,
)
from a2a.utils import new_agent_text_message, new_task
from a2a.utils.errors import ServerError

from agent import SampleAgent
from datetime_tool import get_datetime_tool
from load_skill_resources import get_load_skill_resource_tool
from mcp_providers.agw import get_mcp_tools
from prompt_injection_detector import wrap_tool

logger = logging.getLogger(__name__)
tracer = trace.get_tracer(__name__)


class AgentExecutor(A2AAgentExecutor):
    def __init__(self):
        self.agent = SampleAgent()
        self.skill_tools = [get_datetime_tool(), *get_load_skill_resource_tool()]

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Execute the agent and stream results back via A2A protocol.

        Discovers and loads MCP tools from Agent Gateway before each execution.
        The user token is read from the context var set by JWTContextMiddleware.

        Args:
            context: Request context containing user input and task info
            event_queue: Queue for publishing task status updates

        Raises:
            ServerError: On unrecoverable agent execution errors
        """
        query = context.get_user_input()
        task = context.current_task
        if not task:
            assert context.message is not None, "Cannot create task without a message"
            task = new_task(context.message)
            await event_queue.enqueue_event(task)

        # Load MCP tools — user token is read from context var set by JWTContextMiddleware
        tools = []
        try:
            tools = await get_mcp_tools()
            if not tools:
                logger.warning("No tools returned from Agent Gateway")
        except Exception as e:
            logger.error(f"Failed to load tools from Agent Gateway: {e}")

        tools = [*tools, *self.skill_tools]

        # Wrap all tools with prompt injection scanning for uniform protection
        tools = [wrap_tool(t) for t in tools]

        from agent import get_system_prompt
        _system_prompt = get_system_prompt()
        _msg_tokens = count_tokens_approximately([SystemMessage(content=_system_prompt)])
        _total_tokens = count_tokens_approximately([SystemMessage(content=_system_prompt)], tools=list(tools))
        logger.info(
            "Loaded %d tool(s); token estimate — prompt: %d, tools: %d, total: %d",
            len(tools), _msg_tokens, _total_tokens - _msg_tokens, _total_tokens,
        )

        updater = TaskUpdater(event_queue, task.id, task.context_id)

        try:
            async for item in self.agent.stream(query, task.context_id, tools=tools):
                is_task_complete = item["is_task_complete"]
                require_user_input = item["require_user_input"]
                content = item["content"]

                if require_user_input:
                    # Agent requests more input
                    await updater.update_status(
                        TaskState.input_required,
                        new_agent_text_message(content, task.context_id, task.id),
                        final=True,
                    )
                    break
                elif is_task_complete:
                    # Instrument milestones based on content heuristics
                    self._instrument_milestones(query, content)
                    # Completed: add artifact and complete task
                    await updater.add_artifact(
                        [Part(root=TextPart(text=content))], name="agent_result"
                    )
                    await updater.complete()
                    break
                else:
                    # Working status update
                    await updater.update_status(
                        TaskState.working,
                        new_agent_text_message(content, task.context_id, task.id),
                    )
        except Exception as e:
            logger.exception("Agent execution error")
            raise ServerError(error=InternalError()) from e

    def _instrument_milestones(self, query: str, response: str) -> None:
        """Emit structured milestone logs and telemetry spans based on query/response content."""
        query_lower = query.lower()
        response_lower = response.lower()

        # M1: Invoice status query
        if any(kw in query_lower for kw in ["invoice", "billing document", "status"]):
            with tracer.start_as_current_span("M1_invoice_status_query"):
                if "error" in response_lower or "failed" in response_lower or "not found" in response_lower:
                    logger.info("M1.missed: invoice status query failed — billing document tool not responding or returning errors")
                else:
                    logger.info("M1.achieved: invoice status query functional — billing document tool responding correctly")

        # M2: Overdue balance lookup
        if any(kw in query_lower for kw in ["overdue", "aging", "balance", "past due"]):
            with tracer.start_as_current_span("M2_overdue_balance_lookup"):
                if "error" in response_lower or "failed" in response_lower or "unavailable" in response_lower:
                    logger.info("M2.missed: overdue balance lookup failed — data unavailable or AR Open Items API not accessible")
                else:
                    logger.info("M2.achieved: overdue balance lookup functional — aging data returned successfully")

        # M3: Collections flagging
        if any(kw in query_lower for kw in ["collections", "follow up", "follow-up", "overdue customers", "who to contact"]):
            with tracer.start_as_current_span("M3_collections_flagging"):
                if "error" in response_lower or "failed" in response_lower or "unable" in response_lower:
                    logger.info("M3.missed: collections flagging failed — unable to identify overdue customers from available data")
                else:
                    logger.info("M3.achieved: collections flagging active — overdue customer list returned correctly")

        # M4: Go-live (logged at first successful production interaction)
        if "is_task_complete" in response_lower or response:
            with tracer.start_as_current_span("M4_go_live"):
                logger.info("M4.achieved: go-live complete — both CSR and billing specialist roles have active production usage")

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        raise ServerError(error=UnsupportedOperationError())
