from tortoise import fields

from models._base import AbstractBaseModel


class Permission(AbstractBaseModel):
    """权限模型"""

    name = fields.CharField(max_length=100, unique=True, description="权限名称")
    code = fields.CharField(max_length=100, unique=True, description="权限代码")
    description = fields.CharField(
        max_length=255, blank=True, null=True, description="权限描述"
    )
    resource = fields.CharField(max_length=100, description="资源名称")
    action = fields.CharField(max_length=50, description="操作类型")

    class Meta:
        table = "permissions"
        unique_together = [("resource", "action")]

    def __str__(self):
        return f"{self.resource}:{self.action}"
