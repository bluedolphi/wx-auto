# 微信自动化 API 参考

## wxautox4 库 API 文档

### 主要类和方法

#### WeChat 类

微信自动化的主要接口类。

**初始化:**
```python
from wxautox4 import WeChat
wx = WeChat()
```

**发送消息方法:**

- `SendMsg(message, who=None, exact=True)`
  - 发送文本消息
  - 参数: message (str) - 消息内容, who (str) - 联系人名称, exact (bool) - 是否精确匹配
  - 返回: None

- `SendFiles(filepath=None, who=None, exact=True)`
  - 发送文件（支持图片、文档等）
  - 参数: filepath (str) - 文件路径, who (str) - 联系人名称, exact (bool) - 是否精确匹配
  - 返回: None

### 联系人匹配规则

#### 精确匹配 (exact=True)
- 完全匹配联系人名称
- 大小写敏感
- 适用于已知确切联系人名称的情况

#### 模糊匹配 (exact=False)
- 部分匹配联系人名称
- 不区分大小写
- 适用于联系人名称较长或不确定完整名称的情况

### 支持的文件格式

#### 图片格式
- `.jpg`, `.jpeg` - JPEG 图片
- `.png` - PNG 图片
- `.gif` - GIF 动图
- `.bmp` - 位图
- `.webp` - WebP 图片
- `.ico` - 图标文件
- `.tiff`, `.tif` - TIFF 图片

#### 文档格式
- `.txt` - 文本文件
- `.pdf` - PDF 文档
- `.doc`, `.docx` - Word 文档
- `.xls`, `.xlsx` - Excel 表格
- `.ppt`, `.pptx` - PowerPoint 演示文稿

#### 压缩文件
- `.zip` - ZIP 压缩包
- `.rar` - RAR 压缩包
- `.7z` - 7-Zip 压缩包

#### 媒体文件
- `.mp4`, `.avi`, `.mov` - 视频文件
- `.mp3`, `.wav` - 音频文件

#### 其他格式
- `.exe`, `.msi` - 可执行文件
- `.apk` - Android 应用包
- `.iso` - 光盘镜像
- `.csv` - CSV 数据文件
- `.json` - JSON 数据文件
- `.xml` - XML 文件
- `.html` - HTML 文件

### 错误处理

#### 常见错误类型

1. **微信未登录**
   - 错误信息: "微信未登录"
   - 解决方案: 确保微信客户端已登录

2. **联系人不存在**
   - 错误信息: "联系人不存在"
   - 解决方案: 检查联系人名称，尝试使用模糊匹配

3. **文件不存在**
   - 错误信息: "文件不存在"
   - 解决方案: 确认文件路径正确，文件存在

4. **不支持的文件格式**
   - 错误信息: "不支持的文件格式"
   - 解决方案: 使用支持的文件格式

### 性能优化建议

#### 发送频率控制
- 单条发送: 无限制
- 批量发送: 建议延迟 1-2 秒
- 大量发送: 建议延迟 3-5 秒

#### 内存管理
- 大文件发送前检查文件大小
- 避免同时处理过多文件
- 及时释放资源

### 安全注意事项

1. **隐私保护**
   - 不要发送敏感信息
   - 确认接收方身份

2. **频率控制**
   - 避免频繁发送消息
   - 防止被微信限制

3. **文件安全**
   - 发送前检查文件内容
   - 不要发送恶意文件

### 调试技巧

#### 日志记录
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### 错误捕获
```python
try:
    result = wx.SendMsg("测试消息", who="联系人")
except Exception as e:
    print(f"发送失败: {e}")
```

#### 状态检查
```python
# 检查微信是否已登录
try:
    wx = WeChat()
    print("微信连接正常")
except:
    print("微信连接失败")
```

### 示例代码

#### 基础发送
```python
from wxautox4 import WeChat

wx = WeChat()
wx.SendMsg("你好", who="文件传输助手")
```

#### 发送文件
```python
wx.SendFiles(filepath="C:/path/to/file.pdf", who="张三")
```

#### 批量发送
```python
contacts = ["张三", "李四", "王五"]
message = "群发消息"

for contact in contacts:
    wx.SendMsg(message, who=contact)
    time.sleep(1)  # 延迟1秒
```