# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class StartNisTrafficRankingRequest(DaraModel):
    def __init__(
        self,
        begin_time: int = None,
        direction: str = None,
        end_time: int = None,
        filter: List[main_models.StartNisTrafficRankingRequestFilter] = None,
        group_by: List[str] = None,
        language: str = None,
        max_results: int = None,
        next_token: str = None,
        order_by: str = None,
        region_no: str = None,
        sort: str = None,
        storage_interval: int = None,
        top_n: int = None,
        traffic_analyzer_id: str = None,
        traffic_scenario: str = None,
        tuple_dimension: str = None,
    ):
        # The start timestamp of the query, in milliseconds.
        # 
        # This parameter is required.
        self.begin_time = begin_time
        # The network traffic direction based on Alibaba Cloud resources.
        # 
        # In: inbound traffic to the destination resource.
        # Out: outbound traffic from the destination resource.
        # 
        # - VPC flow log scenario (TrafficScenario = VpcFlowLogAll or VpcFlowLogInternet):
        #   - In: inbound traffic to the ENI.
        #   - Out: outbound traffic from the ENI.
        # 
        # - TR flow log scenario (TrafficScenario = TRFlowLog):
        #   - In: inbound traffic to the transit router.
        #   - Out: outbound traffic from the transit router.
        # 
        # - Internet Shared Bandwidth metric analysis scenario (TrafficScenario = CbwpMetric):
        #   - In: inbound traffic to the EIP.
        #   - Out: outbound traffic from the EIP.
        # 
        # This parameter is required.
        self.direction = direction
        # The end timestamp of the query, in milliseconds.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The filter conditions used to perform focused network traffic analysis.
        self.filter = filter
        # The dimensions based on which traffic is aggregated and sorted.
        self.group_by = group_by
        # The language. Valid values: zh-CN and en-US.
        self.language = language
        # The number of entries per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The token for the next query. If this is the first query or no subsequent query is required, you do not need to specify this parameter. If a subsequent query is required, set this parameter to the NextToken value returned by the previous API call.
        self.next_token = next_token
        # You can rank traffic by the following metrics based on the TrafficScenario parameter:
        # 
        # - TrafficScenario = VpcFlowLogAll or VpcFlowLogInternet (VPC flow log scenario):
        #   - Bytes: bandwidth.
        #   - Packets: number of packets.
        #   - RoundTripTime: TCP RTT.
        # 
        # - TrafficScenario = TRFlowLog (TR flow log scenario):
        #   - Bytes: bandwidth.
        #   - Packets: number of packets.
        #   - PacketsLostNoRoute: packet loss due to missing routing.
        #   - PacketsLostBlackhole: packet loss due to blackhole routing.
        #   - PacketsLostTTLExpired: packet loss due to TTL timeout.
        #   - BytesIncrease: bandwidth increase.
        #   - BytesIncreaseRatio: bandwidth increase ratio.
        # 
        # - TrafficScenario = CbwpMetric (Internet Shared Bandwidth metric analysis scenario):
        #   - Bytes: bandwidth.
        #   - Packets: number of packets.
        # 
        # This parameter is required.
        self.order_by = order_by
        # The region where the resource is deployed.
        # 
        # This parameter is required.
        self.region_no = region_no
        # The sorting order for network traffic analysis. Valid values:
        # - ASC: Ascending order.
        # - DESC: Descending order.
        self.sort = sort
        # The storage bucket precision property.
        # 
        # The storage bucket precision is used to query the specified storage aggregation epoch. It supports high precision (such as 1 minute) or long epoch (such as 1 day). The specific precision is determined by the network traffic analysis sampling interval of high-precision traffic statistics or long-epoch traffic statistics when creating or editing a network traffic analysis analyzer.
        # 
        # - The storage precisions supported by the tuples corresponding to the network traffic analysis analyzer are:
        #   - `1`: Minutes (1 minute).
        #   - `10`: Minutes (10 minutes).
        #   - `60`: Minutes (60 minutes, or 1 hour).
        #   - `1440`: Minutes (1440 minutes, or 1 day).
        # 
        # - The storage bucket precision is active for two typical purposes:
        #   - High-precision traffic statistics: such as 1-minute, 10-minute, or 60-minute aggregation.
        #   - Long-epoch traffic statistics: such as 1440-minute (1-day) aggregation.
        # 
        # - When querying, pass a value to this field to specify the storage aggregation epoch to query. Examples:
        #   - Pass `10`: Query short-epoch data with a 10-minute aggregation granularity.
        #   - Pass `1440`: Query long-epoch data with a 1-day aggregation granularity.
        self.storage_interval = storage_interval
        # The number of entries to return for the traffic sorting query. You can specify a custom number. If this parameter is not specified, all traffic data that meets the specified conditions is sorted and analyzed within the performance support range of network traffic analysis data.
        self.top_n = top_n
        # The ID of the network traffic analysis analyzer.
        # 
        # This parameter is required.
        self.traffic_analyzer_id = traffic_analyzer_id
        # The supported analysis scenarios: 
        # 
        # - All VPC flow log analysis
        # - Public network VPC flow log analysis
        # - All transit router (TR) flow log analysis
        # - Internet Shared Bandwidth metric analysis
        # 
        # This parameter is required.
        self.traffic_scenario = traffic_scenario
        # The traffic storage aggregation dimension.
        # 
        # Based on the TrafficScenario parameter:
        # 
        # - VpcFlowLogAll or VpcFlowLog: required. This parameter is used to specify a specific storage aggregation view, which corresponds to the storage aggregation property configured in the network traffic analysis analyzer.
        # 
        # - TRFlowLog or CbwpMetric: optional. The dimension is automatically adapted based on the storage aggregation property of the network traffic analysis analyzer.
        self.tuple_dimension = tuple_dimension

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

        if self.language is not None:
            result['Language'] = self.language

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.region_no is not None:
            result['RegionNo'] = self.region_no

        if self.sort is not None:
            result['Sort'] = self.sort

        if self.storage_interval is not None:
            result['StorageInterval'] = self.storage_interval

        if self.top_n is not None:
            result['TopN'] = self.top_n

        if self.traffic_analyzer_id is not None:
            result['TrafficAnalyzerId'] = self.traffic_analyzer_id

        if self.traffic_scenario is not None:
            result['TrafficScenario'] = self.traffic_scenario

        if self.tuple_dimension is not None:
            result['TupleDimension'] = self.tuple_dimension

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.StartNisTrafficRankingRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('RegionNo') is not None:
            self.region_no = m.get('RegionNo')

        if m.get('Sort') is not None:
            self.sort = m.get('Sort')

        if m.get('StorageInterval') is not None:
            self.storage_interval = m.get('StorageInterval')

        if m.get('TopN') is not None:
            self.top_n = m.get('TopN')

        if m.get('TrafficAnalyzerId') is not None:
            self.traffic_analyzer_id = m.get('TrafficAnalyzerId')

        if m.get('TrafficScenario') is not None:
            self.traffic_scenario = m.get('TrafficScenario')

        if m.get('TupleDimension') is not None:
            self.tuple_dimension = m.get('TupleDimension')

        return self

