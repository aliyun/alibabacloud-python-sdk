# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEnabledExtensionsForProjectRequest(DaraModel):
    def __init__(
        self,
        event_code: str = None,
        file_type: str = None,
        project_id: int = None,
    ):
        # The extension point event code. You can obtain it from Extension.BindEventList returned by GetExtension, or see [Extension point event codes](https://www.alibabacloud.com/help/en/dataworks/user-guide/formats-of-event-messages-sent-to-eventbridge).
        # 
        # This parameter is required.
        self.event_code = event_code
        # The code type of the file, passed as a string. For example, pass 10 for an ODPS SQL node. If specified, the system filters the extensions based on the file type rules configured for the event. If not specified, file type filtering is skipped. For valid values, see [Node types](https://www.alibabacloud.com/help/en/dataworks/user-guide/dataworks-nodes).
        self.file_type = file_type
        # The ID of the target workspace. The value must be a positive integer. You can view it in the workspace list in the DataWorks console.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_code is not None:
            result['EventCode'] = self.event_code

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventCode') is not None:
            self.event_code = m.get('EventCode')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

