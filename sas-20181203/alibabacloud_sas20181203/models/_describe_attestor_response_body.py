# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeAttestorResponseBody(DaraModel):
    def __init__(
        self,
        attestor: main_models.DescribeAttestorResponseBodyAttestor = None,
        request_id: str = None,
    ):
        self.attestor = attestor
        self.request_id = request_id

    def validate(self):
        if self.attestor:
            self.attestor.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attestor is not None:
            result['Attestor'] = self.attestor.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Attestor') is not None:
            temp_model = main_models.DescribeAttestorResponseBodyAttestor()
            self.attestor = temp_model.from_map(m.get('Attestor'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeAttestorResponseBodyAttestor(DaraModel):
    def __init__(
        self,
        key_id: str = None,
        key_region_id: str = None,
        key_version_id: str = None,
        name: str = None,
        remark: str = None,
    ):
        self.key_id = key_id
        self.key_region_id = key_region_id
        self.key_version_id = key_version_id
        self.name = name
        self.remark = remark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_id is not None:
            result['KeyId'] = self.key_id

        if self.key_region_id is not None:
            result['KeyRegionId'] = self.key_region_id

        if self.key_version_id is not None:
            result['KeyVersionId'] = self.key_version_id

        if self.name is not None:
            result['Name'] = self.name

        if self.remark is not None:
            result['Remark'] = self.remark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('KeyId') is not None:
            self.key_id = m.get('KeyId')

        if m.get('KeyRegionId') is not None:
            self.key_region_id = m.get('KeyRegionId')

        if m.get('KeyVersionId') is not None:
            self.key_version_id = m.get('KeyVersionId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        return self

