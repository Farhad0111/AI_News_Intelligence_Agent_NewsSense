"""
Logging utilities for NewsSense (Simplified)
"""
import time
from functools import wraps
from typing import Callable, Any, Dict

def setup_logging():
    """Setup basic logging configuration"""
    print("✅ Basic logging configured successfully")

def log_performance(func_name: str = None):
    """Decorator to log function performance"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            start_time = time.time()
            function_name = func_name or f"{func.__module__}.{func.__name__}"
            
            try:
                # Execute function
                result = func(*args, **kwargs)
                
                # Log success
                execution_time = time.time() - start_time
                print(f"✅ Function executed: {function_name} ({execution_time:.2f}s)")
                
                return result
                
            except Exception as e:
                # Log error
                execution_time = time.time() - start_time
                print(f"❌ Function failed: {function_name} ({execution_time:.2f}s) - {str(e)}")
                raise e
                
        return wrapper
    return decorator

def log_agent_interaction(agent_type: str, action: str, input_data: Dict[str, Any], 
                         output_data: Dict[str, Any], execution_time: float, 
                         success: bool, error_message: str = None):
    """Log agent interactions"""
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"📝 {status} | {agent_type} | {action} | {execution_time:.2f}s")
    if error_message:
        print(f"   Error: {error_message}")

def log_user_interaction(session_id: str, user_message: str, agent_response: str, 
                        intent: str, confidence: float):
    """Log user interactions"""
    print(f"👤 User interaction | Intent: {intent} | Confidence: {confidence:.2f}")

def log_system_metrics(metrics: Dict[str, Any]):
    """Log system performance metrics"""
    print(f"📊 System metrics: {metrics}")

class PerformanceTracker:
    """Class to track and log performance metrics"""
    
    def __init__(self):
        self.metrics = {
            "total_requests": 0,
            "successful_requests": 0,
            "failed_requests": 0,
            "total_execution_time": 0.0,
            "agent_usage": {
                "conversation": 0,
                "trending_news": 0,
                "fact_checker": 0,
                "news_summarizer": 0
            }
        }
    
    def record_request(self, agent_type: str, execution_time: float, success: bool):
        """Record a request for metrics tracking"""
        self.metrics["total_requests"] += 1
        self.metrics["total_execution_time"] += execution_time
        
        if success:
            self.metrics["successful_requests"] += 1
        else:
            self.metrics["failed_requests"] += 1
        
        if agent_type in self.metrics["agent_usage"]:
            self.metrics["agent_usage"][agent_type] += 1
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics"""
        metrics = self.metrics.copy()
        
        # Calculate average response time
        if metrics["total_requests"] > 0:
            metrics["average_response_time"] = metrics["total_execution_time"] / metrics["total_requests"]
        else:
            metrics["average_response_time"] = 0.0
        
        # Calculate success rate
        if metrics["total_requests"] > 0:
            metrics["success_rate"] = metrics["successful_requests"] / metrics["total_requests"]
        else:
            metrics["success_rate"] = 0.0
        
        return metrics
    
    def log_current_metrics(self):
        """Log current metrics"""
        log_system_metrics(self.get_metrics())

# Global performance tracker instance
performance_tracker = PerformanceTracker()
