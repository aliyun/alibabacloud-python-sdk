# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReRunTaskFlowInstanceRequest(DaraModel):
    def __init__(
        self,
        dag_id: int = None,
        dag_instance_id: int = None,
        dag_version: str = None,
        tid: int = None,
    ):
        # The task flow ID. You can obtain this parameter by calling the [ListTaskFlow](https://help.aliyun.com/document_detail/424565.html) or [ListLhTaskFlowAndScenario](https://help.aliyun.com/document_detail/426672.html) operation.
        # 
        # This parameter is required.
        self.dag_id = dag_id
        # The ID of the task flow execution record. You can obtain this parameter by calling the [ListTaskFlowInstance](https://help.aliyun.com/document_detail/424689.html) operation.
        # 
        # This parameter is required.
        self.dag_instance_id = dag_instance_id
        # The task flow version number. You can obtain this parameter by calling the [ListDAGVersions](https://help.aliyun.com/document_detail/465989.html) operation.
        self.dag_version = dag_version
        # The tenant ID.
        # > You can move the pointer over the profile picture in the upper-right corner and view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dag_id is not None:
            result['DagId'] = self.dag_id

        if self.dag_instance_id is not None:
            result['DagInstanceId'] = self.dag_instance_id

        if self.dag_version is not None:
            result['DagVersion'] = self.dag_version

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DagId') is not None:
            self.dag_id = m.get('DagId')

        if m.get('DagInstanceId') is not None:
            self.dag_instance_id = m.get('DagInstanceId')

        if m.get('DagVersion') is not None:
            self.dag_version = m.get('DagVersion')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

