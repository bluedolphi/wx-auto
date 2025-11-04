---
name: wx-auto
description: 这个技能提供完整的微信自动化解决方案，包含可直接调用的处理器和脚本。当用户要求发送微信消息、批量发送、或微信自动化操作时，必须直接使用技能中现有的处理器、脚本和工具，严禁创建任何新的代码文件。技能支持智能内容识别、批量发送、广播发送等功能，所有操作都通过现有代码完成。
---

# 微信自动化技能 (wx-auto)

## 技能概述

这个技能提供完整的微信自动化解决方案，包含可直接调用的处理器、脚本和工具。**重要约束：严禁创建任何新的代码文件**，所有微信操作都必须通过技能中现有的代码和工具完成。

### 🚫 禁止行为
- 不要创建任何新的 .py 文件
- 不要重新实现微信发送功能
- 不要生成新的脚本或代码
- 不要复制或重写现有功能

### ✅ 必须使用现有资源
- `scripts/wx_auto_processor.py` - 主要处理器（支持代码调用和命令行）
- `assets/message_templates.py` - 消息模板
- `references/` - 参考文档和API说明

技能会自动识别发送内容的类型（文本/图片/文件）并选择合适的发送方式，通过现有代码完成所有操作。

## 使用时机和调用方式

### ⚡ 立即使用现有代码的时机

当用户表达以下需求时，**必须立即调用技能中的现有代码**，不创建任何新文件：

1. **发送微信消息**："帮我发微信给张三"、"发送消息到微信群"
2. **批量发送**："批量发消息"、"群发通知"、"给多个联系人发消息"
3. **文件/图片发送**："发送图片"、"发文件"、"发文档"
4. **微信自动化**："微信自动发送"、"定时发消息"、"自动化操作"

### 📋 调用步骤（禁止跳过）

1. **立即导入现有处理器**：
   ```python
   # 方式1：直接使用类
   from scripts.wx_auto_processor import WxAutoProcessor
   handler = WxAutoProcessor()

   # 方式2：使用便捷函数（推荐）
   from scripts.wx_auto_processor import create_wx_auto_handler
   handler = create_wx_auto_handler()
   ```

2. **直接调用现有方法**：
   - `handler.smart_send(content, contact)` - 智能发送
   - `handler.batch_send(contents, contacts)` - 批量发送
   - `handler.broadcast_send(content, contacts)` - 广播发送

3. **使用命令行脚本**：
   ```bash
   python scripts/wx_auto_processor.py --action send --content "消息" --contact "联系人"
   ```

### 🚨 约束违规示例

❌ **错误做法**（创建新文件）：
```python
# 不要这样做！
def send_wechat_message(message, contact):
    # 重新实现发送逻辑 - 禁止！
    pass
```

✅ **正确做法**（使用现有代码）：
```python
# 必须这样做！
from scripts.wx_auto_processor import create_wx_auto_handler
handler = create_wx_auto_handler()
result = handler.smart_send(message, contact)
```

## 使用场景

## 核心功能

### 智能发送 (smart_send)
自动识别内容类型并选择合适的发送方式：
- 文本内容：使用文本消息发送
- 图片路径（.jpg, .png, .gif等）：使用图片发送
- 文件路径（.pdf, .doc, .zip等）：使用文件发送

### 批量发送 (batch_send)
支持混合内容类型的批量发送：
- 逐个发送，避免频率限制
- 支持发送间隔控制
- 详细的发送状态跟踪

### 广播发送 (broadcast_send)
将同一内容发送给多个联系人：
- 内置延迟机制
- 批量联系人处理

## 操作流程

### 1. 初始化微信连接
```python
from scripts.wx_auto_processor import create_wx_auto_handler

# 创建处理器实例
handler = create_wx_auto_handler()

# 微信会自动初始化（如果已登录）
```

### 2. 智能发送内容
根据内容自动选择发送方式：

**发送文本消息：**
```python
result = handler.smart_send("你好，这是一条测试消息", "联系人名称")
```

**发送图片（自动识别）：**
```python
result = handler.smart_send("C:/path/to/image.jpg", "联系人名称")
```

**发送文件（自动识别）：**
```python
result = handler.smart_send("C:/path/to/document.pdf", "联系人名称")
```

### 3. 批量发送操作
**混合内容批量发送：**
```python
contents = [
    "开始消息",
    "C:/images/photo.jpg",  # 图片
    "中间文本消息",
    "C:/docs/report.pdf",   # 文件
    "结束消息"
]
contacts = ["联系人1", "联系人1", "联系人2", "联系人2", "联系人3"]

result = handler.batch_send(contents, contacts, delay=1.0)
```

**广播发送：**
```python
message = "重要通知：系统维护通知"
contacts = ["群组1", "群组2", "联系人A"]
result = handler.broadcast_send(message, contacts, delay=2.0)
```

## 使用脚本执行

