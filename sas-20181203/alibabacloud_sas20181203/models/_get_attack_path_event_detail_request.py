# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAttackPathEventDetailRequest(DaraModel):
    def __init__(
        self,
        event_id: int = None,
        event_source: str = None,
        lang: str = None,
        resource_directory_account_id: int = None,
    ):
        # The event ID.
        # > You can call the [ListAttackPathEvent](~~ListAttackPathEvent~~) operation to query the event ID.
        # > Note: This parameter is actually required. If it is not provided, the API returns InvalidParam (HTTP 400) with the error message "The parameter EventId should not be null".
        self.event_id = event_id
        # The data source. Default value: **default**. Valid values:
        # - **caasm**: Attack surface.
        # - **default**: Attack path.
        self.event_source = event_source
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.event_source is not None:
            result['EventSource'] = self.event_source

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('EventSource') is not None:
            self.event_source = m.get('EventSource')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

