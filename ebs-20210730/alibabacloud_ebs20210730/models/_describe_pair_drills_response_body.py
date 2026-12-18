# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ebs20210730 import models as main_models
from darabonba.model import DaraModel

class DescribePairDrillsResponseBody(DaraModel):
    def __init__(
        self,
        drills: List[main_models.DescribePairDrillsResponseBodyDrills] = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The collection of information about disaster recovery drills for the replication pair.
        self.drills = drills
        # The query token returned by the current call.
        self.next_token = next_token
        # The page number for paged queries.
        self.page_number = page_number
        # The number of records per page for paged queries.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries returned for a paged query.
        self.total_count = total_count

    def validate(self):
        if self.drills:
            for v1 in self.drills:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Drills'] = []
        if self.drills is not None:
            for k1 in self.drills:
                result['Drills'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.drills = []
        if m.get('Drills') is not None:
            for k1 in m.get('Drills'):
                temp_model = main_models.DescribePairDrillsResponseBodyDrills()
                self.drills.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribePairDrillsResponseBodyDrills(DaraModel):
    def __init__(
        self,
        drill_disk_id: str = None,
        drill_disk_status: str = None,
        drill_id: str = None,
        recover_point: int = None,
        start_at: int = None,
        status: str = None,
        status_message: str = None,
    ):
        # The drill disk ID.
        self.drill_disk_id = drill_disk_id
        # The drill disk status. Valid values:
        # - created: The disk was created.
        # - deleted: The disk was deleted.
        # - creating: The disk is being created.
        # - deleting: The disk is being deleted.
        # 
        # > In addition to the drill disk status, the error code details for disk creation or deletion failures can also be displayed.
        self.drill_disk_status = drill_disk_status
        # The drill ID.
        self.drill_id = drill_id
        # The recovery point for the drill. The value of this parameter is a timestamp. Unit: seconds.
        self.recover_point = recover_point
        # The start time of the drill. The value of this parameter is a timestamp. Unit: seconds.
        self.start_at = start_at
        # The drill status. Valid values:
        # - execute_failed: The execution failed.
        # - executed: The drill was executed.
        # - executing: The drill is being executed.
        # - clear_failed: The cleanup failed.
        # - clearing: The cleanup is in progress.
        self.status = status
        # The error message for a task execution failure.
        self.status_message = status_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.drill_disk_id is not None:
            result['DrillDiskId'] = self.drill_disk_id

        if self.drill_disk_status is not None:
            result['DrillDiskStatus'] = self.drill_disk_status

        if self.drill_id is not None:
            result['DrillId'] = self.drill_id

        if self.recover_point is not None:
            result['RecoverPoint'] = self.recover_point

        if self.start_at is not None:
            result['StartAt'] = self.start_at

        if self.status is not None:
            result['Status'] = self.status

        if self.status_message is not None:
            result['StatusMessage'] = self.status_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrillDiskId') is not None:
            self.drill_disk_id = m.get('DrillDiskId')

        if m.get('DrillDiskStatus') is not None:
            self.drill_disk_status = m.get('DrillDiskStatus')

        if m.get('DrillId') is not None:
            self.drill_id = m.get('DrillId')

        if m.get('RecoverPoint') is not None:
            self.recover_point = m.get('RecoverPoint')

        if m.get('StartAt') is not None:
            self.start_at = m.get('StartAt')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusMessage') is not None:
            self.status_message = m.get('StatusMessage')

        return self

