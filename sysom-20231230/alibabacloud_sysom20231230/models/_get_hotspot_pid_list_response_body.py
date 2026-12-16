# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sysom20231230 import models as main_models
from darabonba.model import DaraModel

class GetHotspotPidListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetHotspotPidListResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The error code.
        self.code = code
        # The returned data.
        self.data = data
        # The returned message.
        self.message = message
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetHotspotPidListResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetHotspotPidListResponseBodyData(DaraModel):
    def __init__(
        self,
        cgroup: str = None,
        columns: List[str] = None,
        pod_scope: str = None,
        table: str = None,
        values: List[List[str]] = None,
    ):
        # The name of the pod to query.
        self.cgroup = cgroup
        # The list of column names.
        self.columns = columns
        # The scope of the pod query.
        self.pod_scope = pod_scope
        # The name of the table to query.
        self.table = table
        # The list of process information.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cgroup is not None:
            result['cgroup'] = self.cgroup

        if self.columns is not None:
            result['columns'] = self.columns

        if self.pod_scope is not None:
            result['podScope'] = self.pod_scope

        if self.table is not None:
            result['table'] = self.table

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cgroup') is not None:
            self.cgroup = m.get('cgroup')

        if m.get('columns') is not None:
            self.columns = m.get('columns')

        if m.get('podScope') is not None:
            self.pod_scope = m.get('podScope')

        if m.get('table') is not None:
            self.table = m.get('table')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

