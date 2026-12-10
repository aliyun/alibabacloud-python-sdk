# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class GetNisNetworkMetricsRequest(DaraModel):
    def __init__(
        self,
        account_ids: List[str] = None,
        begin_time: int = None,
        dimensions: List[main_models.GetNisNetworkMetricsRequestDimensions] = None,
        end_time: int = None,
        metric_name: str = None,
        region_no: str = None,
        resource_type: str = None,
        scan_by: str = None,
        step_minutes: int = None,
        use_cross_account: bool = None,
    ):
        # Explicitly passes the member account IDs.
        self.account_ids = account_ids
        # The start time in **ms**, in the **UNIX** timestamp format. If not specified, the last 1 hour is queried by default. The earliest start time can be 7 days ago.
        self.begin_time = begin_time
        # The metric query parameter set for specific services. For metric descriptions in each scenario, see [GetNisNetworkMetrics](https://help.aliyun.com/document_detail/2833348.html).
        # 
        # This parameter is required.
        self.dimensions = dimensions
        # The end time in **ms**, in the **UNIX** timestamp format. If not specified, the last 1 hour is queried by default. If only BeginTime is specified, the 1 hour after BeginTime is queried. The end time can be at most 24 hours after the start time.
        self.end_time = end_time
        # The metric name. Valid values:
        # 
        # -   bps: bits per second.
        # -   pps: packets per second.
        # -   rtt: the round-trip time (RTT) when a TCP connection is established.
        # -   RetransmitRate: the retransmission rate.
        # -   RatelimitDropPps: the rate of packets dropped due to throttling.
        # -   ActiveSessionCount: the number of concurrent sessions.
        # -   NewSessionPerSecond: the number of new sessions per second.
        # -   BandwidthUtilization: the bandwidth utilization.
        # -   passRate: the inspection pass rate.
        # > If no RTT data is available within the selected time range, it is because the connection is a persistent connection and the initial connection establishment was not triggered during this period.
        # 
        # This parameter is required.
        self.metric_name = metric_name
        # The region ID.
        # 
        # This parameter is required.
        self.region_no = region_no
        # The type of Alibaba Cloud network resource used for traffic forwarding. Valid values:
        # 
        # - AccessInternetIpV4: all Alibaba Cloud public IPv4 addresses.
        # - AccessInternetIpV4Limited: all Alibaba Cloud public IPv4 addresses subject to region-based throttling.
        # - ElasticIP: Elastic IP addresses (EIPs) (IPv4).
        # - PublicIpEcs: static public IP addresses assigned to ECS instances (IPv4).
        # - PublicIpClb: static public IP addresses assigned to CLB instances (IPv4).
        # - NAT: Internet access traffic through SNAT.
        # - TR: traffic flowing through Cloud Enterprise Network (CEN) transit routers.
        # - TRAttachment: traffic flowing through CEN network instances, including intra-region and inter-region connections. Intra-region connections have both inbound and outbound directions, while inter-region connections have only the outbound direction.
        # - VBR: traffic flowing through virtual border routers (VBRs).
        # - GA: traffic flowing through Global Accelerator (GA).
        # - IntranetProbing: internal network quality probing data.
        # - NisInspectionHistoryReportScore: inspection history scores.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The sorting method. Default value: TimestampAscending. Valid values:
        # 
        # - TimestampAscending: sorts in ascending order of time.
        # - TimestampDescending: sorts in descending order of time.
        self.scan_by = scan_by
        # The data aggregation granularity in minutes. If not specified, it is automatically selected based on the query time span: 5 minutes for a query time span of less than 1 hour, 1 hour for a query time span of 1 hour to 5 days, and 1 day for a query time span of more than 5 days.
        self.step_minutes = step_minutes
        # Specifies whether to use the multi-account access mode. This parameter is reserved and not supported.
        self.use_cross_account = use_cross_account

    def validate(self):
        if self.dimensions:
            for v1 in self.dimensions:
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

        result['Dimensions'] = []
        if self.dimensions is not None:
            for k1 in self.dimensions:
                result['Dimensions'].append(k1.to_map() if k1 else None)

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.metric_name is not None:
            result['MetricName'] = self.metric_name

        if self.region_no is not None:
            result['RegionNo'] = self.region_no

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.scan_by is not None:
            result['ScanBy'] = self.scan_by

        if self.step_minutes is not None:
            result['StepMinutes'] = self.step_minutes

        if self.use_cross_account is not None:
            result['UseCrossAccount'] = self.use_cross_account

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountIds') is not None:
            self.account_ids = m.get('AccountIds')

        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        self.dimensions = []
        if m.get('Dimensions') is not None:
            for k1 in m.get('Dimensions'):
                temp_model = main_models.GetNisNetworkMetricsRequestDimensions()
                self.dimensions.append(temp_model.from_map(k1))

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('MetricName') is not None:
            self.metric_name = m.get('MetricName')

        if m.get('RegionNo') is not None:
            self.region_no = m.get('RegionNo')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('ScanBy') is not None:
            self.scan_by = m.get('ScanBy')

        if m.get('StepMinutes') is not None:
            self.step_minutes = m.get('StepMinutes')

        if m.get('UseCrossAccount') is not None:
            self.use_cross_account = m.get('UseCrossAccount')

        return self

class GetNisNetworkMetricsRequestDimensions(DaraModel):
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

