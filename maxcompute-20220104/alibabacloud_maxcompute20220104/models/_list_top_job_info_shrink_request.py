# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTopJobInfoShrinkRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        job_info_type: str = None,
        project_list_shrink: str = None,
        quota_nickname_list_shrink: str = None,
        region: str = None,
        start_time: int = None,
        tenant_id: str = None,
        top_n: int = None,
        type: str = None,
    ):
        # This parameter is required.
        self.end_time = end_time
        self.job_info_type = job_info_type
        self.project_list_shrink = project_list_shrink
        self.quota_nickname_list_shrink = quota_nickname_list_shrink
        self.region = region
        # This parameter is required.
        self.start_time = start_time
        self.tenant_id = tenant_id
        self.top_n = top_n
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.job_info_type is not None:
            result['jobInfoType'] = self.job_info_type

        if self.project_list_shrink is not None:
            result['projectList'] = self.project_list_shrink

        if self.quota_nickname_list_shrink is not None:
            result['quotaNicknameList'] = self.quota_nickname_list_shrink

        if self.region is not None:
            result['region'] = self.region

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.top_n is not None:
            result['topN'] = self.top_n

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('jobInfoType') is not None:
            self.job_info_type = m.get('jobInfoType')

        if m.get('projectList') is not None:
            self.project_list_shrink = m.get('projectList')

        if m.get('quotaNicknameList') is not None:
            self.quota_nickname_list_shrink = m.get('quotaNicknameList')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('topN') is not None:
            self.top_n = m.get('topN')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

