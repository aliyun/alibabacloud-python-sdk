# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WorkspaceGroupMetricTarget(DaraModel):
    def __init__(
        self,
        attempts: int = None,
        configuration_version: int = None,
        error_type: str = None,
        instance_id: str = None,
        last_successful_sample_at: str = None,
        observed_at: str = None,
        phase: str = None,
        region_id: str = None,
        retiring: bool = None,
        updated_at: str = None,
    ):
        # 当前批次实际发送尝试次数。
        self.attempts = attempts
        # 本目标计划对应的通知版本，可能尚未追上最新版本。
        self.configuration_version = configuration_version
        # 安全的错误分类，不返回原始异常或凭证。
        self.error_type = error_type
        # 授权后的 Prometheus 实例 ID。
        self.instance_id = instance_id
        # 完整计划所有批次确认后记录的采样时间，不保证查询已可见。
        self.last_successful_sample_at = last_successful_sample_at
        # UTC ISO 8601 时间；不是重试发送时间。
        self.observed_at = observed_at
        # READY、REPLACING、SENDING、UNKNOWN、BLOCKED、IDLE、RETIRED 或 UNRECOGNIZED；IDLE 不表示最新规则已全部输出。
        self.phase = phase
        # 授权后的 Prometheus 目标地域。
        self.region_id = region_id
        # 是否为已移除目标执行清理。
        self.retiring = retiring
        # UTC ISO 8601 时间。
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attempts is not None:
            result['attempts'] = self.attempts

        if self.configuration_version is not None:
            result['configurationVersion'] = self.configuration_version

        if self.error_type is not None:
            result['errorType'] = self.error_type

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.last_successful_sample_at is not None:
            result['lastSuccessfulSampleAt'] = self.last_successful_sample_at

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.phase is not None:
            result['phase'] = self.phase

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.retiring is not None:
            result['retiring'] = self.retiring

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attempts') is not None:
            self.attempts = m.get('attempts')

        if m.get('configurationVersion') is not None:
            self.configuration_version = m.get('configurationVersion')

        if m.get('errorType') is not None:
            self.error_type = m.get('errorType')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('lastSuccessfulSampleAt') is not None:
            self.last_successful_sample_at = m.get('lastSuccessfulSampleAt')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('retiring') is not None:
            self.retiring = m.get('retiring')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