class StartNisTrafficRankingRequestFilter(DaraModel):
    def __init__(
        self,
        key: str = None,
        operator: str = None,
        value: List[str] = None,
    ):
        # The supported filter condition label keys based on the TupleDimension and TrafficScenario fields:
        # 
        # - `TrafficScenario = VpcFlowLogAll` / `VpcFlowLogInternet` (VPC flow log scenario):
        # 
        #   - When `TupleDimension` is 1-tuple, the following keys are supported:
        #     - `FlowAction`: The action type executed on the traffic after it matches the corresponding rule or policy. This parameter is required and does not support multiple values.
        #     - `VpcId`: The VPC ID. Supports multiple values.
        #     - `VSwitchId`: The vSwitch ID. Supports multiple values.
        #     - `NetworkInterfaceId`: The elastic network interfaces (ENIs) and network interface controller (NIC) ID. Supports multiple values.
        #     - `EcsId`: The cloud server ECS ID. Supports multiple values.
        #     - `CloudIp`: The cloud IP address. Supports multiple values.
        # 
        #   - When `TupleDimension` is 2-tuple, the following keys are supported:
        #     - `FlowAction`: The action type executed on the traffic after it matches the corresponding rule or policy. This parameter is required and does not support multiple values.
        #     - `VpcId`: The VPC ID. Supports multiple values.
        #     - `VSwitchId`: The vSwitch ID. Supports multiple values.
        #     - `NetworkInterfaceId`: The elastic network interfaces (ENIs) and network interface controller (NIC) ID. Supports multiple values.
        #     - `EcsId`: The cloud server ECS ID. Supports multiple values.
        #     - `SourceIp`: The source IP address. Supports multiple values.
        #     - `DestinationIp`: The destination IP address. Supports multiple values.
        #     - `TrafficPath`: The traffic path. Supports multiple values.
        # 
        #   - When `TupleDimension` is 5-tuple, the following keys are supported:
        #     - `FlowAction`: The action type executed on the traffic after it matches the corresponding rule or policy. This parameter is required and does not support multiple values.
        #     - `VpcId`: The VPC ID. Supports multiple values.
        #     - `VSwitchId`: The vSwitch ID. Supports multiple values.
        #     - `NetworkInterfaceId`: The elastic network interfaces (ENIs) and network interface controller (NIC) ID. Supports multiple values.
        #     - `EcsId`: The cloud server ECS ID. Supports multiple values.
        #     - `SourceIp`: The source IP address.
        #     - `DestinationIp`: The destination IP address.
        #     - `TrafficPath`: The traffic path. Supports multiple values.
        #     - `SourcePort`: The source port. Supports multiple values.
        #     - `DestinationPort`: The destination port. Supports multiple values.
        #     - `Protocol`: The network protocol. Supports multiple values.
        # 
        #   - In the VPC public network scenario (`TrafficScenario = VpcFlowLogInternet`), when filtering by the Internet location, the following keys are additionally supported:
        #     - `ClientCountry`: Filters network traffic analysis scope by country. Supports multiple values.
        #     - `ClientCity`: Filters network traffic analysis scope by city. Supports multiple values.
        #     - `ClientAsn`: Filters network traffic analysis scope by ASN. Supports multiple values.
        #     - `ClientIsp`: Filters network traffic analysis scope by client ISP. Supports multiple values.
        # 
        #   - In VPC scenarios, filtering by traffic metrics is supported for all:
        #     - `MinBytes`: The minimum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MaxBytes`: The maximum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MinRoundTripTime`: The minimum RTT for sorting, in milliseconds. Does not support multiple values.
        #     - `MaxRoundTripTime`: The maximum RTT for sorting, in milliseconds. Does not support multiple values.
        #     - `MinPackages`: The minimum number of packets for sorting. Does not support multiple values.
        #     - `MaxPackages`: The maximum number of packets for sorting. Does not support multiple values.
        # 
        # ---
        # 
        # - `TrafficScenario = TRFlowlog` (TR flow log scenario):
        # 
        #   - When querying 2-tuple or adaptively using 2-tuple, the following keys are supported:
        #     - `TransitRouterAttachmentId`: The forward routing router attachment ID. This parameter is required and does not support multiple values.
        #     - `TransitRouterPairAttachmentId`: The peer forward routing router attachment ID. Supports multiple values.
        #     - `TransitRouterId`: The forward routing router instance ID. Supports multiple values.
        #     - `SourceIp`: The source IP address. Does not support multiple values when Operator is set to like, and supports multiple values when Operator is not set to like.
        #     - `DestinationIp`: The destination IP address. Does not support multiple values when Operator is set to like, and supports multiple values when Operator is not set to like.
        #     - `Dscp`: The differentiated services code point (DSCP). Supports multiple values.
        # 
        #   - When querying 5-tuple or adaptively using 5-tuple, the following keys are additionally supported based on 2-tuple:
        #     - `Protocol`: The network protocol. Supports multiple values.
        #     - `SourcePort`: The source port. Supports multiple values.
        #     - `DestinationPort`: The destination port. Supports multiple values.
        #   - In `non-cross-region TR scenarios`, the following keys are additionally supported:
        #     - `TransitRouterSourceResourceId`: The source network instance ID. Supports multiple values.
        #     - `TransitRouterDestinationResourceId`: The destination network instance ID. Supports multiple values.
        #   - In `VPC connection traffic scenarios`, the following keys are additionally supported:
        #     - `TransitRouterSourceNetworkInterface`: The source forward routing router elastic network interfaces (ENIs) and network interface controller (NIC). Supports multiple values.
        #     - `TransitRouterDestinationNetworkInterface`: The destination forward routing router elastic network interfaces (ENIs) and network interface controller (NIC). Supports multiple values.
        # 
        #   - In TR scenarios, filtering by traffic metrics is supported for all:
        #     - `MinBytes`: The minimum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MaxBytes`: The maximum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MinPackages`: The minimum number of packets for sorting. Does not support multiple values.
        #     - `MaxPackages`: The maximum number of packets for sorting. Does not support multiple values.
        #     - `MinPacketsLostNoRoute`: The minimum number of packets dropped due to no route. Does not support multiple values.
        #     - `MinPacketsLostBlackhole`: The minimum number of packets dropped due to blackhole routing. Does not support multiple values.
        #     - `MinPacketsLostTTLExpired`: The minimum number of packets dropped due to TTL timeout. Does not support multiple values.
        #     - `MaxPacketsLostNoRoute`: The maximum number of packets dropped due to no route. Does not support multiple values.
        #     - `MaxPacketsLostBlackhole`: The maximum number of packets dropped due to blackhole routing. Does not support multiple values.
        #     - `MaxPacketsLostTTLExpired`: The maximum number of packets dropped due to TTL timeout. Does not support multiple values.
        # 
        # ---
        # 
        # - `TrafficScenario = CbwpMetric` (Internet Shared Bandwidth metric analysis scenario):
        # 
        #   - Filter by conditions, the following keys are supported:
        #     - `PublicIpAddress`: The public IP address of the associated EIP. Does not support multiple values when Operator is set to like, and supports multiple values when Operator is not set to like.
        #     - `BindingResourceType`: The resource type of the instance associated with the EIP. Supports multiple values.
        #     - `BindingResourceId`: The resource ID of the instance associated with the EIP. Supports multiple values.
        #     - `CbwpId`: The Internet Shared Bandwidth plan ID. This parameter is required and does not support multiple values.
        #     - `InstanceId`: The EIP ID associated with the Internet Shared Bandwidth plan. Supports multiple values.
        # 
        #   - In CBWP scenarios, filtering by traffic metrics is supported for all:
        #     - `MinBytes`: The minimum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MaxBytes`: The maximum traffic volume for sorting, in bytes. Does not support multiple values.
        #     - `MinPackages`: The minimum number of packets for sorting. Does not support multiple values.
        #     - `MaxPackages`: The maximum number of packets for sorting. Does not support multiple values.
        self.key = key
        # The operator used for character string matching on the specified value based on the key type. Some keys support operators for each branch. Valid values (default value: `in`):
        # 
        # - `in`: Equal to.
        # - `not in`: Not equal to.
        # - `like`: Contains.
        # 
        # Based on the TupleDimension and TrafficScenario fields, the support for `like` is as follows:
        # 
        # - `TrafficScenario = VpcFlowLogAll` / `VpcFlowLogInternet` (VPC flow log scenario):
        #   - When the key is one of the following fields, `like` is supported:
        #     - `CloudIp`
        #     - `SourceIp`
        #     - `DestinationIp`
        # 
        # - `TrafficScenario = TRFlowlog` (TR flow log scenario):
        #   - When the key is one of the following fields, `like` is supported:
        #     - `SourceIp`
        #     - `DestinationIp`
        # 
        # - `TrafficScenario = CbwpMetric` (Internet Shared Bandwidth metric analysis scenario):
        #   - When the key is one of the following fields, `like` is supported:
        #     - `PublicIpAddress`
        # 
        # Except for the preceding fields, other fields only support the `in` and `not in` operators.
        self.operator = operator
        # The value of the filter condition.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

