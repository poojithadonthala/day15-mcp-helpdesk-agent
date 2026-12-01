from pydantic import BaseModel, Field
from langchain_core.tools import tool


class TicketInput(BaseModel):
    ticket_id: str = Field(description="Ticket ID, for example IT-1001")


class ResetPasswordInput(BaseModel):
    username: str = Field(description="Username whose mock password must be reset")


class CreateTicketInput(BaseModel):
    username: str = Field(description="Username creating the ticket")
    issue: str = Field(description="Description of the IT issue")


@tool(args_schema=TicketInput)
def check_ticket(ticket_id: str) -> str:
    """Read the status of an existing IT support ticket."""
    if ticket_id == "IT-1001":
        return "Ticket IT-1001: Status Open. Priority High. Assigned to IT Support."
    return f"Ticket {ticket_id} not found."


@tool(args_schema=ResetPasswordInput)
def reset_password(username: str) -> str:
    """Write action: simulate resetting a user's password."""
    return f"SUCCESS: Mock password reset completed for {username}."


@tool(args_schema=CreateTicketInput)
def create_ticket(username: str, issue: str) -> str:
    """Write action: simulate creating an IT support ticket."""
    return (
        f"SUCCESS: Mock ticket IT-2001 created for {username}. "
        f"Issue: {issue}"
    )


TOOL_PERMISSIONS = {
    "check_ticket": "read",
    "reset_password": "write",
    "create_ticket": "write",
}
