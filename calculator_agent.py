import math
import re
from typing import Union

class CalculatorAgent:
    """
    计算器智能体 - 支持基本数学运算和复杂计算
    """
    
    def __init__(self):
        self.history = []
    
    def _validate_expression(self, expression: str) -> bool:
        """验证表达式是否安全"""
        allowed_chars = set('0123456789+-*/().^√%πe ')
        for char in expression:
            if char not in allowed_chars:
                return False
        return True
    
    def _parse_expression(self, expression: str) -> str:
        """解析表达式，替换特殊符号"""
        expression = expression.replace('×', '*').replace('÷', '/')
        expression = expression.replace('^', '**')
        expression = expression.replace('√', 'math.sqrt')
        expression = expression.replace('π', 'math.pi')
        expression = expression.replace('e', 'math.e')
        expression = expression.replace('%', '/100')
        
        return expression
    
    def calculate(self, expression: str) -> Union[float, str]:
        """
        计算数学表达式
        
        Args:
            expression: 数学表达式字符串
        
        Returns:
            计算结果或错误信息
        """
        try:
            if not self._validate_expression(expression):
                return "错误：表达式包含非法字符"
            
            parsed_expr = self._parse_expression(expression)
            
            result = eval(parsed_expr, {"math": math, "__builtins__": {}})
            
            self.history.append({
                'expression': expression,
                'result': result
            })
            
            return result
            
        except SyntaxError:
            return "错误：表达式语法错误"
        except ZeroDivisionError:
            return "错误：除零错误"
        except Exception as e:
            return f"错误：{str(e)}"
    
    def basic_operation(self, num1: float, num2: float, operation: str) -> Union[float, str]:
        """
        执行基本运算
        
        Args:
            num1: 第一个数字
            num2: 第二个数字
            operation: 运算类型 (+, -, *, /)
        
        Returns:
            计算结果或错误信息
        """
        try:
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    return "错误：除零错误"
                result = num1 / num2
            else:
                return "错误：不支持的运算类型"
            
            self.history.append({
                'expression': f"{num1} {operation} {num2}",
                'result': result
            })
            
            return result
            
        except Exception as e:
            return f"错误：{str(e)}"
    
    def advanced_calculation(self, operation: str, *args) -> Union[float, str]:
        """
        执行高级计算
        
        Args:
            operation: 高级运算类型
            args: 运算参数
        
        Returns:
            计算结果或错误信息
        """
        try:
            if operation == 'sqrt':
                if len(args) != 1:
                    return "错误：sqrt 需要 1 个参数"
                if args[0] < 0:
                    return "错误：不能对负数开平方"
                result = math.sqrt(args[0])
            
            elif operation == 'pow':
                if len(args) != 2:
                    return "错误：pow 需要 2 个参数"
                result = math.pow(args[0], args[1])
            
            elif operation == 'sin':
                if len(args) != 1:
                    return "错误：sin 需要 1 个参数"
                result = math.sin(args[0])
            
            elif operation == 'cos':
                if len(args) != 1:
                    return "错误：cos 需要 1 个参数"
                result = math.cos(args[0])
            
            elif operation == 'tan':
                if len(args) != 1:
                    return "错误：tan 需要 1 个参数"
                result = math.tan(args[0])
            
            elif operation == 'log':
                if len(args) == 1:
                    result = math.log(args[0])
                elif len(args) == 2:
                    result = math.log(args[0], args[1])
                else:
                    return "错误：log 需要 1 或 2 个参数"
            
            elif operation == 'abs':
                if len(args) != 1:
                    return "错误：abs 需要 1 个参数"
                result = abs(args[0])
            
            elif operation == 'factorial':
                if len(args) != 1:
                    return "错误：factorial 需要 1 个参数"
                if not isinstance(args[0], int) or args[0] < 0:
                    return "错误：阶乘只支持非负整数"
                result = math.factorial(args[0])
            
            elif operation == 'average':
                if len(args) < 1:
                    return "错误：average 需要至少 1 个参数"
                result = sum(args) / len(args)
            
            elif operation == 'max':
                if len(args) < 1:
                    return "错误：max 需要至少 1 个参数"
                result = max(args)
            
            elif operation == 'min':
                if len(args) < 1:
                    return "错误：min 需要至少 1 个参数"
                result = min(args)
            
            else:
                return f"错误：不支持的高级运算: {operation}"
            
            self.history.append({
                'expression': f"{operation}({', '.join(map(str, args))})",
                'result': result
            })
            
            return result
            
        except Exception as e:
            return f"错误：{str(e)}"
    
    def get_history(self, limit: int = 10) -> list:
        """获取计算历史记录"""
        return self.history[-limit:]
    
    def clear_history(self):
        """清空计算历史"""
        self.history = []
    
    def help(self) -> str:
        """显示帮助信息"""
        help_text = """
计算器智能体使用说明：

1. 基本运算：
   - calculate(expression): 计算数学表达式
     支持: +, -, *, /, ^(幂), √(根号), %(百分比), π, e
     示例: "2 + 3 * 4", "√16", "π * 2^2"
   
   - basic_operation(num1, num2, operation): 基础四则运算
     operation: +, -, *, /

2. 高级运算：
   - advanced_calculation('sqrt', x): 平方根
   - advanced_calculation('pow', x, y): x的y次方
   - advanced_calculation('sin', x): 正弦函数
   - advanced_calculation('cos', x): 余弦函数
   - advanced_calculation('tan', x): 正切函数
   - advanced_calculation('log', x[, base]): 对数
   - advanced_calculation('abs', x): 绝对值
   - advanced_calculation('factorial', x): 阶乘
   - advanced_calculation('average', *nums): 平均值
   - advanced_calculation('max', *nums): 最大值
   - advanced_calculation('min', *nums): 最小值

3. 其他功能：
   - get_history(limit): 获取计算历史
   - clear_history(): 清空历史
   - help(): 显示此帮助
        """
        return help_text.strip()

def main():
    """交互式计算器"""
    agent = CalculatorAgent()
    print("欢迎使用计算器智能体！输入 'help' 获取帮助，输入 'exit' 退出")
    
    while True:
        user_input = input("> ").strip()
        
        if user_input.lower() == 'exit':
            print("再见！")
            break
        
        if user_input.lower() == 'help':
            print(agent.help())
            continue
        
        if user_input.lower() == 'history':
            history = agent.get_history()
            if not history:
                print("暂无计算历史")
            else:
                for i, item in enumerate(history, 1):
                    print(f"{i}. {item['expression']} = {item['result']}")
            continue
        
        if user_input.lower() == 'clear':
            agent.clear_history()
            print("历史已清空")
            continue
        
        result = agent.calculate(user_input)
        print(f"结果: {result}")

if __name__ == "__main__":
    main()
