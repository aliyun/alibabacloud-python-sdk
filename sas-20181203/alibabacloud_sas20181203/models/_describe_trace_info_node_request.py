# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeTraceInfoNodeRequest(DaraModel):
    def __init__(
        self,
        event_name: str = None,
        from_: str = None,
        incident_time: int = None,
        lang: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        type: str = None,
        uuid: str = None,
        vertex_id: str = None,
    ):
        # The name of the event.
        # 
        # > For more information about how to obtain this parameter, see [DescribeSuspEvents](~~DescribeSuspEvents~~).
        self.event_name = event_name
        # The identifier of the request source. Set the value to sas.
        # 
        # This parameter is required.
        self.from_ = from_
        # The time when the event was first detected. The value is a UNIX timestamp. Unit: milliseconds.
        self.incident_time = incident_time
        # Specifies the language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The ID of the member account (Alibaba Cloud account) in the resource directory.
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address of the request. You do not need to specify this parameter. The system automatically obtains the value.
        self.source_ip = source_ip
        # The vertex type. You can obtain the value by calling the [DescribeTraceInfoDetail](~~DescribeTraceInfoDetail~~) operation. Valid values include **SAS_ASSET**: server asset. In this case, VertexId is the UUID of the server, which can be obtained by calling the DescribeCloudCenterInstances operation. If no security events exist in the account, you can obtain VertexId by calling the DescribeCloudCenterInstances operation.
        # 
        # This parameter is required.
        self.type = type
        # The UUID of the server to query. You can obtain the value by calling the [DescribeSuspEvents](~~DescribeSuspEvents~~) operation.
        # 
        # This parameter is required.
        self.uuid = uuid
        # The vertex ID.
        # 
        # If Type is set to SAS_ASSET, specify the UUID of the server and ensure that it is consistent with the Uuid parameter.
        # 
        # This parameter is required.
        self.vertex_id = vertex_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.from_ is not None:
            result['From'] = self.from_

        if self.incident_time is not None:
            result['IncidentTime'] = self.incident_time

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.type is not None:
            result['Type'] = self.type

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vertex_id is not None:
            result['VertexId'] = self.vertex_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('IncidentTime') is not None:
            self.incident_time = m.get('IncidentTime')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('VertexId') is not None:
            self.vertex_id = m.get('VertexId')

        return self

