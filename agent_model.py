import json
import math
from datetime import datetime
from typing import List, Dict, Any, Union, Optional
from abc import ABC, abstractmethod

class BaseTool(ABC):
    """工具基类"""
    
    @abstractmethod
    def get_name(self) -> str:
        """获取工具名称"""
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """获取工具描述"""
        pass
    
    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """执行工具"""
        pass

class CalculatorTool(BaseTool):
    """计算器工具"""
    
    def get_name(self) -> str:
        return "calculator"
    
    def get_description(self) -> str:
        return "用于执行数学计算，支持基本运算(+,-,*,/)、幂运算(^)、根号(√)、百分比(%)、常量(π,e)"
    
    def _validate_expression(self, expression: str) -> bool:
        allowed_chars = set('0123456789+-*/().^√%πe ')
        for char in expression:
            if char not in allowed_chars:
                return False
        return True
    
    def _parse_expression(self, expression: str) -> str:
        expression = expression.replace('×', '*').replace('÷', '/')
        expression = expression.replace('^', '**')
        expression = expression.replace('√', 'math.sqrt')
        expression = expression.replace('π', 'math.pi')
        expression = expression.replace('e', 'math.e')
        expression = expression.replace('%', '/100')
        return expression
    
    def execute(self, expression: str) -> Union[float, str]:
        try:
            if not self._validate_expression(expression):
                return "错误：表达式包含非法字符"
            
            parsed_expr = self._parse_expression(expression)
            result = eval(parsed_expr, {"math": math, "__builtins__": {}})
            return result
            
        except SyntaxError:
            return "错误：表达式语法错误"
        except ZeroDivisionError:
            return "错误：除零错误"
        except Exception as e:
            return f"错误：{str(e)}"

class MemorySystem:
    """记忆系统"""
    
    def __init__(self, max_history: int = 50):
        self.max_history = max_history
        self.conversation_history: List[Dict[str, Any]] = []
        self.knowledge_base: Dict[str, Any] = {}
    
    def add_message(self, role: str, content: str, timestamp: Optional[datetime] = None):
        """添加对话消息"""
        if timestamp is None:
            timestamp = datetime.now()
        
        self.conversation_history.append({
            'role': role,
            'content': content,
            'timestamp': timestamp.isoformat()
        })
        
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]
    
    def get_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """获取对话历史"""
        return self.conversation_history[-limit:]
    
    def add_knowledge(self, key: str, value: Any):
        """添加知识到知识库"""
        self.knowledge_base[key] = value
    
    def get_knowledge(self, key: str) -> Optional[Any]:
        """从知识库获取知识"""
        return self.knowledge_base.get(key)
    
    def clear(self):
        """清空记忆"""
        self.conversation_history = []
        self.knowledge_base = {}

class AgentState:
    """智能体状态"""
    
    def __init__(self):
        self.status = 'idle'  # idle, thinking, tool_call, responding
        self.current_task = None
        self.task_progress = 0.0
        self.last_error = None
    
    def set_status(self, status: str):
        self.status = status
    
    def set_task(self, task: str):
        self.current_task = task
        self.task_progress = 0.0
    
    def update_progress(self, progress: float):
        self.task_progress = progress
    
    def set_error(self, error: str):
        self.last_error = error

