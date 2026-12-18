# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ExecuteDashboardQueriesResponseBody(DaraModel):
    def __init__(
        self,
        executions: List[main_models.ExecuteDashboardQueriesResponseBodyExecutions] = None,
        request_id: str = None,
    ):
        # The list of execution receipts corresponding to each target query.
        self.executions = executions
        # The unique identity of the request. It is used for Tracing Analysis and troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.executions:
            for v1 in self.executions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Executions'] = []
        if self.executions is not None:
            for k1 in self.executions:
                result['Executions'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.executions = []
        if m.get('Executions') is not None:
            for k1 in m.get('Executions'):
                temp_model = main_models.ExecuteDashboardQueriesResponseBodyExecutions()
                self.executions.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ExecuteDashboardQueriesResponseBodyExecutions(DaraModel):
    def __init__(
        self,
        execution_id: str = None,
        query_id: str = None,
        status: str = None,
    ):
        # The query execution ID generated or reused for this submission. It is used to query the progress, read the results, or cancel the execution.
        self.execution_id = execution_id
        # The target logical query ID.
        self.query_id = query_id
        # The status of the submission receipt. Valid values: `QUEUED` (queued for execution) and `REUSED` (reuses an existing successful result, no waiting required).
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execution_id is not None:
            result['ExecutionId'] = self.execution_id

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

