# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListRcaTasksRequest(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        incident_uuid: str = None,
        max_results: int = None,
        next_token: str = None,
        task_id: str = None,
        trans_id: str = None,
        workspace: str = None,
    ):
        # alertRuleId
        self.alert_rule_id = alert_rule_id
        # incidentUuid
        self.incident_uuid = incident_uuid
        # The maximum number of nodes to return per page when paging is used in a paged query. Default value: 20.
        self.max_results = max_results
        # The paging cursor used for a paged query by event or alert. You can omit this parameter for the first query. To query the next page, pass the nextToken value from the previous response.
        self.next_token = next_token
        # taskId
        self.task_id = task_id
        # transId
        self.trans_id = trans_id
        # The name of the workspace to which the tasks to query belong.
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

        if self.incident_uuid is not None:
            result['incidentUuid'] = self.incident_uuid

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.trans_id is not None:
            result['transId'] = self.trans_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('incidentUuid') is not None:
            self.incident_uuid = m.get('incidentUuid')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('transId') is not None:
            self.trans_id = m.get('transId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

