# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_elasticsearch20170613 import models as main_models
from darabonba.model import DaraModel

class UpdateSnapshotSettingResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        result: main_models.UpdateSnapshotSettingResponseBodyResult = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The returned result.
        self.result = result

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.UpdateSnapshotSettingResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        return self

class UpdateSnapshotSettingResponseBodyResult(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        indices: List[str] = None,
        quartz_regex: str = None,
    ):
        # Indicates whether automatic backup is enabled.
        self.enable = enable
        # The list of indexes to back up.
        self.indices = indices
        # The start time for automatic backups.
        self.quartz_regex = quartz_regex

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.indices is not None:
            result['indices'] = self.indices

        if self.quartz_regex is not None:
            result['quartzRegex'] = self.quartz_regex

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('indices') is not None:
            self.indices = m.get('indices')

        if m.get('quartzRegex') is not None:
            self.quartz_regex = m.get('quartzRegex')

        return self

