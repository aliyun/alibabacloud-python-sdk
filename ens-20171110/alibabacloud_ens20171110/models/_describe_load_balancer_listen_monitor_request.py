# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeLoadBalancerListenMonitorRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        load_balancer_id: str = None,
        proto: str = None,
        start_time: str = None,
        vport: str = None,
    ):
        # The end time. Format: yyyy-MM-dd HH:mm:ss.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The instance ID of the load balancer.
        # 
        # This parameter is required.
        self.load_balancer_id = load_balancer_id
        # The network protocol, such as TCP or UDP.
        self.proto = proto
        # The start time. Format: yyyy-MM-dd HH:mm:ss.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The virtual IP (VIP) port of the load balancer instance.
        # 
        # This parameter is required.
        self.vport = vport

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.load_balancer_id is not None:
            result['LoadBalancerId'] = self.load_balancer_id

        if self.proto is not None:
            result['Proto'] = self.proto

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.vport is not None:
            result['VPort'] = self.vport

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('LoadBalancerId') is not None:
            self.load_balancer_id = m.get('LoadBalancerId')

        if m.get('Proto') is not None:
            self.proto = m.get('Proto')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('VPort') is not None:
            self.vport = m.get('VPort')

        return self

