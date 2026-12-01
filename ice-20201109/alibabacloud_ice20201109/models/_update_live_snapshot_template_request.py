# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateLiveSnapshotTemplateRequest(DaraModel):
    def __init__(
        self,
        overwrite_format: str = None,
        sequence_format: str = None,
        template_id: str = None,
        template_name: str = None,
        time_interval: int = None,
    ):
        # The file format for overwrite snapshots.
        # - It cannot start with a forward slash (/) and currently supports only the .jpg extension.
        # - The maximum length is 255 characters.
        # - Supported placeholder: {JobId}, which indicates the snapshot job ID.
        # - Placeholders such as {UnixTimestamp}, {Sequence}, and {Date} are not allowed.
        # - You must specify at least one of the file formats for overwrite snapshots and sequence snapshots.
        self.overwrite_format = overwrite_format
        # The file format for sequence snapshots.
        # - It cannot start with a forward slash (/) and currently supports only the .jpg extension.
        # - The maximum length is 255 characters.
        # - Supported placeholders: {JobId} (snapshot job ID), {Date} (snapshot date), {UnixTimestamp} (timestamp), and {Sequence} (sequence number). You must specify at least one of {UnixTimestamp} and {Sequence}.
        # - You must specify at least one of the file formats for overwrite snapshots and sequence snapshots.
        self.sequence_format = sequence_format
        # The template ID.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The template name. The maximum length is 128 characters.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The time interval between snapshots, in seconds. Valid values: 5 to 3600.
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

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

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

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TimeInterval') is not None:
            self.time_interval = m.get('TimeInterval')

        return self

