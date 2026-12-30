# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDashboardRequest(DaraModel):
    def __init__(
        self,
        commit_message: str = None,
        description: str = None,
        filter_values: str = None,
        name: str = None,
        source: str = None,
        source_upload_id: str = None,
        title: str = None,
    ):
        # The commit message for the initial version. It can be up to 1,024 characters in length.
        self.commit_message = commit_message
        # The description of the dashboard. It can be up to 2,000 characters in length.
        self.description = description
        # The initially confirmed filter value mapping as a JSON object string, where the key is filterId. The size cannot exceed 2 MiB. If this parameter is not provided, the default filter values are used. If it has already been provided through the uploaded envelope, do not pass it again.
        self.filter_values = filter_values
        # The URL name of the dashboard, which must be unique within the current tenant. It supports only lowercase letters, digits, underscores (`_`), and hyphens (`-`), and must be 1 to 128 characters in length. If this parameter is not provided, the server-generated DashboardId is used by default.
        self.name = name
        # The inline dashboard author source JSON string. The size cannot exceed 2 MiB. You must specify either this parameter or SourceUploadId, but not both. For specific fields, refer to the supplementary description of request parameters.
        self.source = source
        # The ID of the ticket obtained through CreateDashboardSourceUpload and used to complete the upload. You must specify either this parameter or Source, but not both. Repeated calls using the same ticket are idempotent and return the created dashboard.
        self.source_upload_id = source_upload_id
        # The display title of the dashboard. It must be 1 to 128 characters in length and cannot contain only whitespace characters.
        # 
        # This parameter is required.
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

        if self.description is not None:
            result['Description'] = self.description

        if self.filter_values is not None:
            result['FilterValues'] = self.filter_values

        if self.name is not None:
            result['Name'] = self.name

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

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FilterValues') is not None:
            self.filter_values = m.get('FilterValues')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SourceUploadId') is not None:
            self.source_upload_id = m.get('SourceUploadId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

