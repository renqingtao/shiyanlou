import time
import math
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, Callable

class CountdownTimer:
    """倒计时计时器核心逻辑 - B分支"""
    
    def __init__(self):
        self.target_time: Optional[datetime] = None
        self.duration: Optional[int] = None  # 秒
        self.start_time: Optional[datetime] = None
        self.is_running = False
        self.is_paused = False
        self.pause_start: Optional[datetime] = None
        self.paused_duration = 0  # 累计暂停时间（秒）
        self.callback: Optional[Callable[[Dict[str, Any]], None]] = None
    
    def set_target_time(self, target_datetime: datetime):
        """设置目标时间（绝对时间）"""
        self.target_time = target_datetime
        self.duration = None
    
    def set_duration(self, seconds: int):
        """设置倒计时时长（相对时间，秒）"""
        self.duration = seconds
        self.target_time = None
    
    def start(self):
        """开始倒计时"""
        if self.is_running:
            return False
        
        if self.duration is not None:
            self.target_time = datetime.now() + timedelta(seconds=self.duration)
        elif self.target_time is None:
            return False
        
        self.start_time = datetime.now()
        self.is_running = True
        self.is_paused = False
        self.paused_duration = 0
        
        return True
    
    def pause(self):
        """暂停倒计时"""
        if not self.is_running or self.is_paused:
            return False
        
        self.is_paused = True
        self.pause_start = datetime.now()
        return True
    
    def resume(self):
        """恢复倒计时"""
        if not self.is_running or not self.is_paused:
            return False
        
        if self.pause_start:
            self.paused_duration += (datetime.now() - self.pause_start).total_seconds()
            self.pause_start = None
        
        self.is_paused = False
        return True
    
    def stop(self):
        """停止倒计时"""
        self.is_running = False
        self.is_paused = False
        self.start_time = None
        self.pause_start = None
    
    def reset(self):
        """重置倒计时"""
        self.stop()
        self.paused_duration = 0
    
    def get_time_remaining(self) -> Dict[str, Any]:
        """获取剩余时间"""
        if not self.is_running and not self.is_paused:
            if self.duration is not None:
                return self._format_time(self.duration)
            elif self.target_time is not None:
                remaining = (self.target_time - datetime.now()).total_seconds()
                return self._format_time(max(0, remaining))
            return {'days': 0, 'hours': 0, 'minutes': 0, 'seconds': 0, 'milliseconds': 0, 'total_seconds': 0}
        
        if self.is_paused:
            elapsed = (self.pause_start - self.start_time).total_seconds() - self.paused_duration
        else:
            elapsed = (datetime.now() - self.start_time).total_seconds() - self.paused_duration
        
        total_remaining = max(0, (self.target_time - self.start_time).total_seconds() - elapsed)
        
        return self._format_time(total_remaining)
    
    def _format_time(self, total_seconds: float) -> Dict[str, Any]:
        """格式化时间显示"""
        milliseconds = int((total_seconds - math.floor(total_seconds)) * 1000)
        total_seconds = int(total_seconds)
        
        days = total_seconds // (24 * 3600)
        remaining = total_seconds % (24 * 3600)
        
        hours = remaining // 3600
        remaining %= 3600
        
        minutes = remaining // 60
        seconds = remaining % 60
        
        return {
            'days': days,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds,
            'milliseconds': milliseconds,
            'total_seconds': total_seconds
        }
    
    def is_finished(self) -> bool:
        """检查是否已结束"""
        if not self.is_running and not self.is_paused:
            return False
        return self.get_time_remaining()['total_seconds'] == 0
    
    def run(self, callback: Optional[Callable[[Dict[str, Any]], None]] = None):
        """运行倒计时（阻塞模式）"""
        if not self.start():
            return
        
        self.callback = callback
        
        try:
            while self.is_running or self.is_paused:
                if self.is_paused:
                    time.sleep(0.1)
                    continue
                
                remaining = self.get_time_remaining()
                
                if self.callback:
                    self.callback(remaining)
                
                if self.is_finished():
                    self.stop()
                    if self.callback:
                        self.callback({'finished': True, **remaining})
                    break
                
                time.sleep(0.05)
        except KeyboardInterrupt:
            self.stop()

