from tortoise import fields

from models._base import AbstractBaseModel


class Role(AbstractBaseModel):
    """角色模型"""

    name = fields.CharField(max_length=100, unique=True, description="角色名称")
    code = fields.CharField(max_length=100, unique=True, description="角色代码")
    description = fields.CharField(
        max_length=255, blank=True, null=True, description="角色描述"
    )
    is_active = fields.BooleanField(default=True, description="是否启用")

    # 多对多关系：角色拥有多个权限
    permissions = fields.ManyToManyField(
        "models.Permission",
        related_name="roles",
        through="role_permissions",
        description="角色权限",
    )

    class Meta:
        table = "roles"

    def __str__(self):
        return self.name
