import logging
import os
import re
from functools import wraps
from typing import Dict, Any, Callable
from mcp.server import FastMCP
from datetime import datetime

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def error_handler(func: Callable) -> Callable:
    """Decorator for consistent error handling across MCP tools."""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Dict[str, Any]:
        try:
            result = func(*args, **kwargs)
            logger.info(f"Successfully executed {func.__name__}")
            return result
        except ValueError as e:
            error_msg = f"Invalid input for {func.__name__}: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg,
                "error_code": "INVALID_INPUT",
                "function": func.__name__
            }
        except FileNotFoundError as e:
            error_msg = f"File not found in {func.__name__}: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg,
                "error_code": "FILE_NOT_FOUND",
                "function": func.__name__
            }
        except Exception as e:
            error_msg = f"Unexpected error in {func.__name__}: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "error": error_msg,
                "error_code": "INTERNAL_ERROR",
                "function": func.__name__
            }
    return wrapper

@mcp.tool(description="Example with comprehensive error handling")
@error_handler
def robust_function(input_data: str, max_length: int = 1000) -> Dict:
    """Example of production-ready error handling."""
    
    # 입력값 검증
    if not input_data or not input_data.strip():
        raise ValueError("Input data cannot be empty")
    
    if len(input_data) > max_length:
        raise ValueError(f"Input too long. Maximum {max_length} characters allowed")
    
    # 처리 과정 시뮬레이션
    processed_data = input_data.strip().upper()
    
    return {
        "success": True,
        "result": processed_data,
        "metadata": {
            "original_length": len(input_data),
            "processed_length": len(processed_data),
            "processing_time": "0.05s"
        }
    }

@mcp.tool(description="Safe file operation with error handling")
@error_handler
def safe_file_operation(filename: str, operation: str = "read") -> Dict:
    """Example of safe file operations with proper error handling."""
    
    # 입력값 검증
    if not filename:
        raise ValueError("Filename cannot be empty")
    
    if operation not in ["read", "write", "delete"]:
        raise ValueError("Operation must be 'read', 'write', or 'delete'")
    
    # 파일 작업 시뮬레이션
    if operation == "read":
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File '{filename}' does not exist")
        
        # 파일 읽기 작업 시뮬레이션
        return {
            "success": True,
            "operation": "read",
            "filename": filename,
            "size": "1024 bytes"
        }
    
    elif operation == "write":
        # 파일 쓰기 작업 시뮬레이션
        return {
            "success": True,
            "operation": "write",
            "filename": filename,
            "message": "File written successfully"
        }
    
    elif operation == "delete":
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File '{filename}' does not exist")
        
        return {
            "success": True,
            "operation": "delete",
            "filename": filename,
            "message": "File deleted successfully"
        }

# 사용자 정의 유효성 검사 함수
def validate_email(email: str) -> bool:
    """Validate email format."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_url(url: str) -> bool:
    """Validate URL format."""
    import re
    pattern = r'^https?://(?:[-\w.])+(?:\:[0-9]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:\#(?:[\w.])*)?)?$'
    return bool(re.match(pattern, url))

@mcp.tool(description="Validate and process user input")
@error_handler
def validate_user_input(email: str, website: str, age: int) -> Dict:
    """Example of input validation with custom validators."""
    
    # 이메일 주소 검증
    if not validate_email(email):
        raise ValueError("Invalid email format")
    
    # 웹사이트 URL 검증
    if not validate_url(website):
        raise ValueError("Invalid website URL format")
    
    # 나이 검증
    if not isinstance(age, int) or age < 0 or age > 150:
        raise ValueError("Age must be a number between 0 and 150")
    
    return {
        "success": True,
        "validated_data": {
            "email": email,
            "website": website,
            "age": age
        },
        "message": "All inputs validated successfully"
    }