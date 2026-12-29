# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_cs20151215 import models as main_models
from darabonba.model import DaraModel

class ListSessionsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        sessions: List[main_models.ListSessionsResponseBodySessions] = None,
        total_count: int = None,
    ):
        # The maximum number of sessions to return per page for this query.
        self.max_results = max_results
        # The pagination token for the next page. An empty value indicates that no more pages are available.
        self.next_token = next_token
        # The list of sessions on the current page. An empty array is returned if no matching sessions are found.
        self.sessions = sessions
        # The total number of sessions that match the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.sessions:
            for v1 in self.sessions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['max_results'] = self.max_results

        if self.next_token is not None:
            result['next_token'] = self.next_token

        result['sessions'] = []
        if self.sessions is not None:
            for k1 in self.sessions:
                result['sessions'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['total_count'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('max_results') is not None:
            self.max_results = m.get('max_results')

        if m.get('next_token') is not None:
            self.next_token = m.get('next_token')

        self.sessions = []
        if m.get('sessions') is not None:
            for k1 in m.get('sessions'):
                temp_model = main_models.ListSessionsResponseBodySessions()
                self.sessions.append(temp_model.from_map(k1))

        if m.get('total_count') is not None:
            self.total_count = m.get('total_count')

        return self

class ListSessionsResponseBodySessions(DaraModel):
    def __init__(
        self,
        abstract: Dict[str, Any] = None,
        cluster_id: str = None,
        context: Dict[str, Any] = None,
        create_time: str = None,
        mode: str = None,
        session_id: str = None,
        source: str = None,
        title: str = None,
        update_time: str = None,
    ):
        # The session summary. The content varies based on the session source and may be empty if no summary is generated.
        self.abstract = abstract
        # The ID of the cluster associated with the session. This field may not be returned if the session is not associated with a cluster or if the cluster information cannot be obtained.
        self.cluster_id = cluster_id
        # The session context. The specific content varies based on the session scenario.
        self.context = context
        # The time when the session was created. The time follows the RFC 3339 standard and is displayed in UTC.
        self.create_time = create_time
        # The session mode. agent indicates the agent mode, and chat indicates the conversation mode.
        self.mode = mode
        # The session ID, which is used to identify a session.
        self.session_id = session_id
        # The source of the session. For example, user indicates that the session is initiated by a user, and aiops-guard indicates that the session is initiated by AIOps Guard.
        self.source = source
        # The session title.
        self.title = title
        # The time when the session was last updated. The time follows the RFC 3339 standard and is displayed in UTC.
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

        if self.cluster_id is not None:
            result['cluster_id'] = self.cluster_id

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

        if m.get('cluster_id') is not None:
            self.cluster_id = m.get('cluster_id')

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