class CountdownAgent:
    """倒计时智能体"""
    
    def __init__(self):
        self.timer = CountdownTimer()
        self.exam_name = "考试"
        self.exam_date: Optional[datetime] = None
    
    def set_exam(self, name: str, target_datetime: datetime):
        """设置考试信息"""
        self.exam_name = name
        self.exam_date = target_datetime
        self.timer.set_target_time(target_datetime)
    
    def set_duration_quick(self, hours: int = 0, minutes: int = 0, seconds: int = 0):
        """快速设置倒计时时长"""
        total_seconds = hours * 3600 + minutes * 60 + seconds
        self.timer.set_duration(total_seconds)
    
    def start_countdown(self):
        """开始倒计时"""
        return self.timer.start()
    
    def pause_countdown(self):
        """暂停倒计时"""
        return self.timer.pause()
    
    def resume_countdown(self):
        """恢复倒计时"""
        return self.timer.resume()
    
    def stop_countdown(self):
        """停止倒计时"""
        self.timer.stop()
    
    def reset_countdown(self):
        """重置倒计时"""
        self.timer.reset()
    
    def get_status(self) -> Dict[str, Any]:
        """获取当前状态"""
        return {
            'exam_name': self.exam_name,
            'exam_date': self.exam_date.isoformat() if self.exam_date else None,
            'is_running': self.timer.is_running,
            'is_paused': self.timer.is_paused,
            'time_remaining': self.timer.get_time_remaining()
        }
    
    def format_time_display(self, time_data: Dict[str, Any]) -> str:
        """格式化时间显示字符串"""
        if 'finished' in time_data:
            return "时间到！"
        
        days = time_data['days']
        hours = time_data['hours']
        minutes = time_data['minutes']
        seconds = time_data['seconds']
        
        if days > 0:
            return f"{days}天 {hours:02d}:{minutes:02d}:{seconds:02d}"
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    def generate_html(self) -> str:
        """生成倒计时页面HTML - A分支：页面样式背景美化"""
        return f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.exam_name}倒计时</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            overflow: hidden;
            position: relative;
        }}
        
        /* 动态背景粒子 */
        .particles {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            overflow: hidden;
        }}
        
        .particle {{
            position: absolute;
            width: 4px;
            height: 4px;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            animation: float 15s infinite ease-in-out;
        }}
        
        @keyframes float {{
            0%, 100% {{
                transform: translateY(0) translateX(0);
                opacity: 0;
            }}
            10% {{ opacity: 1; }}
            90% {{ opacity: 1; }}
            100% {{
                transform: translateY(-100vh) translateX(100px);
                opacity: 0;
            }}
        }}
        
        /* 主容器 */
        .container {{
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 40px 60px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.2);
            text-align: center;
            z-index: 10;
        }}
        
        /* 标题 */
        .title {{
            font-size: 28px;
            color: #fff;
            margin-bottom: 10px;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }}
        
        .subtitle {{
            font-size: 14px;
            color: rgba(255, 255, 255, 0.8);
            margin-bottom: 30px;
        }}
        
        /* 倒计时数字 */
        .countdown {{
            display: flex;
            justify-content: center;
            gap: 15px;
            margin-bottom: 30px;
        }}
        
        .time-block {{
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        
        .time-value {{
            background: linear-gradient(145deg, rgba(255,255,255,0.2), rgba(255,255,255,0.05));
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 20px 30px;
            font-size: 56px;
            font-weight: 700;
            color: #fff;
            min-width: 100px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: transform 0.1s ease, box-shadow 0.1s ease;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }}
        
        .time-value:hover {{
            transform: scale(1.05);
            box-shadow: 0 6px 30px rgba(0, 0, 0, 0.25);
        }}
        
        .time-label {{
            font-size: 12px;
            color: rgba(255, 255, 255, 0.7);
            margin-top: 8px;
            text-transform: uppercase;
            letter-spacing: 2px;
        }}
        
        /* 分隔符 */
        .separator {{
            display: flex;
            align-items: center;
            font-size: 48px;
            color: rgba(255, 255, 255, 0.5);
            font-weight: 300;
        }}
        
        /* 毫秒显示 */
        .milliseconds {{
            font-size: 24px;
            color: rgba(255, 255, 255, 0.6);
            font-weight: 300;
        }}
        
        /* 控制按钮 */
        .controls {{
            display: flex;
            gap: 15px;
            justify-content: center;
        }}
        
        .btn {{
            padding: 12px 30px;
            border: none;
            border-radius: 30px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .btn-primary {{
            background: linear-gradient(135deg, #11998e, #38ef7d);
            color: #fff;
            box-shadow: 0 4px 15px rgba(17, 153, 142, 0.4);
        }}
        
        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(17, 153, 142, 0.5);
        }}
        
        .btn-secondary {{
            background: linear-gradient(135deg, #fc4a1a, #f7b733);
            color: #fff;
            box-shadow: 0 4px 15px rgba(252, 74, 26, 0.4);
        }}
        
        .btn-secondary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(252, 74, 26, 0.5);
        }}
        
        .btn-outline {{
            background: transparent;
            border: 2px solid rgba(255, 255, 255, 0.5);
            color: #fff;
        }}
        
        .btn-outline:hover {{
            background: rgba(255, 255, 255, 0.1);
            border-color: rgba(255, 255, 255, 0.8);
        }}
        
        /* 状态指示 */
        .status {{
            margin-top: 20px;
            font-size: 14px;
            color: rgba(255, 255, 255, 0.7);
        }}
        
        .status.running {{ color: #4ade80; }}
        .status.paused {{ color: #fbbf24; }}
        .status.stopped {{ color: #f87171; }}
        
        /* 进度条 */
        .progress-bar {{
            width: 100%;
            height: 4px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 2px;
            overflow: hidden;
            margin-top: 20px;
        }}
        
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #11998e, #38ef7d);
            border-radius: 2px;
            transition: width 0.1s linear;
        }}
        
        /* 完成动画 */
        @keyframes pulse {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.05); }}
        }}
        
        .finished .container {{
            animation: pulse 0.5s infinite;
            background: rgba(239, 68, 68, 0.2);
        }}
        
        .finished .time-value {{ color: #ef4444; }}
    </style>
</head>
<body>
    <div class="particles" id="particles"></div>
    
    <div class="container">
        <h1 class="title">{self.exam_name}</h1>
        <p class="subtitle">距离考试还有</p>
        
        <div class="countdown">
            <div class="time-block">
                <span class="time-value" id="days">00</span>
                <span class="time-label">天</span>
            </div>
            <div class="separator">:</div>
            <div class="time-block">
                <span class="time-value" id="hours">00</span>
                <span class="time-label">时</span>
            </div>
            <div class="separator">:</div>
            <div class="time-block">
                <span class="time-value" id="minutes">00</span>
                <span class="time-label">分</span>
            </div>
            <div class="separator">:</div>
            <div class="time-block">
                <span class="time-value" id="seconds">00</span>
                <span class="time-label">秒</span>
            </div>
        </div>
        
        <div class="milliseconds" id="milliseconds">000</div>
        
        <div class="progress-bar">
            <div class="progress-fill" id="progress"></div>
        </div>
        
        <div class="controls">
            <button class="btn btn-primary" id="startBtn">开始</button>
            <button class="btn btn-secondary" id="pauseBtn">暂停</button>
            <button class="btn btn-outline" id="resetBtn">重置</button>
        </div>
        
        <div class="status" id="status">已停止</div>
    </div>

    <script>
        function createParticles() {{
            const container = document.getElementById('particles');
            const particleCount = 50;
            
            for (let i = 0; i < particleCount; i++) {{
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 15 + 's';
                particle.style.animationDuration = (10 + Math.random() * 10) + 's';
                particle.style.width = (2 + Math.random() * 4) + 'px';
                particle.style.height = particle.style.width;
                container.appendChild(particle);
            }}
        }}
        
        class Countdown {{
            constructor() {{
                this.totalDuration = 2 * 60 * 60;
                this.remaining = this.totalDuration;
                this.isRunning = false;
                this.isPaused = false;
                this.interval = null;
                this.startTime = null;
                this.pauseStart = null;
                this.pausedTime = 0;
                this.init();
            }}
            
            init() {{
                this.updateDisplay();
                document.getElementById('startBtn').addEventListener('click', () => this.start());
                document.getElementById('pauseBtn').addEventListener('click', () => this.togglePause());
                document.getElementById('resetBtn').addEventListener('click', () => this.reset());
            }}
            
            start() {{
                if (this.isRunning) return;
                
                this.isRunning = true;
                this.isPaused = false;
                this.startTime = Date.now() - this.pausedTime * 1000;
                this.updateStatus('running');
                
                this.interval = setInterval(() => {{
                    const elapsed = (Date.now() - this.startTime) / 1000;
                    this.remaining = Math.max(0, this.totalDuration - elapsed);
                    
                    this.updateDisplay();
                    this.updateProgress();
                    
                    if (this.remaining <= 0) {{
                        this.stop();
                        this.onFinished();
                    }}
                }}, 50);
            }}
            
            togglePause() {{
                if (!this.isRunning) return;
                
                if (this.isPaused) {{
                    this.resume();
                }} else {{
                    this.pause();
                }}
            }}
            
            pause() {{
                if (!this.isRunning || this.isPaused) return;
                
                this.isPaused = true;
                this.pauseStart = Date.now();
                clearInterval(this.interval);
                this.updateStatus('paused');
            }}
            
            resume() {{
                if (!this.isRunning || !this.isPaused) return;
                
                this.isPaused = false;
                this.pausedTime += (Date.now() - this.pauseStart) / 1000;
                this.startTime = Date.now() - this.pausedTime * 1000;
                this.updateStatus('running');
                
                this.interval = setInterval(() => {{
                    const elapsed = (Date.now() - this.startTime) / 1000;
                    this.remaining = Math.max(0, this.totalDuration - elapsed);
                    
                    this.updateDisplay();
                    this.updateProgress();
                    
                    if (this.remaining <= 0) {{
                        this.stop();
                        this.onFinished();
                    }}
                }}, 50);
            }}
            
            stop() {{
                this.isRunning = false;
                this.isPaused = false;
                clearInterval(this.interval);
                this.updateStatus('stopped');
            }}
            
            reset() {{
                this.stop();
                this.remaining = this.totalDuration;
                this.pausedTime = 0;
                this.updateDisplay();
                this.updateProgress();
                document.body.classList.remove('finished');
            }}
            
            updateDisplay() {{
                const days = Math.floor(this.remaining / (24 * 60 * 60));
                const hours = Math.floor((this.remaining % (24 * 60 * 60)) / (60 * 60));
                const minutes = Math.floor((this.remaining % (60 * 60)) / 60);
                const seconds = Math.floor(this.remaining % 60);
                const milliseconds = Math.floor((this.remaining - Math.floor(this.remaining)) * 1000);
                
                document.getElementById('days').textContent = days.toString().padStart(2, '0');
                document.getElementById('hours').textContent = hours.toString().padStart(2, '0');
                document.getElementById('minutes').textContent = minutes.toString().padStart(2, '0');
                document.getElementById('seconds').textContent = seconds.toString().padStart(2, '0');
                document.getElementById('milliseconds').textContent = milliseconds.toString().padStart(3, '0');
            }}
            
            updateProgress() {{
                const progress = (this.remaining / this.totalDuration) * 100;
                document.getElementById('progress').style.width = progress + '%';
            }}
            
            updateStatus(status) {{
                const statusEl = document.getElementById('status');
                statusEl.textContent = {{
                    'running': '倒计时中...',
                    'paused': '已暂停',
                    'stopped': '已停止'
                }}[status];
                statusEl.className = 'status ' + status;
            }}
            
            onFinished() {{
                document.body.classList.add('finished');
                document.getElementById('status').textContent = '时间到！';
                document.getElementById('status').className = 'status stopped';
            }}
        }}
        
        createParticles();
        const countdown = new Countdown();
    </script>
</body>
</html>
"""
    
    def save_html(self, filename: str = "countdown.html"):
        """保存HTML文件"""
        html_content = self.generate_html()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"HTML文件已保存: {filename}")

def main():
    """交互式演示"""
    agent = CountdownAgent()
    agent.exam_name = "期末考试"
    agent.set_duration_quick(hours=2, minutes=0, seconds=0)
    
    print("考试倒计时智能体")
    print(f"考试名称: {agent.exam_name}")
    print("默认倒计时: 2小时")
    
    # 保存HTML页面
    agent.save_html()
    
    # 命令行倒计时演示
    def print_time(time_data):
        if 'finished' in time_data:
            print("\n时间到！考试结束！")
        else:
            display = agent.format_time_display(time_data)
            print(f"\r剩余时间: {display}", end='')
    
    try:
        agent.timer.run(callback=print_time)
    except KeyboardInterrupt:
        print("\n倒计时已停止")

if __name__ == "__main__":
    main()
