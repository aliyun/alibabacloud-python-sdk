# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class CreateDashboardResponseBody(DaraModel):
    def __init__(
        self,
        dashboard: main_models.CreateDashboardResponseBodyDashboard = None,
        request_id: str = None,
        version: str = None,
    ):
        # The metadata object of the created dashboard.
        self.dashboard = dashboard
        # The unique identity of the request, which is used for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The initial version number generated for the newly created dashboard, which is usually 1.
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

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dashboard') is not None:
            temp_model = main_models.CreateDashboardResponseBodyDashboard()
            self.dashboard = temp_model.from_map(m.get('Dashboard'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class CreateDashboardResponseBodyDashboard(DaraModel):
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
        # The unique identifier of the dashboard.
        self.dashboard_id = dashboard_id
        # The description of the dashboard. It can be up to 2,000 characters in length. If not set, it is an empty string.
        self.description = description
        # The time when the dashboard was created (UNIX timestamp in milliseconds).
        self.gmt_create = gmt_create
        # The time when the dashboard was last modified (UNIX timestamp in milliseconds).
        self.gmt_modified = gmt_modified
        # The latest saved version number of the dashboard, which monotonically increases starting from 1.
        self.latest_version = latest_version
        # The URL name of the dashboard, which must be unique within the same tenant. It contains only lowercase letters, digits, underscores, and hyphens, and must be 1 to 128 characters in length.
        self.name = name
        # The permission level of the current caller for the dashboard. Valid values: OWNER (owner, including the override right of the primary account administrator), EDIT (editable), and READ (read-only).
        self.permission = permission
        # The currently published version number. This field is not returned if the dashboard has not been published.
        self.published_version = published_version
        # The concurrency control version number of the dashboard (opaque string). You must pass it as is for ExpectedRevision when performing subsequent write operations.
        self.revision = revision
        # The temporary signed access URL for the dashboard thumbnail (WebP image, recommended size 1200×630, no pixel size limit enforced by the server). This field is not returned if the thumbnail has not been generated. In common metadata and list queries: READ reads only the published version. OWNER or EDIT prioritizes reading the latest version and falls back to the published version if the image is missing. When DashboardVersion is specified in GetDashboard(IncludeContent=true), only the target snapshot is signed (no fallback if the image is missing, and READ can only read the published version). When UpdateDashboard binds a thumbnail, the response directly signs the bound thumbnail.
        self.thumbnail_url = thumbnail_url
        # The display title of the dashboard. It must be 1 to 128 characters in length.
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

