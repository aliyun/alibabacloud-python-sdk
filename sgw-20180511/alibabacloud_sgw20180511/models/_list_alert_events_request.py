# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAlertEventsRequest(DaraModel):
    def __init__(
        self,
        first_trigger_timestamp_end_time: int = None,
        first_trigger_timestamp_start_time: int = None,
        gateway_id: str = None,
        gateway_region_id: str = None,
        page_number: int = None,
        page_size: int = None,
        security_token: str = None,
        share_index_id: str = None,
        status: str = None,
    ):
        # The end timestamp.
        self.first_trigger_timestamp_end_time = first_trigger_timestamp_end_time
        # The start timestamp.
        self.first_trigger_timestamp_start_time = first_trigger_timestamp_start_time
        # The gateway ID.
        self.gateway_id = gateway_id
        # The region ID of the gateway.
        self.gateway_region_id = gateway_region_id
        # The page number of the gateway list.
        self.page_number = page_number
        # The number of entries per page in the gateway list.
        self.page_size = page_size
        self.security_token = security_token
        # The share name.
        self.share_index_id = share_index_id
        # The status of the alert events to list. Valid values:
        # - **alerting**: Lists only active alert events.
        # - Empty: Lists all alert events.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.first_trigger_timestamp_end_time is not None:
            result['FirstTriggerTimestampEndTime'] = self.first_trigger_timestamp_end_time

        if self.first_trigger_timestamp_start_time is not None:
            result['FirstTriggerTimestampStartTime'] = self.first_trigger_timestamp_start_time

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_region_id is not None:
            result['GatewayRegionId'] = self.gateway_region_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.share_index_id is not None:
            result['ShareIndexId'] = self.share_index_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirstTriggerTimestampEndTime') is not None:
            self.first_trigger_timestamp_end_time = m.get('FirstTriggerTimestampEndTime')

        if m.get('FirstTriggerTimestampStartTime') is not None:
            self.first_trigger_timestamp_start_time = m.get('FirstTriggerTimestampStartTime')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayRegionId') is not None:
            self.gateway_region_id = m.get('GatewayRegionId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ShareIndexId') is not None:
            self.share_index_id = m.get('ShareIndexId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

