# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FetchCallRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        call_id: str = None,
        client_token: str = None,
        connection_id: str = None,
        hold_connection_id: str = None,
        instance_id: str = None,
        job_id: str = None,
    ):
        # The name of the agent account, which is the logon name of the agent.
        # 
        # This parameter is required.
        self.account_name = account_name
        # The acid in the WebSocket after an inbound call.
        self.call_id = call_id
        # The unique ID of the client request. This parameter is used to ensure idempotence. You can generate the ID by using a UUID.
        self.client_token = client_token
        # The connection ID in the WebSocket after an inbound call.
        self.connection_id = connection_id
        # The hold connection ID in the WebSocket after an inbound call. This parameter is required only for a two-step transfer.
        self.hold_connection_id = hold_connection_id
        # The ID of the Artificial Intelligence Cloud Call Service (AICCS) instance. You can view the instance ID in the AICCS console.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The job ID in the WebSocket after an inbound call.
        self.job_id = job_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.connection_id is not None:
            result['ConnectionId'] = self.connection_id

        if self.hold_connection_id is not None:
            result['HoldConnectionId'] = self.hold_connection_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.job_id is not None:
            result['JobId'] = self.job_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConnectionId') is not None:
            self.connection_id = m.get('ConnectionId')

        if m.get('HoldConnectionId') is not None:
            self.hold_connection_id = m.get('HoldConnectionId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        return self

