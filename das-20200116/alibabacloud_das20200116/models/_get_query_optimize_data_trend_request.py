# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetQueryOptimizeDataTrendRequest(DaraModel):
    def __init__(
        self,
        end: str = None,
        engine: str = None,
        instance_ids: str = None,
        region: str = None,
        start: str = None,
        tag_names: str = None,
    ):
        # The end time of the query. Specify the time in the UNIX timestamp format. Unit: milliseconds.
        # 
        # > The end time must be later than the start time. The latest queryable data is up to 00:00:00 on the current day.
        # 
        # This parameter is required.
        self.end = end
        # The database engine. Valid values:
        # 
        # - **MySQL**
        # - **PolarDBMySQL**
        # - **PostgreSQL**
        # 
        # This parameter is required.
        self.engine = engine
        # The IDs of the instances. Separate multiple instance IDs with commas (,).
        self.instance_ids = instance_ids
        # The region where the instances reside. Valid values:
        # 
        # - **cn-china**: the Chinese mainland.
        # - **cn-hongkong**: Hong Kong (China).
        # - **ap-southeast-1**: Singapore.
        # 
        # This parameter takes effect only when the **InstanceIds** request parameter is left empty. If the **InstanceIds** request parameter is left empty, data is retrieved based on the region specified by the **Region** parameter, and the default region is **cn-china**. If the **InstanceIds** request parameter is not empty, data is retrieved based on the region of the first instance specified in **InstanceIds**, regardless of whether the **Region** parameter is specified.
        # 
        # > For instances created in regions in the Chinese mainland, set this parameter to **cn-china**.
        self.region = region
        # The start time of the query. Specify the time in the UNIX timestamp format. Unit: milliseconds.
        # 
        # > The start time cannot be more than two months earlier than the current time.
        # 
        # This parameter is required.
        self.start = start
        # The reserved parameter.
        self.tag_names = tag_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end is not None:
            result['End'] = self.end

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.region is not None:
            result['Region'] = self.region

        if self.start is not None:
            result['Start'] = self.start

        if self.tag_names is not None:
            result['TagNames'] = self.tag_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('End') is not None:
            self.end = m.get('End')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('Start') is not None:
            self.start = m.get('Start')

        if m.get('TagNames') is not None:
            self.tag_names = m.get('TagNames')

        return self

