# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeBinarySecurityPolicyResponseBody(DaraModel):
    def __init__(
        self,
        binary_security_policy: main_models.DescribeBinarySecurityPolicyResponseBodyBinarySecurityPolicy = None,
        request_id: str = None,
    ):
        self.binary_security_policy = binary_security_policy
        self.request_id = request_id

    def validate(self):
        if self.binary_security_policy:
            self.binary_security_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.binary_security_policy is not None:
            result['BinarySecurityPolicy'] = self.binary_security_policy.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BinarySecurityPolicy') is not None:
            temp_model = main_models.DescribeBinarySecurityPolicyResponseBodyBinarySecurityPolicy()
            self.binary_security_policy = temp_model.from_map(m.get('BinarySecurityPolicy'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeBinarySecurityPolicyResponseBodyBinarySecurityPolicy(DaraModel):
    def __init__(
        self,
        name: str = None,
        namespaces: List[str] = None,
        policy: Dict[str, Any] = None,
        remark: str = None,
        status: str = None,
    ):
        self.name = name
        self.namespaces = namespaces
        self.policy = policy
        self.remark = remark
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.namespaces is not None:
            result['Namespaces'] = self.namespaces

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Namespaces') is not None:
            self.namespaces = m.get('Namespaces')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

