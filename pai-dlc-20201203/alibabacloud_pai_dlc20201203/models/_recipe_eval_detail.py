# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeEvalDetail(DaraModel):
    def __init__(
        self,
        command: str = None,
        envs: Dict[str, str] = None,
        image: str = None,
        is_default_detail: bool = None,
        model: str = None,
        params_json: Dict[str, Any] = None,
        renderer: str = None,
        resource: main_models.RecipeResource = None,
        resource_id: int = None,
        runtime_minutes: int = None,
    ):
        # 评测启动命令（argv 形态）。选填：留空表示模板不表态，建作业时由调用方供给；参数层的字符串型 pai.entrypoint（模块形态）优先于本字段，此时 Command 存而不生效
        self.command = command
        # 模板环境变量，map<string,string>；评测作业取本子表的值（与训练子表各自独立，因为两侧镜像不同）。建作业时与请求的 Envs 按 key 合并，同名以请求为准；禁止放入凭据，以 _PAI_PRIVATE_ENV_ 开头的名字会被拒
        self.envs = envs
        # 评测镜像。选填：留空表示模板不表态，建作业时由调用方供给。填写时必须固定到 sha256 摘要（name@sha256:<64 位十六进制>）或显式 tag（name:tag）；裸镜像名（隐式 :latest）会被拒绝
        self.image = image
        # 仅平台调用方可置 true，且仍须通过本次 WorkspaceId 的 RAM 鉴权。custom 发布的默认限其工作空间；官方 preset 发布的默认不绑定用户空间，作为公共官方回退。继承先查当前空间默认，再回退公共官方默认。false 为普通明细，不参加默认继承，但通过来源 Recipe 的读取鉴权后仍可按 ID 引用；其他空空间明细不会自动公开。
        self.is_default_detail = is_default_detail
        # 子表所属模型名；留空则继承主行 Model
        self.model = model
        # 框架默认参数层，原始 JSON 对象；作为默认值层，创建时不做保留键校验，出现时必须是合法 JSON
        self.params_json = params_json
        # 配置渲染器，取值：hydra；一期仅实现 hydra，留空即默认
        self.renderer = renderer
        # 内联资源池；与 ResourceId 二选一，内联资源必须为 eval 类型。引用既有池时须满足来源 Recipe 的工作空间范围和读取权限。
        self.resource = resource
        # 引用既有评测资源池行 ID；与 Resource 二选一，不存在返回 Recipe.InvalidParameter（400），原有资源类型校验保持。该行须从当前租户及工作空间的来源 Recipe 或公共官方来源 Recipe 到达，同时通过本次 paidlc:CreateRecipe 与来源 paidlc:GetRecipe 鉴权；同一行的任一可读来源即可，无需 SourceRecipeId。
        self.resource_id = resource_id
        # 预计运行时长（分钟），须 >= 0；0 与缺省均表示模板不表态，作业不设运行时长上限（无平台默认值）
        self.runtime_minutes = runtime_minutes

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command

        if self.envs is not None:
            result['Envs'] = self.envs

        if self.image is not None:
            result['Image'] = self.image

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.params_json is not None:
            result['ParamsJson'] = self.params_json

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('Envs') is not None:
            self.envs = m.get('Envs')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('ParamsJson') is not None:
            self.params_json = m.get('ParamsJson')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('Resource') is not None:
            temp_model = main_models.RecipeResource()
            self.resource = temp_model.from_map(m.get('Resource'))

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        return self

