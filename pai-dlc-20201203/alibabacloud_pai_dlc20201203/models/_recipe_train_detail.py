# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeTrainDetail(DaraModel):
    def __init__(
        self,
        command: str = None,
        envs: Dict[str, str] = None,
        image: str = None,
        inference_image: str = None,
        inference_params_json: Dict[str, Any] = None,
        inference_resource: main_models.RecipeResource = None,
        inference_resource_id: int = None,
        is_default_detail: bool = None,
        model: str = None,
        renderer: str = None,
        runtime_minutes: int = None,
        save_interval_steps_default: int = None,
        train_resource: main_models.RecipeResource = None,
        train_resource_id: int = None,
        trainer_mode: str = None,
        training_params_json: Dict[str, Any] = None,
    ):
        # 训练启动命令（argv 形态）。选填：留空表示模板不表态，建作业时由 TrainingConfig 的 pai.entrypoint 或 TrainingParamsJson 里的字符串型 pai.entrypoint（模块形态）供给，全都缺则建作业返回 400 configuration.pai.entrypoint: nonempty argv required。填写时它是作业的 pai.entrypoint 来源，但参数层的字符串型 pai.entrypoint 优先（模块形态），此时 Command 存而不生效——模块形态的模板应当留空而不是填一个永远不执行的占位命令
        self.command = command
        # 模板环境变量，map<string,string>；建作业时与请求的 Envs 按 key 合并，同名以请求为准。禁止放入凭据；以 _PAI_PRIVATE_ENV_ 开头的名字会被拒。缺省与传空对象均表示模板不设环境变量；平台占用的名字（如 HF_HOME、TMPDIR、RLS_ 前缀）不在创建时拦，但会在建作业时被拒
        self.envs = envs
        # 训练镜像。选填：留空表示模板不表态，建作业时由 JobSpecs[].Image 供给，两者都缺则建作业返回 400 JobSpecs.Image: must not be blank。填写时必须固定到 sha256 摘要（name@sha256:<64 位十六进制>）或显式 tag（name:tag）；裸镜像名（隐式 :latest）会被拒绝
        self.image = image
        # 推理侧（rollout）镜像，出现时必须固定到 sha256 摘要（name@sha256:<64 位十六进制>）或显式 tag（name:tag）；仅 TrainerMode=DisaggregateAsync 时消费（构建 rollout 池），其余形态下存而不生效
        self.inference_image = inference_image
        # 推理侧框架默认参数层，原始 JSON 对象；在所有 Train 模式下恒参与合并（rollout 池本身仍只在 DisaggregateAsync 下构建），同名键压过 TrainingParamsJson（与请求侧 TrainingConfig < RolloutConfig 的优先级一致），其余形态下存而不生效
        self.inference_params_json = inference_params_json
        # 推理侧内联资源池；与 InferenceResourceId 二选一，必须为 inference 类型，仅 TrainerMode=SeparateAsync 时消费。规格形状与训练侧一致（Specs 的 pod_count 为 rollout 副本数），不得携带 quota_id，配额由 CreateRLJob.ResourceId 供给；引用既有池时须满足来源 Recipe 的工作空间范围和读取权限。
        self.inference_resource = inference_resource
        # 引用既有推理侧资源池行 ID；与 InferenceResource 二选一，仅 TrainerMode=SeparateAsync 时消费，不存在返回 Recipe.InvalidParameter（400），原有资源类型校验保持。该行须从当前租户及工作空间的来源 Recipe 或公共官方来源 Recipe 到达，同时通过本次 paidlc:CreateRecipe 与来源 paidlc:GetRecipe 鉴权；同一行的任一可读来源即可，无需 SourceRecipeId。
        self.inference_resource_id = inference_resource_id
        # 仅平台调用方可置 true，且仍须通过本次 WorkspaceId 的 RAM 鉴权。custom 发布的默认限其工作空间；官方 preset 发布的默认不绑定用户空间，作为公共官方回退。继承先查当前空间默认，再回退公共官方默认。false 为普通明细，不参加默认继承，但通过来源 Recipe 的读取鉴权后仍可按 ID 引用；其他空空间明细不会自动公开。
        self.is_default_detail = is_default_detail
        # 子表所属模型名；留空则继承主行 Model
        self.model = model
        # 配置渲染器，取值：hydra；一期仅实现 hydra，留空即默认
        self.renderer = renderer
        # 预计运行时长（分钟），须 >= 0；0 与缺省均表示模板不表态，作业不设运行时长上限（无平台默认值）
        self.runtime_minutes = runtime_minutes
        # 默认 checkpoint 保存间隔步数，须 >= -1；-1 表示不保存
        self.save_interval_steps_default = save_interval_steps_default
        # 训练侧内联资源池；与 TrainResourceId 二选一，内联资源必须为 train 类型。引用既有池时须满足来源 Recipe 的工作空间范围和读取权限。
        self.train_resource = train_resource
        # 引用既有训练侧资源池行 ID；与 TrainResource 二选一，不存在返回 Recipe.InvalidParameter（400），原有资源类型校验保持。该行须从当前租户及工作空间的来源 Recipe 或公共官方来源 Recipe 到达，同时通过本次 paidlc:CreateRecipe 与来源 paidlc:GetRecipe 鉴权；同一行的任一可读来源即可，无需 SourceRecipeId。
        self.train_resource_id = train_resource_id
        # 训推执行形态，取值：ColocateSync / DisaggregateAsync（旧拼写 Sync、ColocateAsync 归一为 ColocateSync，SeparateAsync 归一为 DisaggregateAsync）；DisaggregateAsync 的 rollout 侧由 InferenceImage + InferenceResource 供给，创建模板时不强制填写，缺失会在建作业时按可行动性归因到 RecipeId 或 JobSpecs。由调用方给定，平台不覆盖
        self.trainer_mode = trainer_mode
        # 训练侧框架默认参数层，原始 JSON 对象；作为默认值层，创建时不做保留键校验，出现时必须是合法 JSON 对象。不含路径与实验名时，建作业的请求需自带这些键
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

        if self.inference_resource_id is not None:
            result['InferenceResourceId'] = self.inference_resource_id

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

        if self.train_resource_id is not None:
            result['TrainResourceId'] = self.train_resource_id

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.training_params_json is not None:
            result['TrainingParamsJson'] = self.training_params_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('Envs') is not None:
            self.envs = m.get('Envs')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('InferenceImage') is not None:
            self.inference_image = m.get('InferenceImage')

        if m.get('InferenceParamsJson') is not None:
            self.inference_params_json = m.get('InferenceParamsJson')

        if m.get('InferenceResource') is not None:
            temp_model = main_models.RecipeResource()
            self.inference_resource = temp_model.from_map(m.get('InferenceResource'))

        if m.get('InferenceResourceId') is not None:
            self.inference_resource_id = m.get('InferenceResourceId')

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
            temp_model = main_models.RecipeResource()
            self.train_resource = temp_model.from_map(m.get('TrainResource'))

        if m.get('TrainResourceId') is not None:
            self.train_resource_id = m.get('TrainResourceId')

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('TrainingParamsJson') is not None:
            self.training_params_json = m.get('TrainingParamsJson')

        return self

