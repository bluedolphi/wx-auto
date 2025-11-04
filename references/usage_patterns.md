# 微信自动化使用模式

## 常见使用场景

### 1. 个人通知场景

#### 发送每日提醒
```python
# 每日天气提醒
weather_info = "今天天气晴朗，温度25°C，适合外出"
processor.smart_send(weather_info, "家人")
```

#### 发送位置信息
```python
# 发送当前位置
location = "我现在在公司，坐标：116.404, 39.915"
processor.smart_send(location, "同事")
```

### 2. 工作协作场景

#### 发送工作文件
```python
# 发送工作报告
report_path = "C:/Documents/工作报告.docx"
processor.smart_send(report_path, "上司")
```

#### 发送会议材料
```python
# 批量发送会议材料
materials = [
    "C:/Documents/会议议程.pdf",
    "C:/Documents/会议资料.pptx",
    "会议资料已准备完毕，请查收"
]
contacts = ["同事A", "同事B", "同事C"]
processor.batch_send(materials, contacts, delay=2.0)
```

### 3. 群组管理场景

#### 群发通知
```python
# 节日祝福
festival_message = "祝大家新年快乐，万事如意！"
group_members = ["家人群", "朋友群", "同事群"]
processor.broadcast_send(festival_message, group_members, delay=3.0)
```

#### 发送活动信息
```python
# 发送聚会信息
party_info = """
聚会信息：
时间：周六晚上7点
地点：老地方餐厅
主题：朋友聚餐
请准时参加！
"""
party_image = "C:/Pictures/聚会地点.jpg"

# 先发送文字，再发送图片
contacts = ["朋友1", "朋友2", "朋友3"]
for contact in contacts:
    processor.smart_send(party_info, contact)
    time.sleep(1)
    processor.smart_send(party_image, contact)
    time.sleep(2)
```

### 4. 客户服务场景

#### 发送产品资料
```python
# 发送产品介绍
product_info = "新产品已上市，欢迎了解详情"
product_catalog = "C:/Catalogs/产品目录.pdf"
product_images = [
    "C:/Products/产品1.jpg",
    "C:/Products/产品2.jpg"
]

customer = "客户名称"
contents = [product_info, product_catalog] + product_images
contacts = [customer] * len(contents)
processor.batch_send(contents, contacts, delay=1.5)
```

#### 发送订单确认
```python
# 发送订单信息
order_info = f"""
订单确认：
订单号：{order_id}
商品：{product_name}
数量：{quantity}
金额：{price}
预计发货时间：{ship_date}
感谢您的购买！
"""
processor.smart_send(order_info, "客户")
```

### 5. 教育培训场景

#### 发送学习资料
```python
# 发送课件
lesson_materials = [
    "今日课程内容已上传",
    "C:/Lessons/第一章.pdf",
    "C:/Lessons/练习题.docx",
    "请按时完成作业"
]
student_contacts = ["学生A", "学生B", "学生C"]

for student in student_contacts:
    processor.batch_send(lesson_materials, [student] * len(lesson_materials), delay=1.0)
    time.sleep(2)  # 学生间隔
```

#### 发送通知
```python
# 发送课程变动通知
class_change = "温馨提示：明天课程时间调整为下午2点，请知悉"
class_list = ["班级群", "家长群"]
processor.broadcast_send(class_change, class_list)
```

## 高级使用模式

### 1. 模板化发送

#### 定义消息模板
```python
class MessageTemplates:
    @staticmethod
    def greeting(name):
        return f"亲爱的{name}，早上好！祝您有美好的一天！"

    @staticmethod
    def meeting_notice(time, location, topic):
        return f"""
会议通知：
时间：{time}
地点：{location}
主题：{topic}
请准时参加。
        """

    @staticmethod
    def order_confirmation(order_id, items, total):
        return f"""
订单确认（{order_id}）：
商品：{', '.join(items)}
总金额：¥{total}
感谢您的购买！
        """

# 使用模板
processor.smart_send(MessageTemplates.greeting("张三"), "张三")
```

### 2. 条件发送

