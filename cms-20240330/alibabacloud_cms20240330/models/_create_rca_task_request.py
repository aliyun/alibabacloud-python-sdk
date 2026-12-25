# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRcaTaskRequest(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        digital_employee_name: str = None,
        incident_uuid: str = None,
        rca_region_id: str = None,
        thread_id: str = None,
        trans_id: str = None,
        workspace: str = None,
    ):
        # alertRuleId
        self.alert_rule_id = alert_rule_id
        # The name of the digital employee corresponding to `threadId`.
        # 
        # This parameter is required.
        self.digital_employee_name = digital_employee_name
        # incidentUuid
        self.incident_uuid = incident_uuid
        # The region ID of the root cause analysis task. When initiating analysis by alert, the operation queries alert rules in this region.
        # 
        # This parameter is required.
        self.rca_region_id = rca_region_id
        # The ID of the digital employee conversation. Initiate a digital employee conversation first, and then pass the obtained conversation ID to this operation.
        # 
        # This parameter is required.
        self.thread_id = thread_id
        # transId
        self.trans_id = trans_id
        # The name of the CloudMonitor workspace where the event or alert rule resides.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_id is not None:
            result['alertRuleId'] = self.alert_rule_id

        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.incident_uuid is not None:
            result['incidentUuid'] = self.incident_uuid

        if self.rca_region_id is not None:
            result['rcaRegionId'] = self.rca_region_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.trans_id is not None:
            result['transId'] = self.trans_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('incidentUuid') is not None:
            self.incident_uuid = m.get('incidentUuid')

        if m.get('rcaRegionId') is not None:
            self.rca_region_id = m.get('rcaRegionId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('transId') is not None:
            self.trans_id = m.get('transId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

