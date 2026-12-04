# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_qwenb2bchat20261127 import models as main_models
from darabonba.model import DaraModel

class ManageAgentEntitlementsResponseBody(DaraModel):
    def __init__(
        self,
        edition: str = None,
        effective: bool = None,
        error: main_models.ManageAgentEntitlementsResponseBodyError = None,
        status: str = None,
    ):
        # The current entitlement edition. A value of `NONE` indicates that there is no current edition.
        # 
        # This parameter is required.
        self.edition = edition
        # Indicates whether the current entitlement is available.
        # 
        # This parameter is required.
        self.effective = effective
        # The error details returned when the request fails, including the error code, message, and request correlation ID.
        self.error = error
        # The current entitlement status.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        if self.error:
            self.error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edition is not None:
            result['edition'] = self.edition

        if self.effective is not None:
            result['effective'] = self.effective

        if self.error is not None:
            result['error'] = self.error.to_map()

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('edition') is not None:
            self.edition = m.get('edition')

        if m.get('effective') is not None:
            self.effective = m.get('effective')

        if m.get('error') is not None:
            temp_model = main_models.ManageAgentEntitlementsResponseBodyError()
            self.error = temp_model.from_map(m.get('error'))

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ManageAgentEntitlementsResponseBodyError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
    ):
        # The error code that can be identified by programs.
        # 
        # This parameter is required.
        self.code = code
        # The human-readable error message.
        # 
        # This parameter is required.
        self.message = message
        # The request correlation ID used for troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

