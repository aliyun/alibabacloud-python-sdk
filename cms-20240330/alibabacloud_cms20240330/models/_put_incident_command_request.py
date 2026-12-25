# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PutIncidentCommandRequest(DaraModel):
    def __init__(
        self,
        command_content: str = None,
        session: str = None,
        token: str = None,
        workspace: str = None,
    ):
        # The event command passed as a JSON string. The `command` field specifies the operation to execute. For example, `CLAIM` indicates claiming an event. Other fields depend on the selected command. When constructing an HTTP query string directly, URL-encode this value.
        # 
        # This parameter is required.
        self.command_content = command_content
        # The session JWT of the event handling page. This value is obtained from the `sessionId` parameter in the page URL and is used to identify the calling user and the workspace.
        self.session = session
        # The operation JWT used for event handling. When executing regular event commands, use an unexpired token that is issued after logon and matches the current calling identity.
        # 
        # This parameter is required.
        self.token = token
        # The CloudMonitor workspace ID. When calling this operation from the console, pass the ID of the workspace to which the target event belongs.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command_content is not None:
            result['commandContent'] = self.command_content

        if self.session is not None:
            result['session'] = self.session

        if self.token is not None:
            result['token'] = self.token

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commandContent') is not None:
            self.command_content = m.get('commandContent')

        if m.get('session') is not None:
            self.session = m.get('session')

        if m.get('token') is not None:
            self.token = m.get('token')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

