# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class GetStoryboardTaskStatusResponseBody(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.GetStoryboardTaskStatusResponseBodyArtifacts] = None,
        job_id: str = None,
        request_id: str = None,
        tasks: List[main_models.GetStoryboardTaskStatusResponseBodyTasks] = None,
    ):
        # The output artifacts.
        self.artifacts = artifacts
        # The job ID.
        self.job_id = job_id
        # Id of the request
        self.request_id = request_id
        # The list of tasks.
        self.tasks = tasks

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.GetStoryboardTaskStatusResponseBodyArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.GetStoryboardTaskStatusResponseBodyTasks()
                self.tasks.append(temp_model.from_map(k1))

        return self

class GetStoryboardTaskStatusResponseBodyTasks(DaraModel):
    def __init__(
        self,
        batch_job_id: str = None,
        biz_type: str = None,
        created_at: str = None,
        error_message: str = None,
        object_id: str = None,
        result: str = None,
        status: str = None,
        storyboard_id: str = None,
        sub_type: str = None,
        task_id: str = None,
        updated_at: str = None,
    ):
        # The batch job ID.
        self.batch_job_id = batch_job_id
        # The business type.
        self.biz_type = biz_type
        # The creation time.
        self.created_at = created_at
        # The error message.
        self.error_message = error_message
        # The task object ID.
        self.object_id = object_id
        # The download URL of the output media asset.
        self.result = result
        # The pre-check status. A value of Success indicates that the check passed. A value of Failed indicates that the check failed.
        self.status = status
        # The storyboard ID.
        self.storyboard_id = storyboard_id
        # The subtype.
        self.sub_type = sub_type
        # The task ID.
        self.task_id = task_id
        # The update time.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_job_id is not None:
            result['BatchJobId'] = self.batch_job_id

        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.result is not None:
            result['Result'] = self.result

        if self.status is not None:
            result['Status'] = self.status

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        if self.sub_type is not None:
            result['SubType'] = self.sub_type

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchJobId') is not None:
            self.batch_job_id = m.get('BatchJobId')

        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        if m.get('SubType') is not None:
            self.sub_type = m.get('SubType')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

class GetStoryboardTaskStatusResponseBodyArtifacts(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
    ):
        # The artifact ID, which is the media asset ID obtained after registration.
        self.asset_id = asset_id
        # The artifact name.
        self.name = name
        # The artifact status.
        self.status = status
        # The asset type. Valid values: image, audio, video, document, and text.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

