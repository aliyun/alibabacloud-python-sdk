# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DeleteUserClawResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DeleteUserClawResponseBodyData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DeleteUserClawResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DeleteUserClawResponseBodyData(DaraModel):
    def __init__(
        self,
        claw_id: str = None,
    ):
        self.claw_id = claw_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.claw_id is not None:
            result['ClawId'] = self.claw_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClawId') is not None:
            self.claw_id = m.get('ClawId')

        return self

