from tortoise import fields

from models._base import AbstractBaseModel


class UserRole(AbstractBaseModel):
    """用户角色关联模型"""

    user = fields.ForeignKeyField(
        "models.User", related_name="user_roles", description="用户"
    )
    role = fields.ForeignKeyField(
        "models.Role", related_name="role_users", description="角色"
    )
    is_active = fields.BooleanField(default=True, description="是否启用")

    class Meta:
        table = "user_roles"
        unique_together = [("user", "role")]

    def __str__(self):
        return f"{self.user.username} - {self.role.name}"
