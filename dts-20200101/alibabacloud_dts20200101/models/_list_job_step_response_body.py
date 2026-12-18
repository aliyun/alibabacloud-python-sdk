# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dts20200101 import models as main_models
from darabonba.model import DaraModel

class ListJobStepResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        job_steps: List[main_models.ListJobStepResponseBodyJobSteps] = None,
        request_id: str = None,
        success: bool = None,
        use_v2api: bool = None,
    ):
        # The error code.
        self.code = code
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The task step information.
        self.job_steps = job_steps
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success
        # Indicates whether the Console 2.0 API is used.
        self.use_v2api = use_v2api

    def validate(self):
        if self.job_steps:
            for v1 in self.job_steps:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        result['JobSteps'] = []
        if self.job_steps is not None:
            for k1 in self.job_steps:
                result['JobSteps'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.use_v2api is not None:
            result['UseV2API'] = self.use_v2api

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        self.job_steps = []
        if m.get('JobSteps') is not None:
            for k1 in m.get('JobSteps'):
                temp_model = main_models.ListJobStepResponseBodyJobSteps()
                self.job_steps.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('UseV2API') is not None:
            self.use_v2api = m.get('UseV2API')

        return self

class ListJobStepResponseBodyJobSteps(DaraModel):
    def __init__(
        self,
        boot_time: str = None,
        code: str = None,
        create_time: str = None,
        dest_conn_for_user: List[main_models.ListJobStepResponseBodyJobStepsDestConnForUser] = None,
        err_msg: str = None,
        error_details: List[main_models.ListJobStepResponseBodyJobStepsErrorDetails] = None,
        finish_time: str = None,
        inc_latency_milliseconds: int = None,
        inc_latency_seconds: int = None,
        job_step_id: str = None,
        job_step_name: str = None,
        modify_time: str = None,
        need_acceleration: bool = None,
        progress: int = None,
        serial: int = None,
        src_conn_for_user: List[main_models.ListJobStepResponseBodyJobStepsSrcConnForUser] = None,
        state: str = None,
        sub_job_count: int = None,
        sub_job_steps: List[main_models.ListJobStepResponseBodyJobStepsSubJobSteps] = None,
        redis_phase_type: str = None,
    ):
        # The time when the task was started. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.boot_time = boot_time
        # The identifier of the task step.
        self.code = code
        # The time when the task was created. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.create_time = create_time
        # The destination connection information.
        self.dest_conn_for_user = dest_conn_for_user
        # The error message.
        self.err_msg = err_msg
        # The fault information.
        self.error_details = error_details
        # The time when the task was finished. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.finish_time = finish_time
        # The latency of incremental data, in milliseconds.
        self.inc_latency_milliseconds = inc_latency_milliseconds
        # The latency of incremental data, in seconds.
        self.inc_latency_seconds = inc_latency_seconds
        # The ID of the task step.
        self.job_step_id = job_step_id
        # The name of the task step. Valid values:
        # 
        # - Precheck: the precheck phase.
        # - Incremental data service: the incremental data collection phase.
        # - dts.step.struct.load: the schema migration phase.
        # - dts.step.data.load: the full data migration phase.
        # - etl-check: the ETL phase.
        # - Consistency check: the data validation phase.
        # - Synchronization: the incremental data synchronization phase.
        self.job_step_name = job_step_name
        # The time when the task was modified. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.modify_time = modify_time
        # Indicates whether the acceleration feature is required.
        self.need_acceleration = need_acceleration
        # The progress of the task step.
        self.progress = progress
        # The sequence number of the task step. A smaller value indicates an earlier execution order.
        self.serial = serial
        # The source connection information.
        self.src_conn_for_user = src_conn_for_user
        # The status of the task step.
        self.state = state
        # The number of subtasks.
        self.sub_job_count = sub_job_count
        # The step information of the subtask.
        self.sub_job_steps = sub_job_steps
        # The phase type used to distinguish between the full data and incremental data phases for Redis. Valid values:
        # - full: the full data phase.
        # - inc: the incremental data phase.
        self.redis_phase_type = redis_phase_type

    def validate(self):
        if self.dest_conn_for_user:
            for v1 in self.dest_conn_for_user:
                 if v1:
                    v1.validate()
        if self.error_details:
            for v1 in self.error_details:
                 if v1:
                    v1.validate()
        if self.src_conn_for_user:
            for v1 in self.src_conn_for_user:
                 if v1:
                    v1.validate()
        if self.sub_job_steps:
            for v1 in self.sub_job_steps:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.boot_time is not None:
            result['BootTime'] = self.boot_time

        if self.code is not None:
            result['Code'] = self.code

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        result['DestConnForUser'] = []
        if self.dest_conn_for_user is not None:
            for k1 in self.dest_conn_for_user:
                result['DestConnForUser'].append(k1.to_map() if k1 else None)

        if self.err_msg is not None:
            result['ErrMsg'] = self.err_msg

        result['ErrorDetails'] = []
        if self.error_details is not None:
            for k1 in self.error_details:
                result['ErrorDetails'].append(k1.to_map() if k1 else None)

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.inc_latency_milliseconds is not None:
            result['IncLatencyMilliseconds'] = self.inc_latency_milliseconds

        if self.inc_latency_seconds is not None:
            result['IncLatencySeconds'] = self.inc_latency_seconds

        if self.job_step_id is not None:
            result['JobStepId'] = self.job_step_id

        if self.job_step_name is not None:
            result['JobStepName'] = self.job_step_name

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.need_acceleration is not None:
            result['NeedAcceleration'] = self.need_acceleration

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.serial is not None:
            result['Serial'] = self.serial

        result['SrcConnForUser'] = []
        if self.src_conn_for_user is not None:
            for k1 in self.src_conn_for_user:
                result['SrcConnForUser'].append(k1.to_map() if k1 else None)

        if self.state is not None:
            result['State'] = self.state

        if self.sub_job_count is not None:
            result['SubJobCount'] = self.sub_job_count

        result['SubJobSteps'] = []
        if self.sub_job_steps is not None:
            for k1 in self.sub_job_steps:
                result['SubJobSteps'].append(k1.to_map() if k1 else None)

        if self.redis_phase_type is not None:
            result['redisPhaseType'] = self.redis_phase_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BootTime') is not None:
            self.boot_time = m.get('BootTime')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        self.dest_conn_for_user = []
        if m.get('DestConnForUser') is not None:
            for k1 in m.get('DestConnForUser'):
                temp_model = main_models.ListJobStepResponseBodyJobStepsDestConnForUser()
                self.dest_conn_for_user.append(temp_model.from_map(k1))

        if m.get('ErrMsg') is not None:
            self.err_msg = m.get('ErrMsg')

        self.error_details = []
        if m.get('ErrorDetails') is not None:
            for k1 in m.get('ErrorDetails'):
                temp_model = main_models.ListJobStepResponseBodyJobStepsErrorDetails()
                self.error_details.append(temp_model.from_map(k1))

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('IncLatencyMilliseconds') is not None:
            self.inc_latency_milliseconds = m.get('IncLatencyMilliseconds')

        if m.get('IncLatencySeconds') is not None:
            self.inc_latency_seconds = m.get('IncLatencySeconds')

        if m.get('JobStepId') is not None:
            self.job_step_id = m.get('JobStepId')

        if m.get('JobStepName') is not None:
            self.job_step_name = m.get('JobStepName')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('NeedAcceleration') is not None:
            self.need_acceleration = m.get('NeedAcceleration')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('Serial') is not None:
            self.serial = m.get('Serial')

        self.src_conn_for_user = []
        if m.get('SrcConnForUser') is not None:
            for k1 in m.get('SrcConnForUser'):
                temp_model = main_models.ListJobStepResponseBodyJobStepsSrcConnForUser()
                self.src_conn_for_user.append(temp_model.from_map(k1))

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('SubJobCount') is not None:
            self.sub_job_count = m.get('SubJobCount')

        self.sub_job_steps = []
        if m.get('SubJobSteps') is not None:
            for k1 in m.get('SubJobSteps'):
                temp_model = main_models.ListJobStepResponseBodyJobStepsSubJobSteps()
                self.sub_job_steps.append(temp_model.from_map(k1))

        if m.get('redisPhaseType') is not None:
            self.redis_phase_type = m.get('redisPhaseType')

        return self

class ListJobStepResponseBodyJobStepsSubJobSteps(DaraModel):
    def __init__(
        self,
        boot_time: str = None,
        code: str = None,
        create_time: str = None,
        err_msg: str = None,
        error_details: List[main_models.ListJobStepResponseBodyJobStepsSubJobStepsErrorDetails] = None,
        finish_time: str = None,
        inc_latency_milliseconds: str = None,
        inc_latency_seconds: int = None,
        job_step_id: str = None,
        job_step_name: str = None,
        modify_time: str = None,
        need_acceleration: bool = None,
        progress: int = None,
        serial: int = None,
        state: str = None,
    ):
        # The time when the subtask was started. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.boot_time = boot_time
        # The identifier of the subtask step.
        self.code = code
        # The time when the subtask was created. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.create_time = create_time
        # The error message.
        self.err_msg = err_msg
        # The fault information.
        self.error_details = error_details
        # The time when the subtask was finished. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.finish_time = finish_time
        # The latency of incremental data, in milliseconds.
        self.inc_latency_milliseconds = inc_latency_milliseconds
        # The latency of incremental data, in seconds.
        self.inc_latency_seconds = inc_latency_seconds
        # The ID of the task.
        self.job_step_id = job_step_id
        # The name of the subtask step. Valid values:
        # 
        # - Precheck: the precheck phase.
        # - Incremental data service: the incremental data collection phase.
        # - dts.step.struct.load: the schema migration phase.
        # - dts.step.data.load: the full data migration phase.
        # - etl-check: the ETL phase.
        # - Consistency check: the data validation phase.
        # - Synchronization: the incremental data synchronization phase.
        self.job_step_name = job_step_name
        # The time when the subtask was modified. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.modify_time = modify_time
        # Indicates whether the acceleration feature is required.
        self.need_acceleration = need_acceleration
        # The progress of the subtask step.
        self.progress = progress
        # The sequence number of the subtask step. A smaller value indicates an earlier execution order.
        self.serial = serial
        # The status of the subtask step. Valid values:
        # - Failed: The subtask failed.
        # - Pause: The subtask is paused.
        # - Schedule: The subtask is scheduled.
        # - Init: The subtask is initialized.
        # - Running: The subtask is running.
        # - Catched: The subtask is waiting for synchronization.
        # - Finished: The subtask is finished.
        self.state = state

    def validate(self):
        if self.error_details:
            for v1 in self.error_details:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.boot_time is not None:
            result['BootTime'] = self.boot_time

        if self.code is not None:
            result['Code'] = self.code

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.err_msg is not None:
            result['ErrMsg'] = self.err_msg

        result['ErrorDetails'] = []
        if self.error_details is not None:
            for k1 in self.error_details:
                result['ErrorDetails'].append(k1.to_map() if k1 else None)

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.inc_latency_milliseconds is not None:
            result['IncLatencyMilliseconds'] = self.inc_latency_milliseconds

        if self.inc_latency_seconds is not None:
            result['IncLatencySeconds'] = self.inc_latency_seconds

        if self.job_step_id is not None:
            result['JobStepId'] = self.job_step_id

        if self.job_step_name is not None:
            result['JobStepName'] = self.job_step_name

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.need_acceleration is not None:
            result['NeedAcceleration'] = self.need_acceleration

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.serial is not None:
            result['Serial'] = self.serial

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BootTime') is not None:
            self.boot_time = m.get('BootTime')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('ErrMsg') is not None:
            self.err_msg = m.get('ErrMsg')

        self.error_details = []
        if m.get('ErrorDetails') is not None:
            for k1 in m.get('ErrorDetails'):
                temp_model = main_models.ListJobStepResponseBodyJobStepsSubJobStepsErrorDetails()
                self.error_details.append(temp_model.from_map(k1))

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('IncLatencyMilliseconds') is not None:
            self.inc_latency_milliseconds = m.get('IncLatencyMilliseconds')

        if m.get('IncLatencySeconds') is not None:
            self.inc_latency_seconds = m.get('IncLatencySeconds')

        if m.get('JobStepId') is not None:
            self.job_step_id = m.get('JobStepId')

        if m.get('JobStepName') is not None:
            self.job_step_name = m.get('JobStepName')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('NeedAcceleration') is not None:
            self.need_acceleration = m.get('NeedAcceleration')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('Serial') is not None:
            self.serial = m.get('Serial')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

class ListJobStepResponseBodyJobStepsSubJobStepsErrorDetails(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        help_url: str = None,
    ):
        # The error code.
        self.error_code = error_code
        # The URL of the help document.
        self.help_url = help_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.help_url is not None:
            result['HelpUrl'] = self.help_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HelpUrl') is not None:
            self.help_url = m.get('HelpUrl')

        return self

class ListJobStepResponseBodyJobStepsSrcConnForUser(DaraModel):
    def __init__(
        self,
        eni_ip: str = None,
    ):
        # The IP address of the elastic network interface controller (NIC) used for the source connection.
        self.eni_ip = eni_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eni_ip is not None:
            result['EniIp'] = self.eni_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EniIp') is not None:
            self.eni_ip = m.get('EniIp')

        return self

class ListJobStepResponseBodyJobStepsErrorDetails(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        help_url: str = None,
    ):
        # The error code.
        self.error_code = error_code
        # The URL of the help document.
        self.help_url = help_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.help_url is not None:
            result['HelpUrl'] = self.help_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HelpUrl') is not None:
            self.help_url = m.get('HelpUrl')

        return self

class ListJobStepResponseBodyJobStepsDestConnForUser(DaraModel):
    def __init__(
        self,
        eni_ip: str = None,
    ):
        # The IP address of the elastic network interface controller (NIC) used for the destination connection.
        self.eni_ip = eni_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eni_ip is not None:
            result['EniIp'] = self.eni_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EniIp') is not None:
            self.eni_ip = m.get('EniIp')

        return self

