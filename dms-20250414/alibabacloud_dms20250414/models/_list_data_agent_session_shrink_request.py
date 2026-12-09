# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataAgentSessionShrinkRequest(DaraModel):
    def __init__(
        self,
        create_end_time: int = None,
        create_start_time: int = None,
        creator_id: str = None,
        custom_agent_id: str = None,
        dmsunit: str = None,
        exclude_session_entries_shrink: str = None,
        is_saved: bool = None,
        mode: str = None,
        page_number: int = None,
        page_size: int = None,
        query_type: str = None,
        title: str = None,
        workspace_id: str = None,
    ):
        # The end time for session creation.
        self.create_end_time = create_end_time
        # The start time for session creation.
        self.create_start_time = create_start_time
        # The ID of the session creator.
        self.creator_id = creator_id
        # The custom agent ID.
        self.custom_agent_id = custom_agent_id
        # The current DMS unit.
        self.dmsunit = dmsunit
        # The session types to exclude.
        self.exclude_session_entries_shrink = exclude_session_entries_shrink
        # Specifies whether to retrieve only favorited sessions.
        self.is_saved = is_saved
        # The mode. Valid values: Analysis, Coding.
        self.mode = mode
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The session type. This parameter is required when a workspace is specified.
        self.query_type = query_type
        # The Data Agent title. Fuzzy match is supported.
        self.title = title
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_end_time is not None:
            result['CreateEndTime'] = self.create_end_time

        if self.create_start_time is not None:
            result['CreateStartTime'] = self.create_start_time

        if self.creator_id is not None:
            result['CreatorId'] = self.creator_id

        if self.custom_agent_id is not None:
            result['CustomAgentId'] = self.custom_agent_id

        if self.dmsunit is not None:
            result['DMSUnit'] = self.dmsunit

        if self.exclude_session_entries_shrink is not None:
            result['ExcludeSessionEntries'] = self.exclude_session_entries_shrink

        if self.is_saved is not None:
            result['IsSaved'] = self.is_saved

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.query_type is not None:
            result['QueryType'] = self.query_type

        if self.title is not None:
            result['Title'] = self.title

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateEndTime') is not None:
            self.create_end_time = m.get('CreateEndTime')

        if m.get('CreateStartTime') is not None:
            self.create_start_time = m.get('CreateStartTime')

        if m.get('CreatorId') is not None:
            self.creator_id = m.get('CreatorId')

        if m.get('CustomAgentId') is not None:
            self.custom_agent_id = m.get('CustomAgentId')

        if m.get('DMSUnit') is not None:
            self.dmsunit = m.get('DMSUnit')

        if m.get('ExcludeSessionEntries') is not None:
            self.exclude_session_entries_shrink = m.get('ExcludeSessionEntries')

        if m.get('IsSaved') is not None:
            self.is_saved = m.get('IsSaved')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('QueryType') is not None:
            self.query_type = m.get('QueryType')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

