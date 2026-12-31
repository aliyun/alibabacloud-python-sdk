# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ComparePipelineVersionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ComparePipelineVersionsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The backend response code.
        self.code = code
        # The version snapshots and comparison results.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned when the request fails.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ComparePipelineVersionsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ComparePipelineVersionsResponseBodyData(DaraModel):
    def __init__(
        self,
        basic_info_equal: bool = None,
        left: main_models.ComparePipelineVersionsResponseBodyDataLeft = None,
        pipeline_config_equal: bool = None,
        right: main_models.ComparePipelineVersionsResponseBodyDataRight = None,
        schedule_config_equal: bool = None,
    ):
        # Indicates whether the basic information is consistent. A value of true indicates that the basic information is consistent. A value of false indicates that differences exist.
        self.basic_info_equal = basic_info_equal
        # The left snapshot.
        self.left = left
        # Indicates whether the pipeline configuration is consistent. A value of true indicates that the pipeline configuration is consistent. A value of false indicates that differences exist.
        self.pipeline_config_equal = pipeline_config_equal
        # The right snapshot.
        self.right = right
        # Indicates whether the scheduling configuration is consistent. A value of true indicates that the scheduling configuration is consistent. A value of false indicates that differences exist.
        self.schedule_config_equal = schedule_config_equal

    def validate(self):
        if self.left:
            self.left.validate()
        if self.right:
            self.right.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.basic_info_equal is not None:
            result['BasicInfoEqual'] = self.basic_info_equal

        if self.left is not None:
            result['Left'] = self.left.to_map()

        if self.pipeline_config_equal is not None:
            result['PipelineConfigEqual'] = self.pipeline_config_equal

        if self.right is not None:
            result['Right'] = self.right.to_map()

        if self.schedule_config_equal is not None:
            result['ScheduleConfigEqual'] = self.schedule_config_equal

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BasicInfoEqual') is not None:
            self.basic_info_equal = m.get('BasicInfoEqual')

        if m.get('Left') is not None:
            temp_model = main_models.ComparePipelineVersionsResponseBodyDataLeft()
            self.left = temp_model.from_map(m.get('Left'))

        if m.get('PipelineConfigEqual') is not None:
            self.pipeline_config_equal = m.get('PipelineConfigEqual')

        if m.get('Right') is not None:
            temp_model = main_models.ComparePipelineVersionsResponseBodyDataRight()
            self.right = temp_model.from_map(m.get('Right'))

        if m.get('ScheduleConfigEqual') is not None:
            self.schedule_config_equal = m.get('ScheduleConfigEqual')

        return self

class ComparePipelineVersionsResponseBodyDataRight(DaraModel):
    def __init__(
        self,
        basic_info: str = None,
        pipeline_config: str = None,
        schedule_config: str = None,
        version: int = None,
    ):
        # The normalized JSON object string of the basic information. pipelineName indicates the task name, directory indicates the folder, owner indicates the owner ID, mode indicates the configuration mode, settings indicates the runtime settings object, and enableArrow indicates whether Arrow is enabled. Unset keys may be omitted.
        self.basic_info = basic_info
        # The normalized JSON string of the execution configuration or script. steps indicates the execution steps, and order.hops indicates the connections. Steps, connections, and exception handling relationships are sorted, while column mappings retain their original order. You can directly compare the left and right strings. Incremental updates in graph mode require reassembly according to the Steps and Hops of OAPipelineConfig.
        self.pipeline_config = pipeline_config
        # The normalized JSON object string of the scheduling snapshot. Internal keys include scheduleIntervalType (cycle), cronExpression (scheduling time), and owner (owner ID). The value is {} when no scheduling configuration exists. You can directly compare the left and right strings. The snapshot may contain read-only fields. When updating, select only the keys to be modified that are supported by OAScheduleConfig.
        self.schedule_config = schedule_config
        # The right commit version number. If RightVersion is not specified, the latest submitted version is used for BASIC projects, and the latest published version is used for dual-environment projects.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.basic_info is not None:
            result['BasicInfo'] = self.basic_info

        if self.pipeline_config is not None:
            result['PipelineConfig'] = self.pipeline_config

        if self.schedule_config is not None:
            result['ScheduleConfig'] = self.schedule_config

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BasicInfo') is not None:
            self.basic_info = m.get('BasicInfo')

        if m.get('PipelineConfig') is not None:
            self.pipeline_config = m.get('PipelineConfig')

        if m.get('ScheduleConfig') is not None:
            self.schedule_config = m.get('ScheduleConfig')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class ComparePipelineVersionsResponseBodyDataLeft(DaraModel):
    def __init__(
        self,
        basic_info: str = None,
        pipeline_config: str = None,
        schedule_config: str = None,
        version: int = None,
    ):
        # The normalized JSON object string of the basic information. pipelineName indicates the task name, directory indicates the folder, owner indicates the owner ID, mode indicates the configuration mode, settings indicates the runtime settings object, and enableArrow indicates whether Arrow is enabled. Unset keys may be omitted.
        self.basic_info = basic_info
        # The normalized JSON string of the execution configuration or script. steps indicates the execution steps, and order.hops indicates the connections. Steps, connections, and exception handling relationships are sorted, while column mappings retain their original order. You can directly compare the left and right strings. Incremental updates in graph mode require reassembly according to the Steps and Hops of OAPipelineConfig.
        self.pipeline_config = pipeline_config
        # The normalized JSON object string of the scheduling snapshot. Internal keys include scheduleIntervalType (cycle), cronExpression (scheduling time), and owner (owner ID). The value is {} when no scheduling configuration exists. You can directly compare the left and right strings. The snapshot may contain read-only fields. When updating, select only the keys to be modified that are supported by OAScheduleConfig.
        self.schedule_config = schedule_config
        # The commit version number of this side. The current draft does not have a commit version number.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.basic_info is not None:
            result['BasicInfo'] = self.basic_info

        if self.pipeline_config is not None:
            result['PipelineConfig'] = self.pipeline_config

        if self.schedule_config is not None:
            result['ScheduleConfig'] = self.schedule_config

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BasicInfo') is not None:
            self.basic_info = m.get('BasicInfo')

        if m.get('PipelineConfig') is not None:
            self.pipeline_config = m.get('PipelineConfig')

        if m.get('ScheduleConfig') is not None:
            self.schedule_config = m.get('ScheduleConfig')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

