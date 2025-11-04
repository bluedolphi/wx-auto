#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信自动化处理器脚本
用于处理微信发送消息、文件、图片等操作

这是一个可执行的脚本文件，可以被直接调用而不需要加载到上下文中
"""

import os
import sys
import logging
import json
import argparse
from typing import Optional, List, Dict, Any
from pathlib import Path

try:
    from wxautox4 import WeChat
except ImportError:
    print("错误: wxautox4 库未安装，请运行: pip install wxautox4")
    sys.exit(1)


class WxAutoProcessor:
    """微信自动化处理器"""

    def __init__(self, log_level: str = "INFO"):
        """初始化微信自动化处理器"""
        self.wx = None
        self.logger = self._setup_logger(log_level)

    def _setup_logger(self, log_level: str) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger("wx-auto")
        logger.setLevel(getattr(logging, log_level.upper()))

        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)

        return logger

    def initialize_wechat(self) -> bool:
        """初始化微信连接"""
        try:
            self.wx = WeChat()
            self.logger.info("微信初始化成功")
            return True
        except Exception as e:
            self.logger.error(f"微信初始化失败: {str(e)}")
            return False

    def detect_content_type(self, content: str) -> str:
        """
        检测内容类型

        Args:
            content: 要检测的内容

        Returns:
            内容类型: 'text', 'image', 'file'
        """
        # 检查是否为文件路径（包含路径分隔符且具有文件扩展名）
        if '\\' in content or '/' in content:
            # 提取文件扩展名
            _, ext = os.path.splitext(content.lower())

            # 如果有扩展名，可能是文件路径
            if ext:
                # 图片格式
                image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.ico', '.tiff', '.tif'}
                if ext in image_extensions:
                    return 'image'

                # 其他文件类型
                file_extensions = {'.txt', '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
                                 '.zip', '.rar', '.7z', '.mp4', '.avi', '.mov', '.mp3', '.wav',
                                 '.exe', '.msi', '.apk', '.iso', '.csv', '.json', '.xml', '.html'}
                if ext in file_extensions:
                    return 'file'

        # 默认为文本
        return 'text'

    def send_text_message(self, message: str, contact: str, exact_match: bool = True) -> Dict[str, Any]:
        """发送文本消息"""
        if not self._ensure_wechat():
            return {"success": False, "error": "微信初始化失败"}

        try:
            self.wx.SendMsg(message, who=contact, exact=exact_match)
            self.logger.info(f"成功发送消息给 {contact}: {message}")
            return {
                "success": True,
                "message": f"消息已成功发送给 {contact}",
                "contact": contact,
                "content": message,
                "type": "text"
            }
        except Exception as e:
            error_msg = f"发送消息失败: {str(e)}"
            self.logger.error(error_msg)
            return {"success": False, "error": error_msg}

    def send_file(self, file_path: str, contact: str, exact_match: bool = True) -> Dict[str, Any]:
        """发送文件"""
        if not self._ensure_wechat():
            return {"success": False, "error": "微信初始化失败"}

        # 检查文件是否存在
        if not os.path.exists(file_path):
            error_msg = f"文件不存在: {file_path}"
            self.logger.error(error_msg)
            return {"success": False, "error": error_msg}

        try:
            self.wx.SendFiles(filepath=file_path, who=contact, exact=exact_match)
            file_name = os.path.basename(file_path)
            self.logger.info(f"成功发送文件给 {contact}: {file_name}")
            return {
                "success": True,
                "message": f"文件 {file_name} 已成功发送给 {contact}",
                "contact": contact,
                "content": file_path,
                "file_name": file_name,
                "type": "file"
            }
        except Exception as e:
            error_msg = f"发送文件失败: {str(e)}"
            self.logger.error(error_msg)
            return {"success": False, "error": error_msg}

    def send_image(self, image_path: str, contact: str, exact_match: bool = True) -> Dict[str, Any]:
        """发送图片"""
        # 检查是否为图片文件
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.ico', '.tiff', '.tif'}
        file_ext = os.path.splitext(image_path)[1].lower()

        if file_ext not in image_extensions:
            error_msg = f"不支持的图片格式: {file_ext}"
            self.logger.error(error_msg)
            return {"success": False, "error": error_msg}

        result = self.send_file(image_path, contact, exact_match)
        if result["success"]:
            result["type"] = "image"
            result["message"] = f"图片 {result['file_name']} 已成功发送给 {contact}"
        return result

    def smart_send(self, content: str, contact: str, exact_match: bool = True) -> Dict[str, Any]:
        """智能发送 - 自动识别内容类型并选择合适的发送方式"""
        content_type = self.detect_content_type(content)

        if content_type == 'image':
            return self.send_image(content, contact, exact_match)
        elif content_type == 'file':
            return self.send_file(content, contact, exact_match)
        else:
            return self.send_text_message(content, contact, exact_match)

    def batch_send(self, contents: List[str], contacts: List[str], exact_match: bool = True,
                   delay: float = 1.0) -> Dict[str, Any]:
        """批量发送 - 逐个发送，支持混合内容类型"""
        import time

        results = []
        success_count = 0
        error_count = 0

        for i, (content, contact) in enumerate(zip(contents, contacts)):
            try:
                result = self.smart_send(content, contact, exact_match)
                results.append({
                    "index": i,
                    "content": content,
                    "contact": contact,
                    "result": result
                })

                if result["success"]:
                    success_count += 1
                else:
                    error_count += 1

                # 延迟发送（除了最后一条）
                if i < len(contents) - 1 and delay > 0:
                    time.sleep(delay)

            except Exception as e:
                error_msg = f"发送第 {i+1} 条消息时发生异常: {str(e)}"
                self.logger.error(error_msg)
                results.append({
                    "index": i,
                    "content": content,
                    "contact": contact,
                    "result": {"success": False, "error": error_msg}
                })
                error_count += 1

        summary = {
            "success": True,
            "total": len(contents),
            "success_count": success_count,
            "error_count": error_count,
            "results": results,
            "message": f"批量发送完成：成功 {success_count} 条，失败 {error_count} 条"
        }

        self.logger.info(f"批量发送完成 - 总计: {len(contents)}, 成功: {success_count}, 失败: {error_count}")
        return summary

    def broadcast_send(self, content: str, contacts: List[str], exact_match: bool = True,
                      delay: float = 1.0) -> Dict[str, Any]:
        """广播发送 - 将同一内容发送给多个联系人"""
        contents = [content] * len(contacts)
        return self.batch_send(contents, contacts, exact_match, delay)

    def _ensure_wechat(self) -> bool:
        """确保微信已初始化"""
        if not self.wx:
            return self.initialize_wechat()
        return True


def main():
    """命令行接口主函数"""
    parser = argparse.ArgumentParser(description="微信自动化工具")
    parser.add_argument("--action", choices=["send", "batch", "broadcast"], required=True, help="执行的操作")
    parser.add_argument("--content", help="发送的内容")
    parser.add_argument("--contact", help="联系人名称")
    parser.add_argument("--contacts", nargs="+", help="联系人列表")
    parser.add_argument("--contents", nargs="+", help="内容列表")
    parser.add_argument("--exact-match", action="store_true", help="精确匹配联系人")
    parser.add_argument("--delay", type=float, default=1.0, help="发送间隔（秒）")
    parser.add_argument("--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"], help="日志级别")
    parser.add_argument("--config", help="配置文件路径（JSON格式）")

    args = parser.parse_args()

    # 创建处理器
    processor = WxAutoProcessor(log_level=args.log_level)

    try:
        if args.action == "send":
            if not args.content or not args.contact:
                print("错误: 发送操作需要 --content 和 --contact 参数")
                return 1

            result = processor.smart_send(args.content, args.contact, args.exact_match)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["success"] else 1

        elif args.action == "batch":
            if not args.contents or not args.contacts:
                print("错误: 批量发送需要 --contents 和 --contacts 参数")
                return 1

            if len(args.contents) != len(args.contacts):
                print("错误: 内容数量和联系人数量不匹配")
                return 1

            result = processor.batch_send(args.contents, args.contacts, args.exact_match, args.delay)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["success"] else 1

        elif args.action == "broadcast":
            if not args.content or not args.contacts:
                print("错误: 广播发送需要 --content 和 --contacts 参数")
                return 1

            result = processor.broadcast_send(args.content, args.contacts, args.exact_match, args.delay)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["success"] else 1

    except KeyboardInterrupt:
        print("\n操作被用户中断")
        return 1
    except Exception as e:
        print(f"执行过程中发生错误: {str(e)}")
        return 1

    return 0


# 便捷调用函数，用于技能直接调用
def create_wx_auto_handler(log_level: str = "INFO"):
    """
    创建微信自动化处理器实例（兼容旧接口）

    Args:
        log_level: 日志级别

    Returns:
        WxAutoProcessor 实例
    """
    return WxAutoProcessor(log_level)


# 为了向后兼容，提供一个简单的工厂函数
def get_processor():
    """获取微信处理器实例"""
    return WxAutoProcessor()


if __name__ == "__main__":
    sys.exit(main())