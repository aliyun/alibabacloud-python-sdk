# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLiveSnapshotTemplateRequest(DaraModel):
    def __init__(
        self,
        overwrite_format: str = None,
        sequence_format: str = None,
        template_name: str = None,
        time_interval: int = None,
    ):
        # The overwrite snapshot file format.
        # 
        # - The value cannot start with "/". Only the .jpg suffix is supported.
        # - Maximum length: 255.
        # - Supported placeholder: {JobId}: snapshot task ID.
        # - The placeholders {UnixTimestamp}, {Sequence}, and {Date} are not allowed.
        # - At least one of the overwrite snapshot format or sequence snapshot format must be specified.
        self.overwrite_format = overwrite_format
        # The sequence snapshot file format.
        # - The value cannot start with "/". Only the .jpg suffix is supported.
        # - Maximum length: 255.
        # - Supported placeholders: {JobId}: snapshot task ID, {Date}: snapshot date, {UnixTimestamp}: timestamp, {Sequence}: serial number. At least one of {UnixTimestamp} or {Sequence} must be specified.
        # - At least one of the overwrite snapshot format or sequence snapshot format must be specified.
        self.sequence_format = sequence_format
        # The template name.
        # - Maximum length: 128.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The snapshot time interval. Unit: seconds.
        # - Valid values: 5 to 3600.
        # 
        # This parameter is required.
        self.time_interval = time_interval

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.overwrite_format is not None:
            result['OverwriteFormat'] = self.overwrite_format

        if self.sequence_format is not None:
            result['SequenceFormat'] = self.sequence_format

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.time_interval is not None:
            result['TimeInterval'] = self.time_interval

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OverwriteFormat') is not None:
            self.overwrite_format = m.get('OverwriteFormat')

        if m.get('SequenceFormat') is not None:
            self.sequence_format = m.get('SequenceFormat')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TimeInterval') is not None:
            self.time_interval = m.get('TimeInterval')

        return self

