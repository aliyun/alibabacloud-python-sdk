# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeEvalDetailView(DaraModel):
    def __init__(
        self,
        command: str = None,
        detail_id: int = None,
        envs: Dict[str, str] = None,
        image: str = None,
        is_default_detail: bool = None,
        model: str = None,
        params_json: Dict[str, Any] = None,
        renderer: str = None,
        resource: main_models.RecipeResourceView = None,
        runtime_minutes: int = None,
    ):
        # 评测启动命令
        self.command = command
        # 评测子表行 ID，恒为具体解析出的行
        self.detail_id = detail_id
        # 评测子表的模板环境变量，map<string,string>，含值全量回显（不脱敏）；因此模板内不得存放凭据。Mode=Eval 的作业取本子表的值，与训练子表各自独立
        self.envs = envs
        # 评测镜像，digest 固定
        self.image = image
        # 是否由平台显式发布为共享默认评测子表。解析先查当前工作空间默认，再回退官方预置发布的公共默认。false 为私有明细；其他空空间明细不会自动作为公共默认。继承仍需当前操作工作空间 RAM 权限。
        self.is_default_detail = is_default_detail
        # 子表所属模型名
        self.model = model
        # 框架默认参数层，原始 JSON 对象回显
        self.params_json = params_json
        # 配置渲染器，取值：hydra
        self.renderer = renderer
        # 已解析的评测资源池
        self.resource = resource
        # 预计运行时长（分钟）；0 表示模板不表态，作业不设运行时长上限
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

        if self.detail_id is not None:
            result['DetailId'] = self.detail_id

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

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('DetailId') is not None:
            self.detail_id = m.get('DetailId')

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
            temp_model = main_models.RecipeResourceView()
            self.resource = temp_model.from_map(m.get('Resource'))

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        return self

