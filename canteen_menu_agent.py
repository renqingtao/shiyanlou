from typing import List, Dict, Any, Optional

class MenuItem:
    """菜品类"""
    
    def __init__(self, name: str, price: float, category: str, description: str = "", image: str = ""):
        self.name = name
        self.price = price
        self.category = category
        self.description = description
        self.image = image
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'price': self.price,
            'category': self.category,
            'description': self.description,
            'image': self.image
        }

class CategoryFilter:
    """分类筛选模块 - B分支"""
    
    def __init__(self):
        self.categories = []
        self.current_category = "全部"
    
    def load_categories(self, categories: List[str]):
        """加载分类列表"""
        self.categories = ["全部"] + sorted(categories)
    
    def set_category(self, category: str):
        """设置当前分类"""
        if category in self.categories:
            self.current_category = category
            return True
        return False
    
    def get_current_category(self) -> str:
        """获取当前分类"""
        return self.current_category
    
    def get_all_categories(self) -> List[str]:
        """获取所有分类"""
        return self.categories
    
    def filter_items(self, items: List[MenuItem]) -> List[MenuItem]:
        """根据当前分类筛选菜品"""
        if self.current_category == "全部":
            return items
        return [item for item in items if item.category == self.current_category]

class MenuSkeleton:
    """菜单骨架布局模块 - A分支"""
    
    def __init__(self):
        self.items: List[MenuItem] = []
    
    def add_item(self, item: MenuItem):
        """添加菜品"""
        self.items.append(item)
    
    def remove_item(self, item_name: str) -> bool:
        """删除菜品"""
        for i, item in enumerate(self.items):
            if item.name == item_name:
                del self.items[i]
                return True
        return False
    
    def get_items(self) -> List[MenuItem]:
        """获取所有菜品"""
        return self.items
    
    def get_categories(self) -> List[str]:
        """获取所有分类"""
        categories = set()
        for item in self.items:
            categories.add(item.category)
        return list(categories)
    
    def get_total_items(self) -> int:
        """获取菜品总数"""
        return len(self.items)

