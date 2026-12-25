# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeTrainDetailView(DaraModel):
    def __init__(
        self,
        command: str = None,
        detail_id: int = None,
        envs: Dict[str, str] = None,
        image: str = None,
        inference_image: str = None,
        inference_params_json: Dict[str, Any] = None,
        inference_resource: main_models.RecipeResourceView = None,
        is_default_detail: bool = None,
        model: str = None,
        renderer: str = None,
        runtime_minutes: int = None,
        save_interval_steps_default: int = None,
        train_resource: main_models.RecipeResourceView = None,
        trainer_mode: str = None,
        training_params_json: Dict[str, Any] = None,
    ):
        # 训练启动命令
        self.command = command
        # 训练子表行 ID，恒为具体解析出的行
        self.detail_id = detail_id
        # 训练子表的模板环境变量，map<string,string>，含值全量回显（不脱敏）；因此模板内不得存放凭据。为空表示模板不设环境变量；建作业时与请求 Envs 按 key 合并且同名以请求为准
        self.envs = envs
        # 训练镜像，digest 固定
        self.image = image
        # 推理侧（rollout）镜像，digest 固定；仅 TrainerMode=SeparateAsync 时被建作业消费，为空表示模板未提供推理侧镜像
        self.inference_image = inference_image
        # 推理侧框架默认参数层，原始 JSON 对象回显；仅 TrainerMode=SeparateAsync 时参与合并并压过 TrainingParamsJson，其余形态下回显但不生效
        self.inference_params_json = inference_params_json
        # 已解析的推理侧资源池（inference 类型）；仅 TrainerMode=SeparateAsync 时被建作业消费，为空表示模板未提供推理侧资源
        self.inference_resource = inference_resource
        # 是否由平台显式发布为共享默认训练子表。解析先查当前工作空间默认，再回退官方预置发布的公共默认。false 为私有明细；其他空空间明细不会自动作为公共默认。继承仍需当前操作工作空间 RAM 权限。
        self.is_default_detail = is_default_detail
        # 子表所属模型名
        self.model = model
        # 配置渲染器，取值：hydra
        self.renderer = renderer
        # 预计运行时长（分钟）；0 表示模板不表态，作业不设运行时长上限
        self.runtime_minutes = runtime_minutes
        # 默认 checkpoint 保存间隔步数；-1 表示不保存
        self.save_interval_steps_default = save_interval_steps_default
        # 已解析的训练侧资源池
        self.train_resource = train_resource
        # 训推执行形态，取值：Sync / ColocateAsync / SeparateAsync
        self.trainer_mode = trainer_mode
        # 训练侧框架默认参数层，原始 JSON 对象回显
        self.training_params_json = training_params_json

    def validate(self):
        if self.inference_resource:
            self.inference_resource.validate()
        if self.train_resource:
            self.train_resource.validate()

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

        if self.inference_image is not None:
            result['InferenceImage'] = self.inference_image

        if self.inference_params_json is not None:
            result['InferenceParamsJson'] = self.inference_params_json

        if self.inference_resource is not None:
            result['InferenceResource'] = self.inference_resource.to_map()

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        if self.save_interval_steps_default is not None:
            result['SaveIntervalStepsDefault'] = self.save_interval_steps_default

        if self.train_resource is not None:
            result['TrainResource'] = self.train_resource.to_map()

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.training_params_json is not None:
            result['TrainingParamsJson'] = self.training_params_json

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

        if m.get('InferenceImage') is not None:
            self.inference_image = m.get('InferenceImage')

        if m.get('InferenceParamsJson') is not None:
            self.inference_params_json = m.get('InferenceParamsJson')

        if m.get('InferenceResource') is not None:
            temp_model = main_models.RecipeResourceView()
            self.inference_resource = temp_model.from_map(m.get('InferenceResource'))

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        if m.get('SaveIntervalStepsDefault') is not None:
            self.save_interval_steps_default = m.get('SaveIntervalStepsDefault')

        if m.get('TrainResource') is not None:
            temp_model = main_models.RecipeResourceView()
            self.train_resource = temp_model.from_map(m.get('TrainResource'))

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('TrainingParamsJson') is not None:
            self.training_params_json = m.get('TrainingParamsJson')

        return self

