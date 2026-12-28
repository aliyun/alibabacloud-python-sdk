# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGraph4InvestigationOnlineRequest(DaraModel):
    def __init__(
        self,
        anomaly_id: str = None,
        anomaly_uuid: str = None,
        lang: str = None,
        namespace: str = None,
        resource_directory_account_id: int = None,
        vertex_id: str = None,
    ):
        # The ID of the alert event. You can call the [DescribeSuspEvents](~~DescribeSuspEvents~~) operation to obtain the alert event ID. The value path is data.SuspEvents[index].UniqueInfo.
        # 
        # This parameter is required. If this parameter is not specified, the API returns error code -101.
        self.anomaly_id = anomaly_id
        # The UUID of the asset associated with the alert event. You can call the [DescribeSuspEvents](~~DescribeSuspEvents~~) operation to obtain the asset UUID. The value path is data.SuspEvents[index].Uuid.
        # 
        # This parameter is required. If this parameter is not specified, the API returns error code -101.
        self.anomaly_uuid = anomaly_uuid
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The namespace of the graph. Set the value to hundun_dc_online.
        # 
        # This parameter is required.
        self.namespace = namespace
        # The ID of the member accounts in the resource folder (Alibaba Cloud accounts).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the vertex. You do not need to specify this parameter.
        self.vertex_id = vertex_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anomaly_id is not None:
            result['AnomalyId'] = self.anomaly_id

        if self.anomaly_uuid is not None:
            result['AnomalyUuid'] = self.anomaly_uuid

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vertex_id is not None:
            result['VertexId'] = self.vertex_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnomalyId') is not None:
            self.anomaly_id = m.get('AnomalyId')

        if m.get('AnomalyUuid') is not None:
            self.anomaly_uuid = m.get('AnomalyUuid')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('VertexId') is not None:
            self.vertex_id = m.get('VertexId')

        return self

