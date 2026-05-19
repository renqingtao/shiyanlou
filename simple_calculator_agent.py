from typing import Optional, Callable

class CalculatorLogic:
    """计算器核心计算逻辑 - B分支：加减乘除计算"""
    
    def __init__(self):
        self.current_value = '0'
        self.previous_value = '0'
        self.operation = None
        self.should_clear = False
    
    def clear(self):
        """清空计算器"""
        self.current_value = '0'
        self.previous_value = '0'
        self.operation = None
        self.should_clear = False
    
    def append_digit(self, digit: str):
        """追加数字"""
        if self.should_clear:
            self.current_value = '0'
            self.should_clear = False
        
        if digit == '.' and '.' in self.current_value:
            return
        
        if self.current_value == '0' and digit != '.':
            self.current_value = digit
        else:
            self.current_value += digit
    
    def set_operation(self, op: str):
        """设置运算符"""
        if self.operation is not None and not self.should_clear:
            self.calculate()
        
        self.previous_value = self.current_value
        self.operation = op
        self.should_clear = True
    
    def calculate(self):
        """执行计算"""
        if self.operation is None:
            return
    
        try:
            num1 = float(elf.previous_value)
            num2 = float(self.current_value)
            
            if self.operation == '+':
                result = num1 + num2
            elif self.operation == '-':
                result = num1 - num2
            elif self.operation == '×':
                result = num1 * num2
            elif self.operation == '÷':
                if num2 == 0:
                    self.current_value = '错误'
                    self.operation = None
                    self.should_clear = True
                    return
                result = num1 / num2
            else:
                return
            
            if result == int(result):
                self.current_value = str(int(result))
            else:
                self.current_value = str(result)
            
        except Exception:
            self.current_value = '错误'
        
        self.operation = None
        self.should_clear = True
    
    def negate(self):
        """取反"""
        if self.current_value != '0' and self.current_value != '错误':
            if self.current_value.startswith('-'):
                self.current_value = self.current_value[1:]
            else:
                self.current_value = '-' + self.current_value
    
    def percentage(self):
        """百分比"""
        try:
            value = float(self.current_value)
            self.current_value = str(value / 100)
        except Exception:
            self.current_value = '错误'
    
    def get_display(self) -> str:
        """获取显示值"""
        return self.current_value

