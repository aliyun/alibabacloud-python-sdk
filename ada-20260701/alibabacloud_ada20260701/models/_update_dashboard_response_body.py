# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class UpdateDashboardResponseBody(DaraModel):
    def __init__(
        self,
        dashboard: main_models.UpdateDashboardResponseBodyDashboard = None,
        request_id: str = None,
        revision: str = None,
        version: str = None,
    ):
        # The dashboard metadata.
        self.dashboard = dashboard
        # The request ID.
        self.request_id = request_id
        # The updated concurrency control version number.
        self.revision = revision
        # The new version number.
        self.version = version

    def validate(self):
        if self.dashboard:
            self.dashboard.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dashboard is not None:
            result['Dashboard'] = self.dashboard.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dashboard') is not None:
            temp_model = main_models.UpdateDashboardResponseBodyDashboard()
            self.dashboard = temp_model.from_map(m.get('Dashboard'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class UpdateDashboardResponseBodyDashboard(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        description: str = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        latest_version: str = None,
        name: str = None,
        permission: str = None,
        published_version: str = None,
        revision: str = None,
        thumbnail_url: str = None,
        title: str = None,
    ):
        # The ID of the dashboard.
        self.dashboard_id = dashboard_id
        # The dashboard description.
        self.description = description
        # The creation time.
        self.gmt_create = gmt_create
        # The last modified time.
        self.gmt_modified = gmt_modified
        # The latest version number.
        self.latest_version = latest_version
        # The URL name.
        self.name = name
        # The current permission.
        self.permission = permission
        # The published version number.
        self.published_version = published_version
        # The concurrency control version number.
        self.revision = revision
        # The temporary signed access URL for the dashboard thumbnail (WebP image, recommended size 1200×630, no pixel size limit enforced by the server). Not returned if no thumbnail has been generated. In common metadata and list queries: `READ` only reads the published version; `OWNER` and `EDIT` prioritize reading the latest version and fall back to the published version if the image is missing. In `GetDashboard(IncludeContent=true)` with a specified `DashboardVersion`, only the target snapshot is signed (no fallback if the image is missing, and `READ` can only read the published version). In `UpdateDashboard`, the response for binding a thumbnail directly signs the thumbnail bound in this request.
        self.thumbnail_url = thumbnail_url
        # The display title.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.description is not None:
            result['Description'] = self.description

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.latest_version is not None:
            result['LatestVersion'] = self.latest_version

        if self.name is not None:
            result['Name'] = self.name

        if self.permission is not None:
            result['Permission'] = self.permission

        if self.published_version is not None:
            result['PublishedVersion'] = self.published_version

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.thumbnail_url is not None:
            result['ThumbnailUrl'] = self.thumbnail_url

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('LatestVersion') is not None:
            self.latest_version = m.get('LatestVersion')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Permission') is not None:
            self.permission = m.get('Permission')

        if m.get('PublishedVersion') is not None:
            self.published_version = m.get('PublishedVersion')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('ThumbnailUrl') is not None:
            self.thumbnail_url = m.get('ThumbnailUrl')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