class AgentModel:
    """智能体核心模型"""
    
    def __init__(self):
        self.memory = MemorySystem()
        self.tools: List[BaseTool] = []
        self.state = AgentState()
        self._register_default_tools()
    
    def _register_default_tools(self):
        """注册默认工具"""
        self.tools.append(CalculatorTool())
    
    def register_tool(self, tool: BaseTool):
        """注册工具"""
        self.tools.append(tool)
    
    def get_available_tools(self) -> List[Dict[str, str]]:
        """获取可用工具列表"""
        return [{
            'name': tool.get_name(),
            'description': tool.get_description()
        } for tool in self.tools]
    
    def _find_tool(self, tool_name: str) -> Optional[BaseTool]:
        """查找工具"""
        for tool in self.tools:
            if tool.get_name() == tool_name:
                return tool
        return None
    
    def _analyze_intent(self, user_input: str) -> Dict[str, Any]:
        """分析用户意图"""
        intent = {
            'type': 'unknown',
            'content': user_input,
            'needs_tool': False,
            'tool_name': None,
            'tool_args': {}
        }
        
        # 检查是否需要计算
        math_patterns = [r'[\d]+.*[+\-*/^√π]', r'等于多少', r'计算', r'多少']
        for pattern in math_patterns:
            if any(char in user_input for char in '0123456789') and \
               any(char in user_input for char in '+-*/^√π%'):
                intent['type'] = 'calculation'
                intent['needs_tool'] = True
                intent['tool_name'] = 'calculator'
                intent['tool_args'] = {'expression': user_input}
                return intent
        
        # 检查是否是对话
        greeting_patterns = ['你好', '嗨', 'hello', 'hi', '您好']
        if any(greeting in user_input.lower() for greeting in greeting_patterns):
            intent['type'] = 'greeting'
            return intent
        
        # 检查是否询问状态
        if '状态' in user_input or '你在做什么' in user_input:
            intent['type'] = 'status'
            return intent
        
        # 检查是否请求帮助
        if '帮助' in user_input or 'help' in user_input.lower():
            intent['type'] = 'help'
            return intent
        
        # 默认视为聊天
        intent['type'] = 'chat'
        return intent
    
    def _generate_response(self, intent: Dict[str, Any], tool_result: Any = None) -> str:
        """生成响应"""
        intent_type = intent['type']
        
        if intent_type == 'greeting':
            return "你好！我是智能体助手，请问有什么可以帮助你的？"
        
        elif intent_type == 'calculation':
            if tool_result:
                return f"计算结果：{tool_result}"
            return "计算完成"
        
        elif intent_type == 'status':
            return f"当前状态：{self.state.status}\n当前任务：{self.state.current_task or '无'}\n进度：{self.state.task_progress}%"
        
        elif intent_type == 'help':
            tools_info = "\n".join([f"- {t['name']}: {t['description']}" for t in self.get_available_tools()])
            return f"我可以帮助你完成以下任务：\n\n可用工具：\n{tools_info}\n\n你可以直接输入数学表达式进行计算，或者和我聊天。"
        
        elif intent_type == 'chat':
            return self._generate_chat_response(intent['content'])
        
        else:
            return "我不太理解你的意思，请问可以再说一遍吗？"
    
    def _generate_chat_response(self, message: str) -> str:
        """生成聊天响应"""
        responses = [
            "我明白了，继续说吧。",
            "很有趣！",
            "请继续。",
            "这是一个好问题。",
            "我理解你的想法。",
            "谢谢你的分享！"
        ]
        
        import random
        return random.choice(responses)
    
    def process(self, user_input: str) -> str:
        """处理用户输入"""
        # 添加用户消息到记忆
        self.memory.add_message('user', user_input)
        
        # 分析意图
        intent = self._analyze_intent(user_input)
        
        # 如果需要工具调用
        if intent.get('needs_tool') and intent.get('tool_name'):
            tool = self._find_tool(intent['tool_name'])
            if tool:
                self.state.set_status('tool_call')
                self.state.set_task(f"执行 {tool.get_name()} 工具")
                
                try:
                    tool_result = tool.execute(**intent['tool_args'])
                    self.memory.add_message('tool', json.dumps({
                        'tool': tool.get_name(),
                        'args': intent['tool_args'],
                        'result': tool_result
                    }))
                    
                    response = self._generate_response(intent, tool_result)
                except Exception as e:
                    response = f"工具调用失败：{str(e)}"
                    self.state.set_error(str(e))
                
                self.state.set_status('idle')
            else:
                response = f"未找到工具：{intent['tool_name']}"
        else:
            # 直接生成响应
            self.state.set_status('responding')
            response = self._generate_response(intent)
            self.state.set_status('idle')
        
        # 添加助手响应到记忆
        self.memory.add_message('assistant', response)
        
        return response
    
    def get_conversation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """获取对话历史"""
        return self.memory.get_history(limit)
    
    def reset(self):
        """重置智能体"""
        self.memory.clear()
        self.state = AgentState()

def main():
    """交互式智能体演示"""
    agent = AgentModel()
    print("欢迎使用智能体助手！输入 'help' 获取帮助，输入 'exit' 退出")
    
    while True:
        user_input = input("> ").strip()
        
        if user_input.lower() == 'exit':
            print("再见！")
            break
        
        if user_input.lower() == 'history':
            history = agent.get_conversation_history()
            if not history:
                print("暂无对话历史")
            else:
                for msg in history:
                    role = '用户' if msg['role'] == 'user' else '助手' if msg['role'] == 'assistant' else '工具'
                    print(f"{role}: {msg['content']}")
            continue
        
        if user_input.lower() == 'reset':
            agent.reset()
            print("智能体已重置")
            continue
        
        response = agent.process(user_input)
        print(f"助手: {response}")

if __name__ == "__main__":
    main()
