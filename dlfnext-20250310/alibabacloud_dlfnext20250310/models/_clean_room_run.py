# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomRun(DaraModel):
    def __init__(
        self,
        analysis_name: str = None,
        assets: List[main_models.CleanRoomRunAsset] = None,
        clean_room_id: str = None,
        content_sha_256: str = None,
        created_at: int = None,
        error_message: str = None,
        finished_at: int = None,
        outputs: List[main_models.CleanRoomRunOutput] = None,
        parameters: Dict[str, str] = None,
        revision: int = None,
        run_id: str = None,
        runner_alias: str = None,
        runtime_type: str = None,
        started_at: int = None,
        status: str = None,
    ):
        # 本次运行所执行的分析名称。
        self.analysis_name = analysis_name
        # 启动运行时冻结的各引用资产版本与 Paimon Snapshot ID，仅 GetCleanRoomRun 返回。
        self.assets = assets
        # 本次运行所属 Clean Room 的 ID。
        self.clean_room_id = clean_room_id
        # 本次运行冻结的分析代码 64 位小写十六进制 SHA-256 校验值。
        self.content_sha_256 = content_sha_256
        # 运行记录提交时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 运行失败时的脱敏错误摘要（最长 2048 个字符），运行未失败时为空。
        self.error_message = error_message
        # 运行进入终态（SUCCEEDED 或 FAILED）的时间，Unix 毫秒时间戳，未结束时为空。
        self.finished_at = finished_at
        # 本次运行产生的输出表状态与交付信息，仅 GetCleanRoomRun 返回。
        self.outputs = outputs
        # 本次运行解析生效的参数键值映射（包含显式传入值及补齐的默认值）。
        self.parameters = parameters
        # 本次运行所执行的已批准分析版本号。
        self.revision = revision
        # 运行唯一标识，由服务端生成，格式为 crr- 加 UUID。
        self.run_id = run_id
        # 发起本次运行的参与方别名。
        self.runner_alias = runner_alias
        # 本次运行使用的计算运行时类型，当前取值：MANAGED_SANDBOX。
        self.runtime_type = runtime_type
        # 运行时开始执行作业的时间，Unix 毫秒时间戳，尚未开始时为空。
        self.started_at = started_at
        # 当前执行状态，取值：PENDING（待调度）、DISPATCHING（派发中）、RUNNING（运行中）、SUCCEEDED（成功）、FAILED（失败）。
        self.status = status

    def validate(self):
        if self.assets:
            for v1 in self.assets:
                 if v1:
                    v1.validate()
        if self.outputs:
            for v1 in self.outputs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_name is not None:
            result['analysisName'] = self.analysis_name

        result['assets'] = []
        if self.assets is not None:
            for k1 in self.assets:
                result['assets'].append(k1.to_map() if k1 else None)

        if self.clean_room_id is not None:
            result['cleanRoomId'] = self.clean_room_id

        if self.content_sha_256 is not None:
            result['contentSha256'] = self.content_sha_256

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.finished_at is not None:
            result['finishedAt'] = self.finished_at

        result['outputs'] = []
        if self.outputs is not None:
            for k1 in self.outputs:
                result['outputs'].append(k1.to_map() if k1 else None)

        if self.parameters is not None:
            result['parameters'] = self.parameters

        if self.revision is not None:
            result['revision'] = self.revision

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.runner_alias is not None:
            result['runnerAlias'] = self.runner_alias

        if self.runtime_type is not None:
            result['runtimeType'] = self.runtime_type

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisName') is not None:
            self.analysis_name = m.get('analysisName')

        self.assets = []
        if m.get('assets') is not None:
            for k1 in m.get('assets'):
                temp_model = main_models.CleanRoomRunAsset()
                self.assets.append(temp_model.from_map(k1))

        if m.get('cleanRoomId') is not None:
            self.clean_room_id = m.get('cleanRoomId')

        if m.get('contentSha256') is not None:
            self.content_sha_256 = m.get('contentSha256')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('finishedAt') is not None:
            self.finished_at = m.get('finishedAt')

        self.outputs = []
        if m.get('outputs') is not None:
            for k1 in m.get('outputs'):
                temp_model = main_models.CleanRoomRunOutput()
                self.outputs.append(temp_model.from_map(k1))

        if m.get('parameters') is not None:
            self.parameters = m.get('parameters')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('runnerAlias') is not None:
            self.runner_alias = m.get('runnerAlias')

        if m.get('runtimeType') is not None:
            self.runtime_type = m.get('runtimeType')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