class CalculatorAgent:
    """简易计算器智能体"""
    
    def __init__(self):
        self.logic = CalculatorLogic()
    
    def handle_input(self, input_str: str) -> str:
        """处理用户输入"""
        input_str = input_str.strip()
        
        if input_str == 'C':
            self.logic.clear()
        elif input_str == '+/-':
            self.logic.negate()
        elif input_str == '%':
            self.logic.percentage()
        elif input_str in ('+', '-', '×', '÷'):
            self.logic.set_operation(input_str)
        elif input_str == '=':
            self.logic.calculate()
        elif input_str.isdigit() or input_str == '.':
            self.logic.append_digit(input_str)
        
        return self.logic.get_display()
    
    def generate_html(self) -> str:
        """生成计算器HTML页面 - A分支：按钮布局外观美化"""
        html_content = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>简易计算器</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        }

        .calculator {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 24px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.1);
            width: 320px;
        }

        .display {
            background: rgba(0, 0, 0, 0.3);
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
            text-align: right;
            min-height: 80px;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
        }

        .display-value {
            font-size: 42px;
            font-weight: 300;
            color: #fff;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .display-hint {
            font-size: 14px;
            color: rgba(255, 255, 255, 0.5);
            margin-bottom: 5px;
        }

        .buttons {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
        }

        .btn {
            padding: 20px;
            border: none;
            border-radius: 16px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            color: #fff;
        }

        .btn-number {
            background: linear-gradient(145deg, rgba(255,255,255,0.1), rgba(255,255,255,0.05));
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }

        .btn-number:hover {
            background: linear-gradient(145deg, rgba(255,255,255,0.15), rgba(255,255,255,0.08));
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
        }

        .btn-operator {
            background: linear-gradient(145deg, #ff6b6b, #ee5a5a);
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
        }

        .btn-operator:hover {
            background: linear-gradient(145deg, #ff7b7b, #ff6b6b);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5);
        }

        .btn-function {
            background: linear-gradient(145deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
            color: rgba(255, 255, 255, 0.7);
        }

        .btn-function:hover {
            background: linear-gradient(145deg, rgba(255,255,255,0.12), rgba(255,255,255,0.06));
            color: #fff;
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
        }

        .btn-equals {
            background: linear-gradient(145deg, #4ecdc4, #45b7aa);
            box-shadow: 0 4px 15px rgba(78, 205, 196, 0.4);
            grid-column: span 2;
        }

        .btn-equals:hover {
            background: linear-gradient(145deg, #5ddcd4, #4ecdc4);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(78, 205, 196, 0.5);
        }

        .btn-zero {
            grid-column: span 2;
        }

        .btn:focus {
            outline: none;
            box-shadow: 0 0 20px rgba(255, 255, 255, 0.3);
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }

        .error {
            animation: pulse 0.5s infinite;
            color: #ff6b6b !important;
        }
    </style>
</head>
<body>
    <div class="calculator">
        <div class="display">
            <div class="display-hint" id="hint">0</div>
            <div class="display-value" id="display">0</div>
        </div>
        
        <div class="buttons">
            <button class="btn btn-function" data-value="C">C</button>
            <button class="btn btn-function" data-value="+/-">±</button>
            <button class="btn btn-function" data-value="%">%</button>
            <button class="btn btn-operator" data-value="÷">÷</button>
            
            <button class="btn btn-number" data-value="7">7</button>
            <button class="btn btn-number" data-value="8">8</button>
            <button class="btn btn-number" data-value="9">9</button>
            <button class="btn btn-operator" data-value="×">×</button>
            
            <button class="btn btn-number" data-value="4">4</button>
            <button class="btn btn-number" data-value="5">5</button>
            <button class="btn btn-number" data-value="6">6</button>
            <button class="btn btn-operator" data-value="-">-</button>
            
            <button class="btn btn-number" data-value="1">1</button>
            <button class="btn btn-number" data-value="2">2</button>
            <button class="btn btn-number" data-value="3">3</button>
            <button class="btn btn-operator" data-value="+">+</button>
            
            <button class="btn btn-number btn-zero" data-value="0">0</button>
            <button class="btn btn-number" data-value=".">.</button>
            <button class="btn btn-equals" data-value="=">=</button>
        </div>
    </div>

    <script>
        class Calculator {
            constructor() {
                this.currentValue = '0';
                this.previousValue = '0';
                this.operation = null;
                this.shouldClear = false;
                this.init();
            }

            init() {
                this.updateDisplay();
                this.bindEvents();
            }

            bindEvents() {
                const buttons = document.querySelectorAll('.btn');
                buttons.forEach(btn => {
                    btn.addEventListener('click', (e) => {
                        const value = e.target.dataset.value;
                        this.handleInput(value);
                    });
                });

                document.addEventListener('keydown', (e) => {
                    const keyMap = {
                        '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
                        '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
                        '.': '.', '+': '+', '-': '-', '*': '\u00d7', '/': '\u00f7',
                        'Enter': '=', '=': '=', 'Backspace': 'C', 'c': 'C', 'C': 'C'
                    };
                    
                    if (keyMap[e.key]) {
                        e.preventDefault();
                        this.handleInput(keyMap[e.key]);
                    }
                });
            }

            handleInput(value) {
                if (value === 'C') {
                    this.clear();
                } else if (value === '+/-') {
                    this.negate();
                } else if (value === '%') {
                    this.percentage();
                } else if (['+', '-', '\u00d7', '\u00f7'].includes(value)) {
                    this.setOperation(value);
                } else if (value === '=') {
                    this.calculate();
                } else if (value === '.' || /\\d/.test(value)) {
                    this.appendDigit(value);
                }
                
                this.updateDisplay();
            }

            appendDigit(digit) {
                if (this.shouldClear) {
                    this.currentValue = '0';
                    this.shouldClear = false;
                }
                if (digit === '.' && this.currentValue.includes('.')) return;
                if (this.currentValue === '0' && digit !== '.') {
                    this.currentValue = digit;
                } else {
                    this.currentValue += digit;
                }
            }

            setOperation(op) {
                if (this.operation !== null && !this.shouldClear) {
                    this.calculate();
                }
                this.previousValue = this.currentValue;
                this.operation = op;
                this.shouldClear = true;
            }

            calculate() {
                if (this.operation === null) return;
                try {
                    let num1 = parseFloat(this.previousValue);
                    let num2 = parseFloat(this.currentValue);
                    let result;

                    switch (this.operation) {
                        case '+': result = num1 + num2; break;
                        case '-': result = num1 - num2; break;
                        case '\u00d7': result = num1 * num2; break;
                        case '\u00f7': 
                            if (num2 === 0) {
                                this.currentValue = '错误';
                                this.operation = null;
                                this.shouldClear = true;
                                return;
                            }
                            result = num1 / num2; 
                            break;
                    }

                    if (Number.isInteger(result)) {
                        this.currentValue = result.toString();
                    } else {
                        this.currentValue = result.toFixed(10).replace(/\.?0+$/, '');
                    }
                } catch {
                    this.currentValue = '错误';
                }
                this.operation = null;
                this.shouldClear = true;
            }

            negate() {
                if (this.currentValue !== '0' && this.currentValue !== '错误') {
                    this.currentValue = this.currentValue.startsWith('-') 
                        ? this.currentValue.slice(1) 
                        : '-' + this.currentValue;
                }
            }

            percentage() {
                try {
                    this.currentValue = (parseFloat(this.currentValue) / 100).toString();
                } catch {
                    this.currentValue = '错误';
                }
            }

            clear() {
                this.currentValue = '0';
                this.previousValue = '0';
                this.operation = null;
                this.shouldClear = false;
            }

            updateDisplay() {
                const display = document.getElementById('display');
                const hint = document.getElementById('hint');
                
                display.textContent = this.currentValue;
                display.className = 'display-value' + (this.currentValue === '错误' ? ' error' : '');
                
                if (this.operation && this.previousValue) {
                    hint.textContent = this.previousValue + ' ' + this.operation;
                } else {
                    hint.textContent = '0';
                }
            }
        }

        const calculator = new Calculator();
    </script>
</body>
</html>
'''
        return html_content
    
    def save_html(self, filename: str = "calculator.html"):
        """保存HTML文件"""
        html_content = self.generate_html()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"HTML文件已保存: {filename}")

def main():
    """交互式演示"""
    agent = CalculatorAgent()
    
    print("简易计算器智能体")
    print("支持: +, -, ×, ÷, %, ±")
    print("输入 'C' 清空, 输入 '=' 计算")
    print("输入 'quit' 退出\n")
    
    agent.save_html()
    
    while True:
        user_input = input("> ").strip()
        
        if user_input.lower() == 'quit':
            print("再见！")
            break
        
        result = agent.handle_input(user_input)
        print(f"显示: {result}")

if __name__ == "__main__":
    main()
