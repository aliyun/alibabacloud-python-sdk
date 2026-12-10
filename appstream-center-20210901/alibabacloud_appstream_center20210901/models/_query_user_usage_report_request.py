# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryUserUsageReportRequest(DaraModel):
    def __init__(
        self,
        app_instance_group_id: str = None,
        biz_region_id: str = None,
        connection_status: str = None,
        end_date: str = None,
        page_number: int = None,
        page_size: int = None,
        product_type: str = None,
        start_date: str = None,
        user_id: str = None,
    ):
        # The ID of the app instance group, which is used to filter data for a specified app instance group. You can call the [ListAppInstanceGroup](~~ListAppInstanceGroup~~) operation to obtain the ID. If you do not specify this parameter, data is not filtered by app instance group. To skip this filter, omit the parameter. An empty string is different from an omitted parameter and is used as a filter value in the query.
        self.app_instance_group_id = app_instance_group_id
        # The ID of the business region, which is used to filter report data. You can call the [ListRegions](~~ListRegions~~) operation to obtain the ID. To skip this filter, omit the parameter. An empty string is different from an omitted parameter and is used as a filter value in the query.
        self.biz_region_id = biz_region_id
        # The filter condition for the user connection status. The value is not case-sensitive. An unrecognized value is equivalent to not filtering by connection status.
        # 
        # Valid values:
        # 
        # - `Connected`: At least one currently connected session exists.
        # - `Disconnected`: The session binding is retained, but no currently connected session exists.
        # - `Unbound`: No session binding exists.
        self.connection_status = connection_status
        # The end time of the statistics. **This parameter is required. You must specify both `StartDate` and `EndDate`**. Format: `yyyy-MM-dd HH:mm:ss`. The time must be in Beijing time (UTC+8). Specify the time in Beijing time without appending `Z` or a time zone offset. The API filters natural day data based on the calendar dates provided and does not perform time zone conversion. The hours, minutes, and seconds are not involved in day-level filtering.
        # 
        # The interval between the start and end times calculated by full months must not exceed 60 months. We recommend that you ensure `EndDate` is not earlier than `StartDate`. The current API does not independently verify the chronological order of the times. A reversed date range may return empty data. Do not rely on parameter errors to identify this situation.
        # 
        # If either time parameter is missing, the format is incorrect, or the range exceeds the limit, `InvalidParameter.StartDate/EndDate` (HTTP status code: 400) is returned.
        self.end_date = end_date
        # The page number to query. We recommend that you explicitly specify a value starting from `1`. If you do not specify this parameter, the service processes the request as the first page, but the response may echo `0`.
        self.page_number = page_number
        # The number of records per page. Default value: `200`. If the value is greater than `1500`, the actual query processes it as `1500`. We recommend that you specify a value from 1 to 1,500. The `PageSize` field in the response returns the echo request value, which does not necessarily mean that this value was adopted or that this exact number of records was returned.
        self.page_size = page_size
        # The product type. **This parameter must be explicitly specified**. The value is not case-sensitive. If this parameter is not provided or an unrecognized type is specified, `InvalidParameter.ProductType` (HTTP status code: 400) is returned.
        # 
        # Valid values:
        # 
        # - `CloudGame`: Cloud gaming.
        # - `CloudApp`: Wuying Cloud App.
        # - `CloudBrowser`: Cloud browser.
        # - `CloudDesktop`: Cloud desktop.
        # - `ImageBuilder`: Image builder.
        # - `ImageValidate`: Image validation.
        # - `AndroidCloud`: Cloud phone.
        # - `GpuRender`: GPU rendering.
        # - `AndroidGpuRender`: Cloud phone GPU rendering.
        # - `WuyingServer`: Enterprise workstation.
        # - `GpuProxy`: GPU remote rendering proxy.
        # - `GpuCache`: GPU remote rendering cache.
        # - `AIAgent`: AI agent service.
        # - `HostedDesktop`: Hosted computer.
        # - `WuyingWorkstation`: Personal container workstation.
        # - `WuyingWorkstationBusiness`: Business container workstation.
        # - `WuyingWorkstationTeam`: Team container workstation.
        # 
        # The query returns only existing statistical records for the current account within the specified product and time range. Specifying a recognized type does not guarantee that report data is available.
        self.product_type = product_type
        # The start time of the statistics. **This parameter is required. You must specify both `StartDate` and `EndDate`**. Format: `yyyy-MM-dd HH:mm:ss`. The time must be in Beijing time (UTC+8). Specify the time in Beijing time without appending `Z` or a time zone offset. The API filters natural day data based on the calendar dates provided and does not perform time zone conversion. The hours, minutes, and seconds are not involved in day-level filtering.
        # 
        # The interval between the start and end times calculated by full months must not exceed 60 months. We recommend that you ensure `EndDate` is not earlier than `StartDate`. The current API does not independently verify the chronological order of the times. A reversed date range may return empty data. Do not rely on parameter errors to identify this situation.
        # 
        # If either time parameter is missing, the format is incorrect, or the range exceeds the limit, `InvalidParameter.StartDate/EndDate` (HTTP status code: 400) is returned.
        self.start_date = start_date
        # The ID of the end user, which is used to precisely filter users. If you do not specify this parameter, data is not filtered by user. To skip this filter, omit the parameter. An empty string is different from an omitted parameter and is used as a filter value in the query.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_instance_group_id is not None:
            result['AppInstanceGroupId'] = self.app_instance_group_id

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppInstanceGroupId') is not None:
            self.app_instance_group_id = m.get('AppInstanceGroupId')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

