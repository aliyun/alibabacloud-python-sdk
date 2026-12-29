# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaCancelResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaCancelResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
        tracer_id: str = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_msg = error_msg
        self.request_id = request_id
        self.success = success
        self.tracer_id = tracer_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TravelokaCancelResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        return self

class TravelokaCancelResponseBodyData(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        failed_room_booking_ids: List[str] = None,
        issuance_id: str = None,
        status: str = None,
        unique_id: str = None,
    ):
        self.tracer_id = tracer_id
        self.failed_room_booking_ids = failed_room_booking_ids
        self.issuance_id = issuance_id
        self.status = status
        self.unique_id = unique_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.failed_room_booking_ids is not None:
            result['failedRoomBookingIds'] = self.failed_room_booking_ids

        if self.issuance_id is not None:
            result['issuanceId'] = self.issuance_id

        if self.status is not None:
            result['status'] = self.status

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('failedRoomBookingIds') is not None:
            self.failed_room_booking_ids = m.get('failedRoomBookingIds')

        if m.get('issuanceId') is not None:
            self.issuance_id = m.get('issuanceId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