#### 基于时间的发送
```python
import datetime

def send_greeting_by_time(contact):
    hour = datetime.datetime.now().hour

    if 6 <= hour < 12:
        message = "早上好！"
    elif 12 <= hour < 18:
        message = "下午好！"
    else:
        message = "晚上好！"

    processor.smart_send(message, contact)
```

#### 基于内容的发送
```python
def send_urgent_message(message, contacts):
    urgent_prefix = "【紧急】"
    if not message.startswith(urgent_prefix):
        message = urgent_prefix + message

    # 紧急消息使用较短延迟
    processor.broadcast_send(message, contacts, delay=0.5)
```

### 3. 批量处理优化

#### 分批发送
```python
def send_in_batches(contents, contacts, batch_size=10, delay=1.0):
    """分批发送，避免一次发送过多"""
    for i in range(0, len(contents), batch_size):
        batch_contents = contents[i:i+batch_size]
        batch_contacts = contacts[i:i+batch_size]

        result = processor.batch_send(batch_contents, batch_contacts, delay)
        print(f"批次 {i//batch_size + 1} 完成: {result['message']}")

        # 批次间延迟
        if i + batch_size < len(contents):
            time.sleep(5)
```

#### 失败重试机制
```python
def send_with_retry(content, contact, max_retries=3):
    """带重试机制的发送"""
    for attempt in range(max_retries):
        result = processor.smart_send(content, contact)

        if result["success"]:
            return result

        print(f"第 {attempt + 1} 次发送失败: {result['error']}")
        if attempt < max_retries - 1:
            time.sleep(2 ** attempt)  # 指数退避

    return {"success": False, "error": f"发送失败，已重试 {max_retries} 次"}
```

### 4. 文件管理

#### 文件存在性检查
```python
def safe_send_file(file_path, contact):
    """安全发送文件，检查文件状态"""
    if not os.path.exists(file_path):
        error_msg = f"文件不存在: {file_path}"
        processor.smart_send(error_msg, contact)
        return {"success": False, "error": error_msg}

    # 检查文件大小
    file_size = os.path.getsize(file_path)
    if file_size > 100 * 1024 * 1024:  # 100MB
        error_msg = f"文件过大 ({file_size/1024/1024:.1f}MB)，可能发送失败"
        processor.smart_send(error_msg, contact)
        return {"success": False, "error": error_msg}

    return processor.send_file(file_path, contact)
```

#### 文件类型验证
```python
def validate_and_send_file(file_path, contact, allowed_types=None):
    """验证文件类型并发送"""
    if allowed_types is None:
        allowed_types = {'.pdf', '.doc', '.docx', '.jpg', '.png'}

    _, ext = os.path.splitext(file_path.lower())

    if ext not in allowed_types:
        error_msg = f"不支持的文件类型: {ext}"
        processor.smart_send(error_msg, contact)
        return {"success": False, "error": error_msg}

    return processor.send_file(file_path, contact)
```

## 错误处理最佳实践

### 1. 异常捕获
```python
def safe_send_operation(content, contact):
    try:
        return processor.smart_send(content, contact)
    except Exception as e:
        error_msg = f"发送操作异常: {str(e)}"
        print(error_msg)
        return {"success": False, "error": error_msg}
```

### 2. 状态检查
```python
def ensure_wechat_ready():
    """确保微信准备就绪"""
    if not processor.initialize_wechat():
        raise Exception("微信初始化失败，请检查微信客户端状态")
```

### 3. 日志记录
```python
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('wx_auto.log'),
        logging.StreamHandler()
    ]
)

def logged_send(content, contact):
    """带日志的发送"""
    logger = logging.getLogger("wx_auto")
    logger.info(f"开始发送: {content} -> {contact}")

    result = processor.smart_send(content, contact)

    if result["success"]:
        logger.info(f"发送成功: {contact}")
    else:
        logger.error(f"发送失败: {contact}, 错误: {result['error']}")

    return result
```

## 性能优化建议

1. **合理设置延迟**: 避免被微信限制，建议 1-3 秒间隔
2. **批量处理**: 对于大量发送，使用批量方法而不是循环单个发送
3. **内存管理**: 处理大文件时注意内存使用
4. **错误恢复**: 实现重试机制和错误恢复策略
5. **日志监控**: 记录操作日志，便于问题排查