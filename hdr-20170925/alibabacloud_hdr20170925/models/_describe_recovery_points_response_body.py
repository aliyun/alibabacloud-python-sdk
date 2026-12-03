# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeRecoveryPointsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        recovery_points: main_models.DescribeRecoveryPointsResponseBodyRecoveryPoints = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The error code.
        self.code = code
        # The returned message.
        self.message = message
        self.recovery_points = recovery_points
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of available recovery points.
        self.total_count = total_count

    def validate(self):
        if self.recovery_points:
            self.recovery_points.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.recovery_points is not None:
            result['RecoveryPoints'] = self.recovery_points.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RecoveryPoints') is not None:
            temp_model = main_models.DescribeRecoveryPointsResponseBodyRecoveryPoints()
            self.recovery_points = temp_model.from_map(m.get('RecoveryPoints'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeRecoveryPointsResponseBodyRecoveryPoints(DaraModel):
    def __init__(
        self,
        recovery_point: List[main_models.DescribeRecoveryPointsResponseBodyRecoveryPointsRecoveryPoint] = None,
    ):
        self.recovery_point = recovery_point

    def validate(self):
        if self.recovery_point:
            for v1 in self.recovery_point:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['recoveryPoint'] = []
        if self.recovery_point is not None:
            for k1 in self.recovery_point:
                result['recoveryPoint'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.recovery_point = []
        if m.get('recoveryPoint') is not None:
            for k1 in m.get('recoveryPoint'):
                temp_model = main_models.DescribeRecoveryPointsResponseBodyRecoveryPointsRecoveryPoint()
                self.recovery_point.append(temp_model.from_map(k1))

        return self

class DescribeRecoveryPointsResponseBodyRecoveryPointsRecoveryPoint(DaraModel):
    def __init__(
        self,
        application_consistent: bool = None,
        disable_reason: str = None,
        disabled: bool = None,
        recovery_point_id: str = None,
        recovery_point_time: int = None,
        used: bool = None,
    ):
        self.application_consistent = application_consistent
        self.disable_reason = disable_reason
        self.disabled = disabled
        self.recovery_point_id = recovery_point_id
        self.recovery_point_time = recovery_point_time
        self.used = used

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_consistent is not None:
            result['ApplicationConsistent'] = self.application_consistent

        if self.disable_reason is not None:
            result['DisableReason'] = self.disable_reason

        if self.disabled is not None:
            result['Disabled'] = self.disabled

        if self.recovery_point_id is not None:
            result['RecoveryPointId'] = self.recovery_point_id

        if self.recovery_point_time is not None:
            result['RecoveryPointTime'] = self.recovery_point_time

        if self.used is not None:
            result['Used'] = self.used

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationConsistent') is not None:
            self.application_consistent = m.get('ApplicationConsistent')

        if m.get('DisableReason') is not None:
            self.disable_reason = m.get('DisableReason')

        if m.get('Disabled') is not None:
            self.disabled = m.get('Disabled')

        if m.get('RecoveryPointId') is not None:
            self.recovery_point_id = m.get('RecoveryPointId')

        if m.get('RecoveryPointTime') is not None:
            self.recovery_point_time = m.get('RecoveryPointTime')

        if m.get('Used') is not None:
            self.used = m.get('Used')

        return self