对于复杂或重复性任务，使用可执行脚本：

```bash
# 发送单条消息
python scripts/wx_auto_processor.py --action send --content "消息内容" --contact "联系人"

# 批量发送
python scripts/wx_auto_processor.py --action batch --contents "消息1" "消息2" --contacts "联系人1" "联系人2" --delay 1.0

# 广播发送
python scripts/wx_auto_processor.py --action broadcast --content "广播内容" --contacts "联系人1" "联系人2" "联系人3"
```

## 内容类型识别规则

### 自动识别逻辑
1. **路径检测**：包含路径分隔符（\ 或 /）视为文件路径
2. **扩展名识别**：
   - 图片：`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.webp`, `.ico`, `.tiff`, `.tif`
   - 文件：`.txt`, `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.zip`, `.rar`, `.7z`, `.mp4`, `.avi`, `.mov`, `.mp3`, `.wav`, `.exe`, `.msi`, `.apk`, `.iso`, `.csv`, `.json`, `.xml`, `.html`
3. **默认处理**：其他情况视为文本消息

### 智能识别示例
```python
# 文本消息
handler.smart_send("你好", "联系人")  # → 文本消息

# 图片（自动识别）
handler.smart_send("C:/images/photo.jpg", "联系人")  # → 图片发送

# 文件（自动识别）
handler.smart_send("C:/docs/report.pdf", "联系人")  # → 文件发送

# 无扩展名路径（当作文本）
handler.smart_send("C:/path/to/filename", "联系人")  # → 文本消息
```

## 错误处理和最佳实践

### 常见错误处理
1. **微信未登录**：确保微信客户端已登录
2. **联系人不存在**：检查联系人名称，可使用模糊匹配
3. **文件不存在**：确认文件路径正确
4. **发送频率限制**：适当设置发送间隔

### 频率控制建议
- 单条发送：无限制
- 批量发送：建议延迟 1-2 秒
- 大量发送：建议延迟 3-5 秒

### 结果检查
```python
result = handler.smart_send("消息", "联系人")

if result["success"]:
    print("发送成功")
    print(f"消息类型: {result['type']}")
else:
    print(f"发送失败: {result['error']}")
```

## 参考资源

### API 参考
- 详细API文档：`references/wx_auto_api.md`
- 包含 wxautox4 库的完整使用说明

### 使用模式
- 常见使用场景：`references/usage_patterns.md`
- 包含个人通知、工作协作、客户服务等场景的最佳实践

### 消息模板
- 预定义模板：`assets/message_templates.py`
- 包含问候、会议、订单、节日等各种场景的消息模板

## 安全和合规

### 使用限制
1. 仅用于合法合规的微信操作
2. 遵守微信使用条款和相关法律法规
3. 不要发送垃圾信息或恶意内容
4. 尊重他人隐私，不要发送敏感信息

### 最佳实践
1. **频率控制**：避免过于频繁的发送操作
2. **内容验证**：发送前确认文件内容和接收方
3. **错误处理**：实现适当的错误处理和重试机制
4. **日志记录**：记录操作日志便于问题排查

## 故障排除

### 常见问题

**Q: 微信初始化失败怎么办？**
A: 确保微信客户端已登录，且没有其他微信自动化工具在运行。

**Q: 发送消息失败？**
A: 检查联系人名称是否正确，尝试使用 exact_match=False 进行模糊匹配。

**Q: 文件发送失败？**
A: 确认文件路径正确，文件存在，并且格式受支持。

**Q: 批量发送部分失败？**
A: 检查结果数组中的详细信息，针对失败的条目进行单独处理。

### 调试技巧
1. 使用日志记录查看详细错误信息
2. 先测试单条发送，再进行批量操作
3. 检查文件路径和联系人名称的准确性
4. 适当增加发送间隔避免频率限制

## 更新和维护

技能定期更新以支持新的微信功能和改进用户体验。如遇到问题或需要新功能，请参考最新文档或提交反馈。

---

## 🔒 最终约束声明

**当使用此技能时，必须遵守以下硬性约束：**

1. **绝对禁止创建新文件**：任何情况下都不要创建 .py、.md 或其他新文件
2. **必须使用现有代码**：所有微信操作都通过 `scripts/wx_auto_processor.py` 和现有资源完成
3. **直接调用现有方法**：不要重新实现任何微信功能
4. **使用现有资源**：充分利用 `assets/`、`references/` 中的现有资源

**如果现有代码无法满足需求**：
- 首先检查是否正确使用了现有功能
- 查阅 `references/` 中的完整文档
- 使用 `assets/message_templates.py` 中的模板
- 调用命令行脚本 `scripts/wx_auto_processor.py`

**记住：这个技能的目标是避免重复开发，直接使用经过测试的现有解决方案！**

---

*注意：使用此技能前请确保已安装 wxautox4 库：`pip install wxautox4`*