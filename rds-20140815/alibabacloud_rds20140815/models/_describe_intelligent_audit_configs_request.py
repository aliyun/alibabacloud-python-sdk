# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeIntelligentAuditConfigsRequest(DaraModel):
    def __init__(
        self,
        audit_status: str = None,
        dbinstance_names: str = None,
        max_results: int = None,
        next_token: str = None,
        region_id: str = None,
    ):
        # The configuration status filter for discovery mode. If this parameter is not specified, the server processes it as ACTIVE by default.
        self.audit_status = audit_status
        # The list of instance IDs. Separate multiple IDs with commas. You can specify up to 100 instance IDs. If this parameter is left empty, the system discovers the instances for which SQL analysis is enabled in the current region under the current account.
        self.dbinstance_names = dbinstance_names
        # The maximum number of instances per page in discovery mode. If this parameter is not specified, the server processes it as 100 by default. The maximum value is 500.
        self.max_results = max_results
        # The pagination cursor for discovery mode. Do not specify this parameter in the first request. For subsequent requests, pass the NextToken value returned in the response.
        self.next_token = next_token
        # The region ID. This parameter is required in discovery mode and recommended in specified instance mode.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.dbinstance_names is not None:
            result['DBInstanceNames'] = self.dbinstance_names

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('DBInstanceNames') is not None:
            self.dbinstance_names = m.get('DBInstanceNames')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

