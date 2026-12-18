# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeJobPerformanceRequest(DaraModel):
    def __init__(
        self,
        dts_job_id: str = None,
        end_time: int = None,
        fields: str = None,
        job_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        start_time: int = None,
        zero_etl_job: bool = None,
    ):
        # The ID of the data migration, data synchronization, or change tracking task.
        self.dts_job_id = dts_job_id
        # The end time of the query.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The metric scope.
        self.fields = fields
        # The ID of the data migration, data synchronization, or change tracking task.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The region ID. Specify this parameter to indicate the region where the instance resides. For more information, see the list of supported regions.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The start time of the query.
        # 
        # This parameter is required.
        self.start_time = start_time
        # Specifies whether the node is a seamless integration (Zero-ETL) node. Valid values:
        # 
        # - true: Yes.
        # - false: No.
        self.zero_etl_job = zero_etl_job

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dts_job_id is not None:
            result['DtsJobId'] = self.dts_job_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.fields is not None:
            result['Fields'] = self.fields

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.zero_etl_job is not None:
            result['ZeroEtlJob'] = self.zero_etl_job

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DtsJobId') is not None:
            self.dts_job_id = m.get('DtsJobId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Fields') is not None:
            self.fields = m.get('Fields')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('ZeroEtlJob') is not None:
            self.zero_etl_job = m.get('ZeroEtlJob')

        return self

