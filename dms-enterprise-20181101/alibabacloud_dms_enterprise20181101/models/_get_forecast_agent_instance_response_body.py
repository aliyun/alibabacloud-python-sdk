# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class GetForecastAgentInstanceResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        root: main_models.GetForecastAgentInstanceResponseBodyRoot = None,
        success: bool = None,
    ):
        # The error code.
        self.error_code = error_code
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned if the request failed.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # The Dify-related information.
        self.root = root
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.root:
            self.root.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root is not None:
            result['Root'] = self.root.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Root') is not None:
            temp_model = main_models.GetForecastAgentInstanceResponseBodyRoot()
            self.root = temp_model.from_map(m.get('Root'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetForecastAgentInstanceResponseBodyRoot(DaraModel):
    def __init__(
        self,
        exists: bool = None,
        instances: List[main_models.GetForecastAgentInstanceResponseBodyRootInstances] = None,
    ):
        # Indicates whether the budget name already exists.
        self.exists = exists
        # The instance alias.
        self.instances = instances

    def validate(self):
        if self.instances:
            for v1 in self.instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.exists is not None:
            result['Exists'] = self.exists

        result['Instances'] = []
        if self.instances is not None:
            for k1 in self.instances:
                result['Instances'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Exists') is not None:
            self.exists = m.get('Exists')

        self.instances = []
        if m.get('Instances') is not None:
            for k1 in m.get('Instances'):
                temp_model = main_models.GetForecastAgentInstanceResponseBodyRootInstances()
                self.instances.append(temp_model.from_map(k1))

        return self

class GetForecastAgentInstanceResponseBodyRootInstances(DaraModel):
    def __init__(
        self,
        current_step: str = None,
        failure_message: str = None,
        image_version: str = None,
        instance_uuid: str = None,
        region_id: str = None,
        status: str = None,
        task_id: str = None,
    ):
        # The current step number of the task.
        self.current_step = current_step
        # The failure message. This field is returned if the creation failed.
        self.failure_message = failure_message
        # The image version.
        self.image_version = image_version
        # The unique identifier of the database backup client on the destination server for restoration.
        # >You can call the [DescribeUniBackupDatabase](~~DescribeUniBackupDatabase~~) operation to obtain this parameter.
        self.instance_uuid = instance_uuid
        # The DMS service region. For valid values, see [RegionID parameter description](https://help.aliyun.com/document_detail/198107.html).
        # > Select the region closest to your application.
        self.region_id = region_id
        # The filter condition for task running status groups.
        self.status = status
        # The task ID.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_step is not None:
            result['CurrentStep'] = self.current_step

        if self.failure_message is not None:
            result['FailureMessage'] = self.failure_message

        if self.image_version is not None:
            result['ImageVersion'] = self.image_version

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentStep') is not None:
            self.current_step = m.get('CurrentStep')

        if m.get('FailureMessage') is not None:
            self.failure_message = m.get('FailureMessage')

        if m.get('ImageVersion') is not None:
            self.image_version = m.get('ImageVersion')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

