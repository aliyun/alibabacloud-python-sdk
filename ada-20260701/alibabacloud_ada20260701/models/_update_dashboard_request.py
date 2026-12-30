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
        thumbnail_upload_id: str = None,
        thumbnail_version: str = None,
        title: str = None,
    ):
        # The commit message for the version.
        self.commit_message = commit_message
        # The ID of the dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The new description of the dashboard. The description can be up to 2,000 characters in length. Pass an empty string to clear the description.
        self.description = description
        # The current `Revision` of the dashboard, passed as-is for optimistic lock validation. Returns `409 Conflict.ResourceVersion` if the version does not match.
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
        # The `dsu_`-prefixed upload ticket ID returned by `CreateDashboardSourceUpload`. Used to create a new version for large source code. Mutually exclusive with `Source` and `Patch` (choose one of the three).
        self.source_upload_id = source_upload_id
        # The `dsu_`-prefixed upload ticket ID returned by `CreateDashboardSourceUpload` (with `Purpose=THUMBNAIL`). Used to persistently bind a WebP thumbnail to the dashboard. Mutually exclusive with `Source`, `SourceUploadId`, and `Patch`. When passed alone, it requires `EDIT` or `OWNER` permissions and a matching `ExpectedRevision`. It does not increment the `Revision` or create a new version (`ExpectedRevision` only prevents changes to the dashboard body; concurrent double-writes within the same version follow a last-write-wins rule, and cross-version writes do not overwrite each other. If the result is unknown, read back the target version first by calling `GetDashboard(IncludeContent=true, DashboardVersion=...)`). It can be combined with `Name`, `Title`, or `Description` (passing `Name` only increments the `Revision`, while passing `Title` or `Description` creates a new version and increments the `Revision`. If `ThumbnailVersion` is omitted, the former binds to the current latest version, and the latter binds to the newly created version). During the binding phase, the actual object size (≤ 512 KiB) and RIFF/WEBP file header are validated, and the response directly signs the thumbnail bound in this request.
        self.thumbnail_upload_id = thumbnail_upload_id
        # The dashboard version number to which the thumbnail is bound. Valid only when `ThumbnailUploadId` is also passed. If omitted: binding alone or combined with `Name` binds to the current latest version, while combined with `Title` or `Description` binds to the newly created version. If explicitly specified, it must be an existing version of the same tenant and dashboard prior to this update.
        self.thumbnail_version = thumbnail_version
        # The new display title of the dashboard. The title must be 1 to 128 characters in length and cannot contain only whitespace characters.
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

        if self.thumbnail_upload_id is not None:
            result['ThumbnailUploadId'] = self.thumbnail_upload_id

        if self.thumbnail_version is not None:
            result['ThumbnailVersion'] = self.thumbnail_version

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

        if m.get('ThumbnailUploadId') is not None:
            self.thumbnail_upload_id = m.get('ThumbnailUploadId')

        if m.get('ThumbnailVersion') is not None:
            self.thumbnail_version = m.get('ThumbnailVersion')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

