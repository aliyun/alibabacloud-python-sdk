# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTaskRequest(DaraModel):
    def __init__(
        self,
        project_name: str = None,
        request_definition: bool = None,
        task_id: str = None,
        task_type: str = None,
    ):
        # The project name. For more information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name
        # Specifies whether to return the original request parameters used to create the task. Valid values:
        # - true: Returns the original request parameters.
        # - false: Does not return the original request parameters. This is the default value.
        # 
        # This parameter takes effect only for the following task types:
        # 
        # - MediaConvert
        # - VideoLabelClassification
        # - FaceClustering
        # - FileCompression
        # - ArchiveFileInspection
        # - FileUncompression
        # - PointCloudCompress
        # - ImageToPDF
        # - StoryCreation
        # - LocationDateClustering
        # - ImageSplicing
        # - FacesSearching
        self.request_definition = request_definition
        # The ID of the task to query. This value is returned as a response parameter when the task is created.
        # 
        # This parameter is required.
        self.task_id = task_id
        # The task type. For valid values, see [Task types](https://help.aliyun.com/document_detail/2743993.html).
        # 
        # This parameter is required.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.request_definition is not None:
            result['RequestDefinition'] = self.request_definition

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('RequestDefinition') is not None:
            self.request_definition = m.get('RequestDefinition')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

