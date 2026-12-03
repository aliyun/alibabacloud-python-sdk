# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetMmsNetworkBandwidthResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetMmsNetworkBandwidthResponseBodyData = None,
        request_id: str = None,
    ):
        # The NetworkLink bandwidth query results.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetMmsNetworkBandwidthResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetMmsNetworkBandwidthResponseBodyData(DaraModel):
    def __init__(
        self,
        detail: List[main_models.GetMmsNetworkBandwidthResponseBodyDataDetail] = None,
        in_avg: str = None,
        max_bandwidth: float = None,
        networklink: str = None,
        out_avg: str = None,
    ):
        # The per-minute inbound and outbound bandwidth details.
        self.detail = detail
        # The average inbound bandwidth within the query range, in bit/s.
        self.in_avg = in_avg
        # The effective maximum bandwidth of the NetworkLink, in bit/s. This field may not be returned when the upstream maximum bandwidth query is unavailable.
        self.max_bandwidth = max_bandwidth
        # The queried NetworkLink.
        self.networklink = networklink
        # The average outbound bandwidth within the query range, in bit/s.
        self.out_avg = out_avg

    def validate(self):
        if self.detail:
            for v1 in self.detail:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['detail'] = []
        if self.detail is not None:
            for k1 in self.detail:
                result['detail'].append(k1.to_map() if k1 else None)

        if self.in_avg is not None:
            result['inAvg'] = self.in_avg

        if self.max_bandwidth is not None:
            result['maxBandwidth'] = self.max_bandwidth

        if self.networklink is not None:
            result['networklink'] = self.networklink

        if self.out_avg is not None:
            result['outAvg'] = self.out_avg

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.detail = []
        if m.get('detail') is not None:
            for k1 in m.get('detail'):
                temp_model = main_models.GetMmsNetworkBandwidthResponseBodyDataDetail()
                self.detail.append(temp_model.from_map(k1))

        if m.get('inAvg') is not None:
            self.in_avg = m.get('inAvg')

        if m.get('maxBandwidth') is not None:
            self.max_bandwidth = m.get('maxBandwidth')

        if m.get('networklink') is not None:
            self.networklink = m.get('networklink')

        if m.get('outAvg') is not None:
            self.out_avg = m.get('outAvg')

        return self

class GetMmsNetworkBandwidthResponseBodyDataDetail(DaraModel):
    def __init__(
        self,
        in_: float = None,
        out: float = None,
        time: int = None,
    ):
        # The inbound bandwidth, in bit/s.
        self.in_ = in_
        # The outbound bandwidth, in bit/s.
        self.out = out
        # The timestamp of the data point, specified as a UNIX timestamp in seconds. Adjacent data points are 60 seconds apart.
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.in_ is not None:
            result['in'] = self.in_

        if self.out is not None:
            result['out'] = self.out

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('in') is not None:
            self.in_ = m.get('in')

        if m.get('out') is not None:
            self.out = m.get('out')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

