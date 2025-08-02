"""
Base Agent class for NewsSense
"""
import time
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from simple_models import AgentLog, AgentType

class BaseAgent(ABC):
    """Base class for all agents in the NewsSense system"""
    
    def __init__(self, agent_type: AgentType):
        self.agent_type = agent_type
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging (simplified without Logfire)"""
        print(f"✅ {self.agent_type.value} agent initialized")
    
    def log_action(self, action: str, input_data: Dict[str, Any], 
                   output_data: Dict[str, Any], execution_time: float, 
                   success: bool, error_message: Optional[str] = None,
                   session_id: Optional[str] = None):
        """Log agent action using simple logging"""
        
        log_entry = AgentLog(
            agent_type=self.agent_type,
            action=action,
            input_data=input_data,
            output_data=output_data,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            session_id=session_id
        )
        
        # Simple console logging
        status = "✅ SUCCESS" if success else "❌ FAILED"
        print(f"📝 {status} | {self.agent_type.value} | {action} | {execution_time:.2f}s")
        if error_message:
            print(f"   Error: {error_message}")
    
    def execute_with_logging(self, action: str, input_data: Dict[str, Any], 
                           func, session_id: Optional[str] = None):
        """Execute a function with automatic logging"""
        start_time = time.time()
        success = True
        error_message = None
        output_data = {}
        
        try:
            result = func()
            output_data = {"result": "success"}
            return result
        except Exception as e:
            success = False
            error_message = str(e)
            output_data = {"error": error_message}
            raise
        finally:
            execution_time = time.time() - start_time
            self.log_action(
                action=action,
                input_data=input_data,
                output_data=output_data,
                execution_time=execution_time,
                success=success,
                error_message=error_message,
                session_id=session_id
            )
    
    @abstractmethod
    def process(self, *args, **kwargs):
        """Process method to be implemented by each agent"""
        pass
