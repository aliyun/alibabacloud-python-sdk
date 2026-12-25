# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class ListAlertEventsResponseBody(DaraModel):
    def __init__(
        self,
        alert_events: List[main_models.ListAlertEventsResponseBodyAlertEvents] = None,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The information about the alert events.
        self.alert_events = alert_events
        # The status code. A status code of 200 indicates that the request was successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The page number of the gateway list.
        self.page_number = page_number
        # The number of entries per page in the gateway list.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the call was successful.
        # - true: The call was successful.
        # - false: The call failed.
        self.success = success
        # The total number of alert events.
        self.total_count = total_count

    def validate(self):
        if self.alert_events:
            for v1 in self.alert_events:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AlertEvents'] = []
        if self.alert_events is not None:
            for k1 in self.alert_events:
                result['AlertEvents'].append(k1.to_map() if k1 else None)

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.alert_events = []
        if m.get('AlertEvents') is not None:
            for k1 in m.get('AlertEvents'):
                temp_model = main_models.ListAlertEventsResponseBodyAlertEvents()
                self.alert_events.append(temp_model.from_map(k1))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAlertEventsResponseBodyAlertEvents(DaraModel):
    def __init__(
        self,
        account_id: int = None,
        display: bool = None,
        first_trigger_timestamp: int = None,
        gateway_id: str = None,
        gateway_status: str = None,
        last_trigger_timestamp: int = None,
        level: str = None,
        region_id: str = None,
        share_index_id: str = None,
        share_status: str = None,
        status: str = None,
        storage_bundle_id: str = None,
        type: str = None,
    ):
        # **[Deprecated]**
        self.account_id = account_id
        # **[Deprecated]**
        self.display = display
        # The time when the alert was first triggered.
        self.first_trigger_timestamp = first_trigger_timestamp
        # The gateway ID.
        self.gateway_id = gateway_id
        # **[Deprecated]**
        self.gateway_status = gateway_status
        # The time when the alert was last triggered.
        self.last_trigger_timestamp = last_trigger_timestamp
        # The alert level. Valid value: warn.
        self.level = level
        # The region ID of the gateway.
        self.region_id = region_id
        # The share index ID.
        self.share_index_id = share_index_id
        # **[Deprecated]**
        self.share_status = share_status
        # The status of the alert event. Valid values:
        # - alerting: The alert is active.
        # - restored: Restored to normal.
        # - gatewayDeleted: The gateway is deleted.
        # - shareDeleted: The share is deleted.
        self.status = status
        # The gateway cluster ID.
        self.storage_bundle_id = storage_bundle_id
        # The alerting type. Valid values:
        # - throttling: Throttling.
        # - uploadQueueFull: The upload queue is full.
        # - lowMetaSpace: Insufficient metadata space.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['AccountId'] = self.account_id

        if self.display is not None:
            result['Display'] = self.display

        if self.first_trigger_timestamp is not None:
            result['FirstTriggerTimestamp'] = self.first_trigger_timestamp

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_status is not None:
            result['GatewayStatus'] = self.gateway_status

        if self.last_trigger_timestamp is not None:
            result['LastTriggerTimestamp'] = self.last_trigger_timestamp

        if self.level is not None:
            result['Level'] = self.level

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.share_index_id is not None:
            result['ShareIndexId'] = self.share_index_id

        if self.share_status is not None:
            result['ShareStatus'] = self.share_status

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountId') is not None:
            self.account_id = m.get('AccountId')

        if m.get('Display') is not None:
            self.display = m.get('Display')

        if m.get('FirstTriggerTimestamp') is not None:
            self.first_trigger_timestamp = m.get('FirstTriggerTimestamp')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayStatus') is not None:
            self.gateway_status = m.get('GatewayStatus')

        if m.get('LastTriggerTimestamp') is not None:
            self.last_trigger_timestamp = m.get('LastTriggerTimestamp')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ShareIndexId') is not None:
            self.share_index_id = m.get('ShareIndexId')

        if m.get('ShareStatus') is not None:
            self.share_status = m.get('ShareStatus')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

