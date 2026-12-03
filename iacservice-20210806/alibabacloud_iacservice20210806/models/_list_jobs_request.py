# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListJobsRequest(DaraModel):
    def __init__(
        self,
        job_type: str = None,
        page_number: int = None,
        page_size: int = None,
        status: str = None,
        task_type: str = None,
    ):
        # The job type.
        self.job_type = job_type
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of results returned per page. Default value: 20. Minimum value: 1. Maximum value: 100.
        self.page_size = page_size
        # The job status. Valid values:
        # - Pending: The initial state after the job is created.
        # - PlanQueued: The job is queued and waiting because no workflow is available after creation.
        # - Planning: The resource job is in the Plan execution phase.
        # - ConfigProactiveInProgress: The compliance pre-check is in progress. This requires the compliance pre-check feature to be enabled for the account.
        # - ConfigProactiveSuccess: The compliance pre-check is successful. This requires the compliance pre-check feature to be enabled for the account.
        # - Planned: The resource job has completed the Plan execution.
        # - PlannedAndFinished: No differences are found after the Plan execution is completed. This is a final state.
        # - Confirmed: The resource job is waiting for confirmation after the Plan execution is completed.
        # - ApplyQueued: The job is queued and waiting because no workflow is available during execution.
        # - Applying: The resource job is in the Apply execution phase.
        # - Applied: The resource job has completed the Apply execution. This is a final state.
        # - Errored: An error occurred during job execution. This is a final state.
        # - Canceled: The job execution is canceled. This is a final state.
        # - Discarded: The plan of the resource job is discarded. This is a final state.
        # - ConfigProactiveFailure: The compliance pre-check fails. This requires the compliance pre-check feature to be enabled for the account.
        self.status = status
        # The task type. Valid values:
        # - Task: Regular task. This is the default value.
        # - SceneTestingTask: Scenario-based testing task.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_type is not None:
            result['jobType'] = self.job_type

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.status is not None:
            result['status'] = self.status

        if self.task_type is not None:
            result['taskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('jobType') is not None:
            self.job_type = m.get('jobType')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        return self

