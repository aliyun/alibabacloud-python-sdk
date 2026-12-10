# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateManagedCollectorResponseBody(DaraModel):
    def __init__(
        self,
        collector_id: str = None,
        request_id: str = None,
        revision: int = None,
        status: str = None,
        validation: main_models.UpdateManagedCollectorResponseBodyValidation = None,
    ):
        # 托管 Collector 实例标识。创建接口返回该值；查询、修改和删除时使用同一实例标识。
        self.collector_id = collector_id
        # 本次请求的唯一标识，用于定位服务端请求和排查问题。
        self.request_id = request_id
        # 实例修订号，表示管控已受理的实例变更修订。修改时将查询得到的当前值传入 expectedVersion。
        self.revision = revision
        # 实例状态：Creating（创建中）、Running（运行中）、Updating（更新中）、Failed（失败）、Deleting（删除中）、Deleted（已删除）。操作受理后的状态不代表异步部署或清理已经完成。
        self.status = status
        # 管控预检结果；仅 dryRun 请求返回，不启动 Collector。
        self.validation = validation

    def validate(self):
        if self.validation:
            self.validation.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.collector_id is not None:
            result['collectorId'] = self.collector_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.revision is not None:
            result['revision'] = self.revision

        if self.status is not None:
            result['status'] = self.status

        if self.validation is not None:
            result['validation'] = self.validation.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('collectorId') is not None:
            self.collector_id = m.get('collectorId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('validation') is not None:
            temp_model = main_models.UpdateManagedCollectorResponseBodyValidation()
            self.validation = temp_model.from_map(m.get('validation'))

        return self

class UpdateManagedCollectorResponseBodyValidation(DaraModel):
    def __init__(
        self,
        listeners_change: bool = None,
        pod_replacement: bool = None,
        valid: bool = None,
    ):
        # 本次变更是否涉及私网接收协议的监听调整。true 表示需要调整，false 表示不需要。
        self.listeners_change = listeners_change
        # 本次变更是否涉及工作负载替换。true 表示需要替换，false 表示不需要。
        self.pod_replacement = pod_replacement
        # 本次管控预检是否通过。true 表示通过；预检不启动 Collector，也不替代目标开源版本运行后的配置兼容性验证。
        self.valid = valid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.listeners_change is not None:
            result['listenersChange'] = self.listeners_change

        if self.pod_replacement is not None:
            result['podReplacement'] = self.pod_replacement

        if self.valid is not None:
            result['valid'] = self.valid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('listenersChange') is not None:
            self.listeners_change = m.get('listenersChange')

        if m.get('podReplacement') is not None:
            self.pod_replacement = m.get('podReplacement')

        if m.get('valid') is not None:
            self.valid = m.get('valid')

        return self

