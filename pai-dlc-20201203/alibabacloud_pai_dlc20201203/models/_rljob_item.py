# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLJobItem(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        display_name: str = None,
        gmt_create_time: str = None,
        gmt_finish_time: str = None,
        gmt_running_time: str = None,
        job_id: str = None,
        job_type: str = None,
        models: List[main_models.RLJobModelConfig] = None,
        reason_code: str = None,
        reason_message: str = None,
        resource_id: str = None,
        settings: main_models.RLJobSettings = None,
        status: str = None,
        sub_status: str = None,
        trainer_mode: str = None,
        user_id: str = None,
        workspace_id: str = None,
    ):
        # 算法
        self.algorithm = algorithm
        # 显示名
        self.display_name = display_name
        # 创建时间（UTC RFC 3339）
        self.gmt_create_time = gmt_create_time
        # 结束时间（UTC RFC 3339）。与 DLC GetJob 一致：优先使用作业结束时间，缺失时使用停止时间；两者均缺失时不返回。排序使用同一取值规则。
        self.gmt_finish_time = gmt_finish_time
        # 开始运行时间（UTC RFC 3339）
        self.gmt_running_time = gmt_running_time
        # RLJob ID（必填，恒返回）
        self.job_id = job_id
        # 作业类型：Train
        self.job_type = job_type
        # 作业关联的模型名称与容器内路径。
        self.models = models
        # 原因码；独立字段，不得从 ReasonMessage 文本解析
        self.reason_code = reason_code
        # 原因描述
        self.reason_message = reason_message
        # 当前作业记录中持久化的作业级资源组/配额 ID，与 DLC GetJob 和 GetRLJob 一致，不是原始请求值。即使执行快照不可读，也从作业记录返回。
        self.resource_id = resource_id
        # 采用已支持的 DLC JobSettings 字段子集。列表仅返回 Settings.Tags 中的当前作业标签；完整配置请使用 GetRLJob。
        self.settings = settings
        # 作业状态；与 DLC ValidJobStatus 同词表：Creating / Queuing / Running / Stopping / Succeeded / Failed / Stopped
        self.status = status
        # 子状态，例如 Evaluating / WritingResults / EarlyStopped / Validating / Deleting / Archived
        self.sub_status = sub_status
        # 作业生效的训练与采样执行模式，ColocateSync 或 DisaggregateAsync。
        self.trainer_mode = trainer_mode
        # 提交作业的用户 ID，与 DLC 的 UserId 含义一致。
        self.user_id = user_id
        # 工作空间 ID
        self.workspace_id = workspace_id

    def validate(self):
        if self.models:
            for v1 in self.models:
                 if v1:
                    v1.validate()
        if self.settings:
            self.settings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_finish_time is not None:
            result['GmtFinishTime'] = self.gmt_finish_time

        if self.gmt_running_time is not None:
            result['GmtRunningTime'] = self.gmt_running_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_type is not None:
            result['JobType'] = self.job_type

        result['Models'] = []
        if self.models is not None:
            for k1 in self.models:
                result['Models'].append(k1.to_map() if k1 else None)

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.reason_message is not None:
            result['ReasonMessage'] = self.reason_message

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.settings is not None:
            result['Settings'] = self.settings.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.sub_status is not None:
            result['SubStatus'] = self.sub_status

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtFinishTime') is not None:
            self.gmt_finish_time = m.get('GmtFinishTime')

        if m.get('GmtRunningTime') is not None:
            self.gmt_running_time = m.get('GmtRunningTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        self.models = []
        if m.get('Models') is not None:
            for k1 in m.get('Models'):
                temp_model = main_models.RLJobModelConfig()
                self.models.append(temp_model.from_map(k1))

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReasonMessage') is not None:
            self.reason_message = m.get('ReasonMessage')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('Settings') is not None:
            temp_model = main_models.RLJobSettings()
            self.settings = temp_model.from_map(m.get('Settings'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubStatus') is not None:
            self.sub_status = m.get('SubStatus')

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

