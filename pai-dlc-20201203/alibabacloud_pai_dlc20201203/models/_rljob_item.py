# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLJobItem(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        display_name: str = None,
        gmt_create_time: str = None,
        gmt_finish_time: str = None,
        gmt_running_time: str = None,
        job_id: str = None,
        job_type: str = None,
        models: List[main_models.RLJobModelConfig] = None,
        reason_code: str = None,
        reason_message: str = None,
        resource_id: str = None,
        settings: main_models.RLJobSettings = None,
        status: str = None,
        sub_status: str = None,
        trainer_mode: str = None,
        user_id: str = None,
        workspace_id: str = None,
    ):
        # The algorithm.
        self.algorithm = algorithm
        # The display name.
        self.display_name = display_name
        # The creation time in UTC RFC 3339 format.
        self.gmt_create_time = gmt_create_time
        # The completion time in UTC RFC 3339 format. Consistent with DLC GetJob, the job end time is used first. If missing, the stop time is used. If both are missing, this field is not returned. The same value rule is used for sorting.
        self.gmt_finish_time = gmt_finish_time
        # The execution start time in UTC RFC 3339 format.
        self.gmt_running_time = gmt_running_time
        # The RLJob ID. This field is required and always returned.
        self.job_id = job_id
        # The job type. Valid value: Train.
        self.job_type = job_type
        # The model names and container paths associated with the job.
        self.models = models
        # The reason code. This is an independent field and must not be parsed from the ReasonMessage text.
        self.reason_code = reason_code
        # The reason description.
        self.reason_message = reason_message
        # The job-level resource group or quota ID persisted in the current job record. This is consistent with DLC GetJob and GetRLJob, and is not the original request value. It is returned from the job record even if the execution snapshot is unreadable.
        self.resource_id = resource_id
        # The job configuration summary. Uses a supported subset of DLC JobSettings fields. The list returns only the current job tags in Settings.Tags. For the complete configuration, call GetRLJob.
        self.settings = settings
        # The job status. Uses the same vocabulary as DLC ValidJobStatus: Creating, Queuing, Running, Stopping, Succeeded, Failed, or Stopped.
        self.status = status
        # The substatus. Valid values include Evaluating, WritingResults, EarlyStopped, Validating, Deleting, and Archived.
        self.sub_status = sub_status
        # The training and sampling execution mode that takes effect for the job. Valid values: ColocateSync and DisaggregateAsync.
        self.trainer_mode = trainer_mode
        # The ID of the user who submitted the job. This is consistent with the UserId in DLC.
        self.user_id = user_id
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.models:
            for v1 in self.models:
                 if v1:
                    v1.validate()
        if self.settings:
            self.settings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_finish_time is not None:
            result['GmtFinishTime'] = self.gmt_finish_time

        if self.gmt_running_time is not None:
            result['GmtRunningTime'] = self.gmt_running_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_type is not None:
            result['JobType'] = self.job_type

        result['Models'] = []
        if self.models is not None:
            for k1 in self.models:
                result['Models'].append(k1.to_map() if k1 else None)

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.reason_message is not None:
            result['ReasonMessage'] = self.reason_message

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.settings is not None:
            result['Settings'] = self.settings.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.sub_status is not None:
            result['SubStatus'] = self.sub_status

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtFinishTime') is not None:
            self.gmt_finish_time = m.get('GmtFinishTime')

        if m.get('GmtRunningTime') is not None:
            self.gmt_running_time = m.get('GmtRunningTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        self.models = []
        if m.get('Models') is not None:
            for k1 in m.get('Models'):
                temp_model = main_models.RLJobModelConfig()
                self.models.append(temp_model.from_map(k1))

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReasonMessage') is not None:
            self.reason_message = m.get('ReasonMessage')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('Settings') is not None:
            temp_model = main_models.RLJobSettings()
            self.settings = temp_model.from_map(m.get('Settings'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubStatus') is not None:
            self.sub_status = m.get('SubStatus')

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

