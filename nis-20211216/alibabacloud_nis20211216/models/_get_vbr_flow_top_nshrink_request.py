# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVbrFlowTopNShrinkRequest(DaraModel):
    def __init__(
        self,
        account_ids_shrink: str = None,
        attachment_id: str = None,
        begin_time: int = None,
        cen_id: str = None,
        cloud_ip: str = None,
        cloud_port: str = None,
        direction: str = None,
        end_time: int = None,
        group_by: str = None,
        order_by: str = None,
        other_ip: str = None,
        other_port: str = None,
        protocol: str = None,
        region_id: str = None,
        sort: str = None,
        top_n: int = None,
        use_multi_account: bool = None,
        virtual_border_router_id: str = None,
    ):
        # The IDs of the member accounts.
        self.account_ids_shrink = account_ids_shrink
        # The ID of the CEN connection.
        self.attachment_id = attachment_id
        # The start time of the query. The value is a UNIX timestamp in milliseconds. You can query data within a maximum time span of 24 hours.
        # 
        # This parameter is required.
        self.begin_time = begin_time
        # The CEN instance ID.
        self.cen_id = cen_id
        # The cloud IP address.
        self.cloud_ip = cloud_ip
        # The cloud port number.
        # > You only need to configure this parameter when **GroupBy** is set to **CloudPort**.
        self.cloud_port = cloud_port
        # The traffic direction for the current region or IP address. Valid values:
        # - **in**: Traffic from the data center to Alibaba Cloud.
        # - **out**: Traffic from Alibaba Cloud to the data center.
        # 
        # This parameter is required.
        self.direction = direction
        # The end time of the query. The value is a UNIX timestamp in milliseconds. You can query data within a maximum time span of 24 hours.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The dimension for ranking hybrid cloud traffic. This parameter is case-sensitive. Valid values:
        # - **1Tuple**: Queries the ranking by Cloud Enterprise Network (CEN), connection, Virtual Border Router (VBR), and IP address dimensions in hybrid cloud traffic.
        # - **2Tuple**: Queries the ranking by the source and destination IP address dimensions in hybrid cloud traffic.
        # - **5Tuple**: Queries the ranking by the source and destination IP addresses, source and destination ports, and protocol dimensions in hybrid cloud traffic.
        # - **CloudPort**: Queries the ranking by the cloud port dimension in hybrid cloud traffic.
        # - **OtherPort**: Queries the ranking by the data center port dimension in hybrid cloud traffic.
        # - **Protocol**: Queries the ranking by the protocol dimension in hybrid cloud traffic.
        # 
        # This parameter is required.
        self.group_by = group_by
        # The metric used to sort the data. Default value: **Bytes**, which indicates that the data is sorted by traffic volume.
        self.order_by = order_by
        # The data center IP address.
        self.other_ip = other_ip
        # The data center port number.
        # > You only need to configure this parameter when **GroupBy** is set to **OtherPort**.
        self.other_port = other_port
        # The protocol number. Common protocol numbers include: 1 (ICMP), 4 (IP), 6 (TCP), 17 (UDP), and 41 (IPv6).
        # > All protocols are supported. You only need to configure this parameter when **GroupBy** is set to **5Tuple** or **Protocol**.
        self.protocol = protocol
        # The cloud region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The sort order. Valid values:
        # - **desc**: Descending order.
        # - **asc**: Ascending order.
        self.sort = sort
        # The number of top-ranked entries to display. Default value: **10**, which indicates that the top 10 entries are displayed. Maximum value: **100**.
        self.top_n = top_n
        # Specifies whether to use the multi-account management feature. Default value: **false**, which indicates that the feature is not used. 
        # > The multi-account management feature is disabled by default. To use this feature, contact your account manager to apply for permissions.
        self.use_multi_account = use_multi_account
        # The VBR instance ID.
        self.virtual_border_router_id = virtual_border_router_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_ids_shrink is not None:
            result['AccountIds'] = self.account_ids_shrink

        if self.attachment_id is not None:
            result['AttachmentId'] = self.attachment_id

        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.cen_id is not None:
            result['CenId'] = self.cen_id

        if self.cloud_ip is not None:
            result['CloudIp'] = self.cloud_ip

        if self.cloud_port is not None:
            result['CloudPort'] = self.cloud_port

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.other_ip is not None:
            result['OtherIp'] = self.other_ip

        if self.other_port is not None:
            result['OtherPort'] = self.other_port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sort is not None:
            result['Sort'] = self.sort

        if self.top_n is not None:
            result['TopN'] = self.top_n

        if self.use_multi_account is not None:
            result['UseMultiAccount'] = self.use_multi_account

        if self.virtual_border_router_id is not None:
            result['VirtualBorderRouterId'] = self.virtual_border_router_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountIds') is not None:
            self.account_ids_shrink = m.get('AccountIds')

        if m.get('AttachmentId') is not None:
            self.attachment_id = m.get('AttachmentId')

        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('CenId') is not None:
            self.cen_id = m.get('CenId')

        if m.get('CloudIp') is not None:
            self.cloud_ip = m.get('CloudIp')

        if m.get('CloudPort') is not None:
            self.cloud_port = m.get('CloudPort')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('OtherIp') is not None:
            self.other_ip = m.get('OtherIp')

        if m.get('OtherPort') is not None:
            self.other_port = m.get('OtherPort')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Sort') is not None:
            self.sort = m.get('Sort')

        if m.get('TopN') is not None:
            self.top_n = m.get('TopN')

        if m.get('UseMultiAccount') is not None:
            self.use_multi_account = m.get('UseMultiAccount')

        if m.get('VirtualBorderRouterId') is not None:
            self.virtual_border_router_id = m.get('VirtualBorderRouterId')

        return self

