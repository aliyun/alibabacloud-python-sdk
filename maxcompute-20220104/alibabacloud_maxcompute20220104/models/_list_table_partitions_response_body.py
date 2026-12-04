# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListTablePartitionsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTablePartitionsResponseBodyData = None,
        request_id: str = None,
    ):
        # The table partitions and pagination information for the current page.
        self.data = data
        # The ID of the request. You can use this ID to query request logs and troubleshoot exceptions.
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
            temp_model = main_models.ListTablePartitionsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListTablePartitionsResponseBodyData(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        partitions: List[main_models.ListTablePartitionsResponseBodyDataPartitions] = None,
    ):
        # The pagination cursor for the next page. An empty value indicates that there are no more pages for the current query.
        self.marker = marker
        # The number of entries returned on the current page.
        self.max_item = max_item
        # The list of partitions on the current page.
        self.partitions = partitions

    def validate(self):
        if self.partitions:
            for v1 in self.partitions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        result['partitions'] = []
        if self.partitions is not None:
            for k1 in self.partitions:
                result['partitions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        self.partitions = []
        if m.get('partitions') is not None:
            for k1 in m.get('partitions'):
                temp_model = main_models.ListTablePartitionsResponseBodyDataPartitions()
                self.partitions.append(temp_model.from_map(k1))

        return self

class ListTablePartitionsResponseBodyDataPartitions(DaraModel):
    def __init__(
        self,
        creation_time: int = None,
        last_access_time: int = None,
        last_ddltime: int = None,
        last_modified_time: int = None,
        partition_spec: str = None,
        physical_size: int = None,
        size: int = None,
    ):
        # The creation time of the partition. The value is a UNIX timestamp in milliseconds.
        self.creation_time = creation_time
        # The last access time of the partition data. The value is a UNIX timestamp in milliseconds.
        self.last_access_time = last_access_time
        # The last modification time of the partition metadata. The value is a UNIX timestamp in milliseconds.
        self.last_ddltime = last_ddltime
        # The last modification time of the partition data. The value is a UNIX timestamp in milliseconds.
        self.last_modified_time = last_modified_time
        # The partition specification.
        self.partition_spec = partition_spec
        # The physical storage size of the partition, in bytes.
        self.physical_size = physical_size
        # The logical data size of the partition, in bytes.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.creation_time is not None:
            result['creationTime'] = self.creation_time

        if self.last_access_time is not None:
            result['lastAccessTime'] = self.last_access_time

        if self.last_ddltime is not None:
            result['lastDDLTime'] = self.last_ddltime

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.partition_spec is not None:
            result['partitionSpec'] = self.partition_spec

        if self.physical_size is not None:
            result['physicalSize'] = self.physical_size

        if self.size is not None:
            result['size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('creationTime') is not None:
            self.creation_time = m.get('creationTime')

        if m.get('lastAccessTime') is not None:
            self.last_access_time = m.get('lastAccessTime')

        if m.get('lastDDLTime') is not None:
            self.last_ddltime = m.get('lastDDLTime')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('partitionSpec') is not None:
            self.partition_spec = m.get('partitionSpec')

        if m.get('physicalSize') is not None:
            self.physical_size = m.get('physicalSize')

        if m.get('size') is not None:
            self.size = m.get('size')

        return self

