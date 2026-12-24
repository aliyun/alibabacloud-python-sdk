# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ContextualAnswerShrinkRequest(DaraModel):
    def __init__(
        self,
        files_shrink: str = None,
        messages_shrink: str = None,
        project_name: str = None,
    ):
        # The file content involved in the current Q&A. Use the response of the ContextualRetrieval operation as the input parameter.
        self.files_shrink = files_shrink
        # The conversation history and tool calling history. The latest message is at the end (index n-1), and the oldest message is at the beginning (index 0). The messages must be in user-assistant pairs, with a total of 2*n+1 messages, and the length of the latest question cannot exceed 1,000 characters. The conversation history is limited to 100 messages.
        # 
        # This parameter is required.
        self.messages_shrink = messages_shrink
        # The name of the project. For more information about how to obtain the project name, see [Create a project](https://www.alibabacloud.com/help/en/imm/getting-started/create-a-project-1).
        # 
        # This parameter is required.
        self.project_name = project_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.files_shrink is not None:
            result['Files'] = self.files_shrink

        if self.messages_shrink is not None:
            result['Messages'] = self.messages_shrink

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Files') is not None:
            self.files_shrink = m.get('Files')

        if m.get('Messages') is not None:
            self.messages_shrink = m.get('Messages')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        return self

