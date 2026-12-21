# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sasrasp20240727 import models as main_models
from darabonba.model import DaraModel

class DescribeSasEcsAttachMsgResponseBody(DaraModel):
    def __init__(
        self,
        ecs_attach_msg_list: List[main_models.DescribeSasEcsAttachMsgResponseBodyEcsAttachMsgList] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of RASP onboarding details for the ECS asset.
        self.ecs_attach_msg_list = ecs_attach_msg_list
        # The request ID.
        self.request_id = request_id
        # The total number of onboarding detail records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.ecs_attach_msg_list:
            for v1 in self.ecs_attach_msg_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['EcsAttachMsgList'] = []
        if self.ecs_attach_msg_list is not None:
            for k1 in self.ecs_attach_msg_list:
                result['EcsAttachMsgList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ecs_attach_msg_list = []
        if m.get('EcsAttachMsgList') is not None:
            for k1 in m.get('EcsAttachMsgList'):
                temp_model = main_models.DescribeSasEcsAttachMsgResponseBodyEcsAttachMsgList()
                self.ecs_attach_msg_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSasEcsAttachMsgResponseBodyEcsAttachMsgList(DaraModel):
    def __init__(
        self,
        attach_state: int = None,
        attach_time: int = None,
        cmd_line: str = None,
        error_msg: str = None,
        pid: int = None,
        raw_message: str = None,
    ):
        # The RASP accessed state. Valid values:
        # - 0: Success.
        # - -1: Dynamic injection exception.
        # - -2: No RASP instance exists for the corresponding PID.
        # - -11: Dynamic installation timeout.
        self.attach_state = attach_state
        # The RASP onboarding time. The value is a UNIX timestamp in seconds.
        self.attach_time = attach_time
        # The command line used to start the process.
        self.cmd_line = cmd_line
        # The exception information during the RASP onboarding process.
        self.error_msg = error_msg
        # The process ID.
        self.pid = pid
        # The raw onboarding information reported by the probe in text format.
        self.raw_message = raw_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attach_state is not None:
            result['AttachState'] = self.attach_state

        if self.attach_time is not None:
            result['AttachTime'] = self.attach_time

        if self.cmd_line is not None:
            result['CmdLine'] = self.cmd_line

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.pid is not None:
            result['Pid'] = self.pid

        if self.raw_message is not None:
            result['RawMessage'] = self.raw_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachState') is not None:
            self.attach_state = m.get('AttachState')

        if m.get('AttachTime') is not None:
            self.attach_time = m.get('AttachTime')

        if m.get('CmdLine') is not None:
            self.cmd_line = m.get('CmdLine')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('Pid') is not None:
            self.pid = m.get('Pid')

        if m.get('RawMessage') is not None:
            self.raw_message = m.get('RawMessage')

        return self

