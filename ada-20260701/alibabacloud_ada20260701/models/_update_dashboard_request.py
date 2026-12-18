# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateDashboardRequest(DaraModel):
    def __init__(
        self,
        commit_message: str = None,
        dashboard_id: str = None,
        description: str = None,
        expected_revision: str = None,
        filter_values: str = None,
        name: str = None,
        patch: str = None,
        source: str = None,
        source_upload_id: str = None,
        title: str = None,
    ):
        # The version commit message.
        self.commit_message = commit_message
        # The dashboard ID.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The new description of the dashboard. The length cannot exceed 2,000 characters. Pass an empty string to clear the description.
        self.description = description
        # Pass the current `Revision` of the dashboard as is for optimistic lock validation. If it does not match, a `409 Conflict.ResourceVersion` error is returned.
        # 
        # This parameter is required.
        self.expected_revision = expected_revision
        # The confirmed filter values JSON string.
        self.filter_values = filter_values
        # The URL name.
        self.name = name
        # The partial change patch JSON string.
        self.patch = patch
        # The inline author source code JSON string.
        self.source = source
        # The `dsu_` prefixed upload ticket ID returned by `CreateDashboardSourceUpload`. It is used to create a new version for large source code. It is mutually exclusive with `Source` and `Patch` (choose one of the three).
        self.source_upload_id = source_upload_id
        # The new display title of the dashboard. The length is 1 to 128 characters. It cannot contain only whitespace characters.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commit_message is not None:
            result['CommitMessage'] = self.commit_message

        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.description is not None:
            result['Description'] = self.description

        if self.expected_revision is not None:
            result['ExpectedRevision'] = self.expected_revision

        if self.filter_values is not None:
            result['FilterValues'] = self.filter_values

        if self.name is not None:
            result['Name'] = self.name

        if self.patch is not None:
            result['Patch'] = self.patch

        if self.source is not None:
            result['Source'] = self.source

        if self.source_upload_id is not None:
            result['SourceUploadId'] = self.source_upload_id

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommitMessage') is not None:
            self.commit_message = m.get('CommitMessage')

        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExpectedRevision') is not None:
            self.expected_revision = m.get('ExpectedRevision')

        if m.get('FilterValues') is not None:
            self.filter_values = m.get('FilterValues')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Patch') is not None:
            self.patch = m.get('Patch')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SourceUploadId') is not None:
            self.source_upload_id = m.get('SourceUploadId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