class CanteenMenuAgent:
    """食堂菜单智能体"""
    
    def __init__(self):
        self.skeleton = MenuSkeleton()
        self.filter = CategoryFilter()
        self._load_default_menu()
    
    def _load_default_menu(self):
        """加载默认菜单数据"""
        menu_data = [
            {"name": "红烧肉", "price": 28, "category": "热菜", "description": "肥而不腻，入口即化"},
            {"name": "宫保鸡丁", "price": 22, "category": "热菜", "description": "香辣可口，花生酥脆"},
            {"name": "鱼香肉丝", "price": 20, "category": "热菜", "description": "酸甜微辣，下饭神器"},
            {"name": "蒜蓉西兰花", "price": 16, "category": "素菜", "description": "清爽健康，营养丰富"},
            {"name": "干煸豆角", "price": 18, "category": "素菜", "description": "干香入味，越嚼越香"},
            {"name": "凉拌黄瓜", "price": 10, "category": "凉菜", "description": "清凉爽口，解腻佳品"},
            {"name": "夫妻肺片", "price": 26, "category": "凉菜", "description": "麻辣鲜香，经典川味"},
            {"name": "西红柿鸡蛋汤", "price": 12, "category": "汤品", "description": "酸甜开胃，老少皆宜"},
            {"name": "冬瓜排骨汤", "price": 24, "category": "汤品", "description": "营养滋补，汤鲜味美"},
            {"name": "扬州炒饭", "price": 15, "category": "主食", "description": "粒粒分明，配料丰富"},
            {"name": "葱油拌面", "price": 12, "category": "主食", "description": "葱香浓郁，劲道爽滑"},
            {"name": "鲜肉包子", "price": 3, "category": "早餐", "description": "皮薄馅大，汁多味美"},
            {"name": "豆浆", "price": 4, "category": "早餐", "description": "醇香浓郁，营养健康"},
            {"name": "油条", "price": 3, "category": "早餐", "description": "外酥里嫩，经典早点"},
            {"name": "水果拼盘", "price": 18, "category": "甜点", "description": "新鲜水果，五彩缤纷"},
            {"name": "酸奶", "price": 8, "category": "甜点", "description": "酸甜可口，助消化"},
        ]
        
        for item in menu_data:
            self.skeleton.add_item(MenuItem(**item))
        
        self.filter.load_categories(self.skeleton.get_categories())
    
    def set_category(self, category: str) -> bool:
        """切换分类"""
        return self.filter.set_category(category)
    
    def get_current_category(self) -> str:
        """获取当前分类"""
        return self.filter.get_current_category()
    
    def get_categories(self) -> List[str]:
        """获取所有分类"""
        return self.filter.get_all_categories()
    
    def get_filtered_items(self) -> List[MenuItem]:
        """获取筛选后的菜品"""
        return self.filter.filter_items(self.skeleton.get_items())
    
    def get_menu_summary(self) -> Dict[str, Any]:
        """获取菜单摘要"""
        items = self.get_filtered_items()
        return {
            'category': self.get_current_category(),
            'total_items': len(items),
            'items': [item.to_dict() for item in items]
        }
    
    def add_dish(self, name: str, price: float, category: str, description: str = "") -> bool:
        """添加新菜品"""
        if any(item.name == name for item in self.skeleton.get_items()):
            return False
        
        self.skeleton.add_item(MenuItem(name, price, category, description))
        self.filter.load_categories(self.skeleton.get_categories())
        return True
    
    def generate_html(self) -> str:
        """生成菜单页面HTML - A分支：骨架布局"""
        categories = self.get_categories()
        items = self.get_filtered_items()
        
        category_buttons = "".join([
            f'<button class="category-btn {"active" if cat == self.get_current_category() else ""}" data-category="{cat}">{cat}</button>'
            for cat in categories
        ])
        
        menu_items = "".join([
            f'''
            <div class="menu-item">
                <div class="item-image">
                    <div class="image-placeholder">
                        <span class="food-icon">🍽️</span>
                    </div>
                </div>
                <div class="item-info">
                    <h3 class="item-name">{item.name}</h3>
                    <p class="item-desc">{item.description}</p>
                </div>
                <div class="item-price">¥{item.price}</div>
            </div>
            '''
            for item in items
        ])
        
        html_content = f'''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>食堂菜单</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        /* 头部 */
        .header {{
            text-align: center;
            margin-bottom: 30px;
        }}

        .header h1 {{
            font-size: 32px;
            color: #2c3e50;
            margin-bottom: 10px;
        }}

        .header p {{
            color: #7f8c8d;
            font-size: 14px;
        }}

        /* 分类标签 */
        .category-bar {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            margin-bottom: 30px;
        }}

        .category-btn {{
            padding: 10px 24px;
            border: none;
            border-radius: 30px;
            font-size: 14px;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
            background: #fff;
            color: #5d6d7e;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        }}

        .category-btn:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12);
        }}

        .category-btn.active {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #fff;
            box-shadow: 0 4px 16px rgba(102, 126, 234, 0.4);
        }}

        /* 菜单容器 */
        .menu-container {{
            max-width: 800px;
            margin: 0 auto;
        }}

        /* 菜品卡片 */
        .menu-item {{
            display: flex;
            align-items: center;
            background: #fff;
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 16px;
            box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
            transition: all 0.3s ease;
        }}

        .menu-item:hover {{
            transform: translateY(-3px);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
        }}

        /* 菜品图片 */
        .item-image {{
            width: 80px;
            height: 80px;
            flex-shrink: 0;
            margin-right: 20px;
        }}

        .image-placeholder {{
            width: 100%;
            height: 100%;
            border-radius: 12px;
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            display: flex;
            justify-content: center;
            align-items: center;
        }}

        .food-icon {{
            font-size: 36px;
        }}

        /* 菜品信息 */
        .item-info {{
            flex: 1;
            min-width: 0;
        }}

        .item-name {{
            font-size: 18px;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 6px;
        }}

        .item-desc {{
            font-size: 14px;
            color: #95a5a6;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }}

        /* 菜品价格 */
        .item-price {{
            font-size: 24px;
            font-weight: 700;
            color: #e74c3c;
            margin-left: 20px;
            flex-shrink: 0;
        }}

        /* 空状态 */
        .empty-state {{
            text-align: center;
            padding: 60px 20px;
            color: #95a5a6;
        }}

        .empty-state-icon {{
            font-size: 48px;
            margin-bottom: 16px;
        }}

        /* 统计信息 */
        .stats {{
            text-align: center;
            margin-bottom: 20px;
            font-size: 14px;
            color: #7f8c8d;
        }}

        /* 响应式设计 */
        @media (max-width: 480px) {{
            .menu-item {{
                flex-direction: column;
                text-align: center;
            }}
            
            .item-image {{
                margin-right: 0;
                margin-bottom: 12px;
            }}
            
            .item-price {{
                margin-left: 0;
                margin-top: 12px;
            }}
            
            .category-btn {{
                padding: 8px 16px;
                font-size: 12px;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🍱 食堂菜单</h1>
        <p>今日精选美味，欢迎品尝</p>
    </div>

    <div class="category-bar">
        {category_buttons}
    </div>

    <div class="stats" id="stats">
        共 <span id="count">{len(items)}</span> 道菜品
    </div>

    <div class="menu-container" id="menuContainer">
        {menu_items}
    </div>

    <script>
        // B分支：分类筛选逻辑
        class MenuFilter {{
            constructor() {{
                this.items = {[item.to_dict() for item in self.skeleton.get_items()]};
                this.currentCategory = '{self.get_current_category()}';
                this.init();
            }}

            init() {{
                this.bindEvents();
            }}

            bindEvents() {{
                const buttons = document.querySelectorAll('.category-btn');
                buttons.forEach(btn => {{
                    btn.addEventListener('click', (e) => {{
                        const category = e.target.dataset.category;
                        this.filterByCategory(category);
                    }});
                }});
            }}

            filterByCategory(category) {{
                this.currentCategory = category;
                
                // 更新按钮状态
                document.querySelectorAll('.category-btn').forEach(btn => {{
                    btn.classList.remove('active');
                    if (btn.dataset.category === category) {{
                        btn.classList.add('active');
                    }}
                }});

                // 筛选菜品
                let filtered = this.items;
                if (category !== '全部') {{
                    filtered = this.items.filter(item => item.category === category);
                }}

                // 更新统计
                document.getElementById('count').textContent = filtered.length;

                // 更新菜单显示
                this.renderMenu(filtered);
            }}

            renderMenu(items) {{
                const container = document.getElementById('menuContainer');
                
                if (items.length === 0) {{
                    container.innerHTML = `
                        <div class="empty-state">
                            <div class="empty-state-icon">🥺</div>
                            <p>暂无该分类的菜品</p>
                        </div>
                    `;
                    return;
                }}

                const html = items.map(item => `
                    <div class="menu-item">
                        <div class="item-image">
                            <div class="image-placeholder">
                                <span class="food-icon">🍽️</span>
                            </div>
                        </div>
                        <div class="item-info">
                            <h3 class="item-name">${item.name}</h3>
                            <p class="item-desc">${item.description}</p>
                        </div>
                        <div class="item-price">¥${item.price}</div>
                    </div>
                `).join('');

                container.innerHTML = html;
            }}
        }}

        // 初始化菜单筛选
        const menuFilter = new MenuFilter();
    </script>
</body>
</html>
'''
        return html_content
    
    def save_html(self, filename: str = "canteen_menu.html"):
        """保存HTML文件"""
        html_content = self.generate_html()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"HTML文件已保存: {filename}")

