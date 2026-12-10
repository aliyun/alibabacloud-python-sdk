# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class GetNisNetworkRankingRequest(DaraModel):
    def __init__(
        self,
        account_ids: List[str] = None,
        begin_time: int = None,
        direction: str = None,
        end_time: int = None,
        filter: List[main_models.GetNisNetworkRankingRequestFilter] = None,
        group_by: str = None,
        order_by: str = None,
        region_no: str = None,
        resource_type: str = None,
        sort: str = None,
        top_n: int = None,
        use_cross_account: bool = None,
    ):
        # The explicitly passed RAM user IDs.
        self.account_ids = account_ids
        # The start timestamp. Unit: **ms**. If this parameter is not specified, the data of the last 1 hour is queried by default.
        self.begin_time = begin_time
        # The traffic direction based on Alibaba Cloud resources. Valid values:
        # 
        # - in: inbound traffic to the resource.
        # - out: outbound traffic from the resource.
        # 
        # >Notice: For cross-region network traffic analysis, only outbound traffic is collected. Therefore, if you specify in, it is processed as out.
        # For intra-region and inter-region performance observability, the source or destination must be specified in the Filter parameter. Therefore, specifying Direction has no effect.
        # 
        # This parameter is required.
        self.direction = direction
        # The end timestamp. Unit: **ms**. If this parameter is not specified, the data of the last 1 hour is queried by default. If only BeginTime is specified, the data of 1 hour after BeginTime is queried.
        self.end_time = end_time
        # The filter conditions for focused network traffic analysis.
        self.filter = filter
        # The dimension for metric ranking. Valid values in different scenarios:
        #  <br>Full flow data ranking analysis:
        # 
        # - Tuple1: 1-tuple. Provides full flow data ranking analysis at the cloud IP address granularity. 
        # - Tuple2: 2-tuple. Provides full flow data ranking analysis at the source and destination IP address granularity. 
        # - Tuple5: 5-tuple. Provides full flow data ranking analysis at the source and destination IP address, port, and protocol granularity.
        # 
        #  Traffic statistics ranking analysis: 
        # 
        # - Protocol: aggregates traffic by protocol type.
        # - SourcePort: aggregates traffic by source port.
        # - DestinationPort: aggregates traffic by destination port.
        # - InstanceId: aggregates traffic by cloud resource ID.
        # - IpPair: aggregates traffic by source and destination IP address pair.
        # - Country: aggregates traffic by client country.
        # - Province: aggregates traffic by client province.
        # - City: aggregates traffic by client city.
        # - ISP: aggregates traffic by client ISP.
        # - ASN: aggregates traffic by client ISP ASN.
        # - CityASN: aggregates traffic by client city and ISP ASN.
        # - RegionPair: aggregates traffic by CEN cross-region access.
        # 
        # Network access performance ranking analysis: 
        # 
        # - CountryIsp: ranks the performance of accessing the Internet from a specified region by country and ISP. 
        # - Province: ranks the performance of accessing domestic provinces from a specified region.
        # - ProvinceIsp: ranks the performance of accessing domestic provinces and ISPs from a specified region.
        # - RegionPair: ranks the cross-region mutual access performance in Alibaba Cloud. 
        # - ZonePair: ranks the mutual access performance between zones in a specified region.
        # 
        # This parameter is required.
        self.group_by = group_by
        # The metric for ranking Internet traffic. The value is case-sensitive. Valid values:
        #   
        # - bps: bits per second.
        # - pps: packets per second.
        # - ByteCount: total number of bytes.
        # - PacketCount: total number of packets.
        # - rtt: the RTT when a TCP connection is established.
        # - RetransmitRate: the retransmission rate.
        # - RatelimitDropPps: the packet drop rate due to throttling.
        # - ActiveSessionCount: the number of concurrent sessions.
        # - NewSessionPerSecond: the number of new sessions per second.
        # 
        # This parameter is required.
        self.order_by = order_by
        # The region of the resource.
        self.region_no = region_no
        # The type of Alibaba Cloud network resource used for traffic forwarding analysis. Valid values:
        # - AccessInternetIpV4: all Alibaba Cloud public IPv4 addresses.
        # - AccessInternetIpV4Limited: all Alibaba Cloud public IPv4 addresses subject to region-based throttling.
        # - ElasticIP: elastic IP addresses (EIPs) (IPv4).
        # - PublicIpEcs: static public IP addresses assigned to ECS instances (IPv4).
        # - PublicIpClb: static public IP addresses assigned to CLB instances (IPv4).
        # - NAT: outbound Internet traffic through SNAT.
        # - TR: traffic flowing through Cloud Enterprise Network (CEN) transit routers.
        # - TRAttachment: traffic flowing through CEN network instances, including intra-region and inter-region connections.
        # - VBR: traffic flowing through virtual border routers (VBRs).
        # - GA: traffic flowing through Global Accelerator (GA).
        # - InternetProbing: Internet probing quality data.
        # - IntranetProbing: internal network probing quality data.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The sort order. Default value: desc. Valid values:
        # 
        # - asc: ascending order.
        # - desc: descending order.
        self.sort = sort
        # The number of top-ranked results to display. Default value: **10**, which indicates that the top 10 results are displayed by default. Maximum value: **100**.
        self.top_n = top_n
        # Specifies whether to use the multi-account access mode. This parameter is reserved and currently not supported.
        self.use_cross_account = use_cross_account

    def validate(self):
        if self.filter:
            for v1 in self.filter:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_ids is not None:
            result['AccountIds'] = self.account_ids

        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        result['Filter'] = []
        if self.filter is not None:
            for k1 in self.filter:
                result['Filter'].append(k1.to_map() if k1 else None)

        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.region_no is not None:
            result['RegionNo'] = self.region_no

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.sort is not None:
            result['Sort'] = self.sort

        if self.top_n is not None:
            result['TopN'] = self.top_n

        if self.use_cross_account is not None:
            result['UseCrossAccount'] = self.use_cross_account

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountIds') is not None:
            self.account_ids = m.get('AccountIds')

        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.GetNisNetworkRankingRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('RegionNo') is not None:
            self.region_no = m.get('RegionNo')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Sort') is not None:
            self.sort = m.get('Sort')

        if m.get('TopN') is not None:
            self.top_n = m.get('TopN')

        if m.get('UseCrossAccount') is not None:
            self.use_cross_account = m.get('UseCrossAccount')

        return self

class GetNisNetworkRankingRequestFilter(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The name of the filter condition.
        self.name = name
        # The value of the filter condition.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

