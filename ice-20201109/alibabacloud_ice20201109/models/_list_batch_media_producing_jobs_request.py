# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListBatchMediaProducingJobsRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        job_id: str = None,
        job_type: str = None,
        max_results: int = None,
        next_token: str = None,
        sort_by: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # The end time. The time is displayed in UTC. Format: yyyy-MM-ddTHH:mm:ssZ.
        self.end_time = end_time
        # The ID of the one-click video production job.
        self.job_id = job_id
        # The job type. Valid values:
        # - Script: script-based material editing
        # - Smart_Mix: intelligent material editing
        self.job_type = job_type
        # The maximum number of entries to return for the current request.
        self.max_results = max_results
        # The token that indicates the position from which the current call starts to read data. An empty value indicates that all data has been read.
        self.next_token = next_token
        # The sorting order of the query results. Valid values:
        # 
        # - desc: sorts the results in descending order of creation time. This is the default value.
        # - asc: sorts the results in ascending order of creation time.
        self.sort_by = sort_by
        # The start time. The time is displayed in UTC. Format: yyyy-MM-ddTHH:mm:ssZ.
        self.start_time = start_time
        # The job status. Valid values:
        # - Finished: The job is completed.
        # - Init: The job is initialized.
        # - Failed: The job failed.
        # - Processing: The job is being processed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