def main():
    """交互式演示"""
    agent = CanteenMenuAgent()
    
    print("食堂菜单智能体")
    print("支持分类筛选：全部、热菜、素菜、凉菜、汤品、主食、早餐、甜点")
    print("输入 'list' 查看当前分类菜单")
    print("输入 'cat <分类>' 切换分类")
    print("输入 'add' 添加新菜品")
    print("输入 'save' 保存菜单页面")
    print("输入 'quit' 退出\n")
    
    while True:
        user_input = input("> ").strip()
        
        if user_input.lower() == 'quit':
            print("再见！")
            break
        
        if user_input.lower() == 'list':
            summary = agent.get_menu_summary()
            print(f"\n当前分类: {summary['category']}")
            print(f"菜品数量: {summary['total_items']}")
            print("-" * 40)
            for item in summary['items']:
                print(f"• {item['name']} - ¥{item['price']}")
                if item['description']:
                    print(f"  {item['description']}")
            print()
        
        elif user_input.startswith('cat '):
            category = user_input[4:]
            if agent.set_category(category):
                print(f"已切换到: {category}")
            else:
                print(f"分类 '{category}' 不存在")
        
        elif user_input.lower() == 'add':
            name = input("菜品名称: ")
            price = float(input("价格: "))
            category = input("分类: ")
            desc = input("描述(可选): ")
            if agent.add_dish(name, price, category, desc):
                print(f"已添加: {name}")
            else:
                print("添加失败，菜品已存在")
        
        elif user_input.lower() == 'save':
            agent.save_html()
        
        else:
            print("未知命令，请输入 'list'、'cat <分类>'、'add'、'save' 或 'quit'")

if __name__ == "__main__":
    main()
