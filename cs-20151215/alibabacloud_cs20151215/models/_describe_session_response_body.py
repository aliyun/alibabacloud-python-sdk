# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class DescribeSessionResponseBody(DaraModel):
    def __init__(
        self,
        abstract: Dict[str, Any] = None,
        context: Dict[str, Any] = None,
        create_time: str = None,
        mode: str = None,
        session_id: str = None,
        source: str = None,
        title: str = None,
        update_time: str = None,
    ):
        # The session summary. The content varies depending on the session source and may be empty if no summary is generated.
        self.abstract = abstract
        # The context provided when the session is created, such as the cluster ID. The specific fields depend on the session scenario and may be empty if not provided.
        self.context = context
        # The time when the session was created, in RFC 3339 format and UTC time zone.
        self.create_time = create_time
        # The session mode. agent indicates agent mode, and chat indicates conversation mode.
        self.mode = mode
        # The session ID, which is the same as the SessionID in the request.
        self.session_id = session_id
        # The session source, which may be empty. To confirm the source, call ListSessions and check the source field of the corresponding session.
        self.source = source
        # The session title.
        self.title = title
        # The time when the session was last updated, in RFC 3339 format and UTC time zone.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abstract is not None:
            result['abstract'] = self.abstract

        if self.context is not None:
            result['context'] = self.context

        if self.create_time is not None:
            result['create_time'] = self.create_time

        if self.mode is not None:
            result['mode'] = self.mode

        if self.session_id is not None:
            result['session_id'] = self.session_id

        if self.source is not None:
            result['source'] = self.source

        if self.title is not None:
            result['title'] = self.title

        if self.update_time is not None:
            result['update_time'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('abstract') is not None:
            self.abstract = m.get('abstract')

        if m.get('context') is not None:
            self.context = m.get('context')

        if m.get('create_time') is not None:
            self.create_time = m.get('create_time')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('update_time') is not None:
            self.update_time = m.get('update_time')

        return self

