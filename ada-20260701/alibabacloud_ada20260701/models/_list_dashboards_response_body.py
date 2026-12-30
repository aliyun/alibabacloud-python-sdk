# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ListDashboardsResponseBody(DaraModel):
    def __init__(
        self,
        dashboards: List[main_models.ListDashboardsResponseBodyDashboards] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of metadata for accessible dashboards on the current page.
        self.dashboards = dashboards
        # The actual maximum number of results per page applied in this query.
        self.max_results = max_results
        # The opaque pagination token required to query the next page. This field is empty or not returned when the last page is reached.
        self.next_token = next_token
        # The unique identity of the request, used for tracing and troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.dashboards:
            for v1 in self.dashboards:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Dashboards'] = []
        if self.dashboards is not None:
            for k1 in self.dashboards:
                result['Dashboards'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dashboards = []
        if m.get('Dashboards') is not None:
            for k1 in m.get('Dashboards'):
                temp_model = main_models.ListDashboardsResponseBodyDashboards()
                self.dashboards.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListDashboardsResponseBodyDashboards(DaraModel):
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
        # The description of the dashboard. The length cannot exceed 2,000 characters. If not set, an empty string is returned.
        self.description = description
        # The time when the dashboard was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The time when the dashboard was last modified. The value is a UNIX timestamp in milliseconds.
        self.gmt_modified = gmt_modified
        # The latest saved version number of the dashboard. It monotonically increases starting from 1.
        self.latest_version = latest_version
        # The URL name of the dashboard. It must be unique within the same tenant and can contain only lowercase letters, digits, underscores, and hyphens. The length must be 1 to 128 characters.
        self.name = name
        # The permission level of the current caller for the dashboard. Valid values: `OWNER` (owner, including override rights for the primary account administrator), `EDIT` (editable), and `READ` (read-only).
        self.permission = permission
        # The currently published version number. This field is not returned if no version has been published.
        self.published_version = published_version
        # The concurrency control version number of the dashboard (opaque string). You must pass this value exactly as `ExpectedRevision` when performing subsequent write operations.
        self.revision = revision
        # The temporary signed access URL for the dashboard thumbnail (WebP image, recommended size 1200×630, no pixel size limit enforced by the server). This field is not returned if the thumbnail has not been generated. In the list, `READ` permission only retrieves the thumbnail of the published version, while `OWNER` or `EDIT` permission prioritizes the latest version and falls back to the published version if the thumbnail is missing.
        self.thumbnail_url = thumbnail_url
        # The display title of the dashboard. The length must be 1 to 128 characters.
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

