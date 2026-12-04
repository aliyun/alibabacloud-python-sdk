# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetJobAnalyzeQuotaDistributionRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        project: str = None,
        quota_nickname: str = None,
        region: str = None,
        tenant_id: str = None,
        timestamp: int = None,
    ):
        self.instance_id = instance_id
        self.project = project
        # This parameter is required.
        self.quota_nickname = quota_nickname
        self.region = region
        self.tenant_id = tenant_id
        # This parameter is required.
        self.timestamp = timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.project is not None:
            result['project'] = self.project

        if self.quota_nickname is not None:
            result['quotaNickname'] = self.quota_nickname

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.timestamp is not None:
            result['timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('quotaNickname') is not None:
            self.quota_nickname = m.get('quotaNickname')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')

        return self

