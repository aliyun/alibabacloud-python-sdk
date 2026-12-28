# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeUserBaselineAuthorizationResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        user_baseline_authorization: main_models.DescribeUserBaselineAuthorizationResponseBodyUserBaselineAuthorization = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The authorization information for cloud baseline configuration checks.
        self.user_baseline_authorization = user_baseline_authorization

    def validate(self):
        if self.user_baseline_authorization:
            self.user_baseline_authorization.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.user_baseline_authorization is not None:
            result['UserBaselineAuthorization'] = self.user_baseline_authorization.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('UserBaselineAuthorization') is not None:
            temp_model = main_models.DescribeUserBaselineAuthorizationResponseBodyUserBaselineAuthorization()
            self.user_baseline_authorization = temp_model.from_map(m.get('UserBaselineAuthorization'))

        return self

class DescribeUserBaselineAuthorizationResponseBodyUserBaselineAuthorization(DaraModel):
    def __init__(
        self,
        status: int = None,
    ):
        # The authorization status for cloud platform configuration checks. Valid values:
        # - **0**: Authorization disabled. You cannot use the cloud platform configuration check feature when authorization is disabled.
        # - **1**: Authorization enabled. You can use the cloud platform configuration check feature only when authorization is enabled.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

