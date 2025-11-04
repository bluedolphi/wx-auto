#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信消息模板
提供常用的消息模板，可以直接使用或修改
"""


class MessageTemplates:
    """微信消息模板类"""

    # 问候类模板
    @staticmethod
    def morning_greeting(name=None):
        """早上好问候"""
        if name:
            return f"亲爱的{name}，早上好！☀️ 祝您有美好的一天！"
        return "早上好！☀️ 祝您有美好的一天！"

    @staticmethod
    def afternoon_greeting(name=None):
        """下午好问候"""
        if name:
            return f"亲爱的{name}，下午好！☕ 工作顺利！"
        return "下午好！☕ 工作顺利！"

    @staticmethod
    def evening_greeting(name=None):
        """晚上好问候"""
        if name:
            return f"亲爱的{name}，晚上好！🌙 休息愉快！"
        return "晚上好！🌙 休息愉快！"

    # 工作类模板
    @staticmethod
    def meeting_notice(time, location, topic, duration=None):
        """会议通知"""
        notice = f"""
📅 会议通知

🕒 时间：{time}
📍 地点：{location}
📝 主题：{topic}
        """
        if duration:
            notice += f"\n⏱️ 时长：{duration}"

        notice += "\n\n请准时参加，谢谢！"
        return notice.strip()

    @staticmethod
    def work_report(title, content, next_steps=None):
        """工作报告"""
        report = f"""
📊 {title}

{content}
        """

        if next_steps:
            report += f"""
🎯 下一步计划：
{next_steps}
            """

        return report.strip()

    @staticmethod
    def task_assignment(assignee, task, deadline, priority="普通"):
        """任务分配"""
        priority_emoji = {"高": "🔴", "中": "🟡", "低": "🟢", "普通": "🔵"}
        emoji = priority_emoji.get(priority, "🔵")

        return f"""
📋 任务分配

👤 负责人：{assignee}
📝 任务内容：{task}
⏰ 截止时间：{deadline}
{emoji} 优先级：{priority}

请按时完成，如有问题请及时沟通。
        """.strip()

    # 生活类模板
    @staticmethod
    def birthday_wish(name):
        """生日祝福"""
        return f"""
🎂 生日快乐！

亲爱的{name}：
在这个特别的日子里，祝你生日快乐！
愿你的每一天都充满阳光和欢笑，
所有的梦想都能实现，
所有的期待都能成真！

🎉🎂🎈
        """.strip()

    @staticmethod
    def festival_greeting(festival, name=None):
        """节日祝福"""
        festival_emoji = {
            "春节": "🧧", "元宵节": "🏮", "端午节": "🫔", "中秋节": "🥮",
            "国庆节": "🇨🇳", "圣诞节": "🎄", "元旦": "🎊", "情人节": "💝"
        }
        emoji = festival_emoji.get(festival, "🎉")

        if name:
            return f"{emoji} {name}，{festival}快乐！祝您节日愉快，阖家幸福！"
        return f"{emoji} {festival}快乐！祝您节日愉快，阖家幸福！"

    @staticmethod
    def get_well_wish(name=None):
        """康复祝福"""
        if name:
            return f"""
💐 祝福{name}

听说您身体不适，请好好休息，
祝您早日康复，恢复健康！
需要帮助请随时告诉我。

💪🌻
            """.strip()
        return "祝您早日康复，好好休息！💪"

    # 商务类模板
    @staticmethod
    def order_confirmation(order_id, items, total_amount, delivery_info):
        """订单确认"""
        items_text = "\n".join([f"• {item}" for item in items])

        return f"""
📦 订单确认

🔢 订单号：{order_id}
🛍️ 商品清单：
{items_text}

💰 总金额：¥{total_amount}
🚚 配送信息：{delivery_info}

感谢您的购买！我们会尽快为您安排发货。
        """.strip()

    @staticmethod
    def appointment_confirmation(service, time, location, notes=""):
        """预约确认"""
        confirmation = f"""
📅 预约确认

🏷️ 服务类型：{service}
🕒 预约时间：{time}
📍 地点：{location}
        """

        if notes:
            confirmation += f"\n📝 备注：{notes}"

        confirmation += "\n\n请准时到达，如有变动请提前通知。"
        return confirmation.strip()

    @staticmethod
    def thank_you_message(reason, name=None):
        """感谢消息"""
        if name:
            return f"""
🙏 感谢信

亲爱的{name}：

感谢您{reason}。
您的支持让我非常感动，
这份情谊我会永远珍惜。

🌟💖
            """.strip()
        return f"🙏 感谢您{reason}！"

    # 通知类模板
    @staticmethod
    def urgent_notice(title, content, action_required=""):
        """紧急通知"""
        notice = f"""
🚨 紧急通知

📌 {title}

{content}
        """

        if action_required:
            notice += f"\n⚡ 需要行动：{action_required}"

        notice += "\n\n请立即处理！"
        return notice.strip()

    @staticmethod
    def reminder(event, time, location=None):
        """提醒"""
        reminder = f"""
⏰ 提醒

📅 事件：{event}
🕒 时间：{time}
        """

        if location:
            reminder += f"\n📍 地点：{location}"

        reminder += "\n\n请记得准时参加/处理！"
        return reminder.strip()

    @staticmethod
    def system_maintenance_notice(system, start_time, end_time, impact=""):
        """系统维护通知"""
        notice = f"""
🔧 系统维护通知

🖥️ 系统：{system}
🕐 开始时间：{start_time}
🕑 结束时间：{end_time}
        """

        if impact:
            notice += f"\n⚠️ 影响：{impact}"

        notice += "\n\n维护期间系统可能无法正常使用，请提前做好准备。"
        return notice.strip()

    # 社交类模板
    @staticmethod
    def party_invitation(theme, time, location, rsvp_info):
        """聚会邀请"""
        return f"""
🎉 聚会邀请

🎨 主题：{theme}
🕒 时间：{time}
📍 地点：{location}

📝 回复信息：{rsvp_info}

期待您的参与！🥳
        """.strip()

    @staticmethod
    def travel_sharing(destination, highlights, photos_available=True):
        """旅行分享"""
        share = f"""
🌍 旅行分享

🏝️ 目的地：{destination}
✨ 精彩瞬间：
{highlights}
        """

        if photos_available:
            share += "\n📸 已有照片，稍后分享给您！"

        return share.strip()

    @staticmethod
    def recommendation(item, reason, rating=None):
        """推荐"""
        recommendation = f"""
⭐ 推荐

🎯 推荐项目：{item}
💡 推荐理由：{reason}
        """

        if rating:
            stars = "⭐" * rating
            recommendation += f"\n🏆 个人评分：{stars} ({rating}/5)"

        return recommendation.strip()


# 使用示例
if __name__ == "__main__":
    # 演示各种模板的使用
    print("=== 消息模板演示 ===\n")

    print("1. 生日祝福:")
    print(MessageTemplates.birthday_wish("小明"))

    print("\n2. 会议通知:")
    print(MessageTemplates.meeting_notice(
        "2024-01-15 14:00",
        "会议室A",
        "项目进度讨论",
        "1小时"
    ))

    print("\n3. 订单确认:")
    print(MessageTemplates.order_confirmation(
        "ORD20240115001",
        ["商品A x2", "商品B x1"],
        "299.00",
        "预计3-5个工作日送达"
    ))