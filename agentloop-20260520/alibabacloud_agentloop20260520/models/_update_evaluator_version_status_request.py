# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateEvaluatorVersionStatusRequest(DaraModel):
    def __init__(
        self,
        expected_status: str = None,
        status: str = None,
        version: str = None,
        version_description: str = None,
    ):
        # The expected current status. Valid values: DRAFT, PUBLISHED, and OFFLINE. If the specified value does not match the actual status, the API returns a 409 error.
        self.expected_status = expected_status
        # The target status. Valid values:
        # - PUBLISHED: Publishes a draft for the first time or brings an offline version back online.
        # - OFFLINE: Takes a published version offline.
        # 
        # This parameter is required.
        self.status = status
        # The version number to update. The maximum length is 64 characters.
        # 
        # This parameter is required.
        self.version = version
        # The version description provided when a draft is published for the first time. The maximum length is 256 characters.
        self.version_description = version_description

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expected_status is not None:
            result['expectedStatus'] = self.expected_status

        if self.status is not None:
            result['status'] = self.status

        if self.version is not None:
            result['version'] = self.version

        if self.version_description is not None:
            result['versionDescription'] = self.version_description

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expectedStatus') is not None:
            self.expected_status = m.get('expectedStatus')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('versionDescription') is not None:
            self.version_description = m.get('versionDescription')

        return self

