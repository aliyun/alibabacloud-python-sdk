# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeAlertsWithEventRequest(DaraModel):
    def __init__(
        self,
        alert_name: str = None,
        alert_title: str = None,
        alert_type: str = None,
        asset_id: str = None,
        asset_name: str = None,
        current_page: int = None,
        end_time: int = None,
        entity_id: str = None,
        entity_name: str = None,
        group_by: str = None,
        group_by_value: str = None,
        incident_uuid: str = None,
        is_defend: str = None,
        level: List[str] = None,
        page_size: int = None,
        region_id: str = None,
        role_for: int = None,
        role_type: int = None,
        source: str = None,
        start_time: int = None,
        sub_user_id: int = None,
    ):
        # The alert name.
        self.alert_name = alert_name
        # The alert title.
        self.alert_title = alert_title
        # The alert type.
        self.alert_type = alert_type
        # The asset ID.
        self.asset_id = asset_id
        # The asset name.
        self.asset_name = asset_name
        # The page number of the current page. The value must be greater than or equal to 1.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The end time of the query. Unit: milliseconds.
        self.end_time = end_time
        # The entity ID.
        self.entity_id = entity_id
        # The entity name.
        self.entity_name = entity_name
        # The aggregation drill-down dimension. Valid values: ALERT_NAME and ALERT_TYPE. This parameter is used together with GroupByValue.
        self.group_by = group_by
        # The original grouping key returned by DescribeAlertsGroup. The name can contain up to 300 characters, and the type can contain up to 100 characters. Exact match is performed based on the original field.
        self.group_by_value = group_by_value
        # The incident ID.
        self.incident_uuid = incident_uuid
        # Specifies whether the threat is blocked. Valid values:
        # 
        # - 0: Detected.
        # - 1: Blocked.
        self.is_defend = is_defend
        # The threat level. The value is formatted as a JSON array. Valid values:
        # - serious: High risk.
        # - suspicious: Medium risk.
        # - remind: Low risk.
        self.level = level
        # The number of entries per page. Maximum value: 100.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The region where the data management center of Threat Analysis is deployed. You must select the region of the management center based on the region where your assets are deployed. Valid values:
        # - cn-hangzhou: Assets are located in the Chinese mainland and Hong Kong (China).
        # - ap-southeast-1: Assets are located outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the member accounts in the resource folder.
        self.role_for = role_for
        # The view type. Valid values:
        # 
        # - 0: The view of the current Alibaba Cloud account.
        # - 1: The view of all accounts in the enterprise.
        self.role_type = role_type
        # The data source of the alert.
        self.source = source
        # The start time of the query. Unit: milliseconds.
        self.start_time = start_time
        # The ID of the linked account associated with the alert.
        self.sub_user_id = sub_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_name is not None:
            result['AlertName'] = self.alert_name

        if self.alert_title is not None:
            result['AlertTitle'] = self.alert_title

        if self.alert_type is not None:
            result['AlertType'] = self.alert_type

        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.asset_name is not None:
            result['AssetName'] = self.asset_name

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.entity_name is not None:
            result['EntityName'] = self.entity_name

        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.group_by_value is not None:
            result['GroupByValue'] = self.group_by_value

        if self.incident_uuid is not None:
            result['IncidentUuid'] = self.incident_uuid

        if self.is_defend is not None:
            result['IsDefend'] = self.is_defend

        if self.level is not None:
            result['Level'] = self.level

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.source is not None:
            result['Source'] = self.source

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.sub_user_id is not None:
            result['SubUserId'] = self.sub_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertName') is not None:
            self.alert_name = m.get('AlertName')

        if m.get('AlertTitle') is not None:
            self.alert_title = m.get('AlertTitle')

        if m.get('AlertType') is not None:
            self.alert_type = m.get('AlertType')

        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('AssetName') is not None:
            self.asset_name = m.get('AssetName')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('EntityName') is not None:
            self.entity_name = m.get('EntityName')

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('GroupByValue') is not None:
            self.group_by_value = m.get('GroupByValue')

        if m.get('IncidentUuid') is not None:
            self.incident_uuid = m.get('IncidentUuid')

        if m.get('IsDefend') is not None:
            self.is_defend = m.get('IsDefend')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('SubUserId') is not None:
            self.sub_user_id = m.get('SubUserId')

        return self

