# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_domain20180129 import models as main_models
from darabonba.model import DaraModel

class QueryFailReasonForDomainRealNameVerificationResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.QueryFailReasonForDomainRealNameVerificationResponseBodyData] = None,
        request_id: str = None,
    ):
        # The list of reasons for domain name real-name verification failures.
        self.data = data
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.QueryFailReasonForDomainRealNameVerificationResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryFailReasonForDomainRealNameVerificationResponseBodyData(DaraModel):
    def __init__(
        self,
        date: str = None,
        domain_name_verification_status: str = None,
        fail_reason: str = None,
    ):
        # The date. The format is YYYY-MM-DD HH:mm:ss.
        self.date = date
        # The naming review status. Valid values:
        # - **NONAUDIT**: Not verified.
        # - **SUCCEED**: Succeeded.
        # - **FAILED**: Review failed.
        # - **AUDITING**: Under review.
        self.domain_name_verification_status = domain_name_verification_status
        # The reason for the domain name real-name verification failure.
        self.fail_reason = fail_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['Date'] = self.date

        if self.domain_name_verification_status is not None:
            result['DomainNameVerificationStatus'] = self.domain_name_verification_status

        if self.fail_reason is not None:
            result['FailReason'] = self.fail_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Date') is not None:
            self.date = m.get('Date')

        if m.get('DomainNameVerificationStatus') is not None:
            self.domain_name_verification_status = m.get('DomainNameVerificationStatus')

        if m.get('FailReason') is not None:
            self.fail_reason = m.get('FailReason')

        return self

