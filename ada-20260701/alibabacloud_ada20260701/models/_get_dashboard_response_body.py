# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class GetDashboardResponseBody(DaraModel):
    def __init__(
        self,
        change_origin: str = None,
        commit_message: str = None,
        content: str = None,
        dashboard: main_models.GetDashboardResponseBodyDashboard = None,
        data_update_time: int = None,
        filter_values: str = None,
        filters: str = None,
        gmt_create: int = None,
        has_unpublished_changes: bool = None,
        insight_slots: str = None,
        permission: str = None,
        published_version: str = None,
        queries: List[main_models.GetDashboardResponseBodyQueries] = None,
        refresh_interval_seconds: int = None,
        refresh_policy: str = None,
        request_id: str = None,
        restored_from_version: str = None,
        source: str = None,
        time_zone: str = None,
        version: str = None,
        view_mode: str = None,
    ):
        # The change source.
        self.change_origin = change_origin
        # The commit message for the version.
        self.commit_message = commit_message
        # The secure runtime payload compiled by the server, which is returned when IncludeContent=true. It includes the htmlSource object, validated insight snippets, and contentHash. For the specific structure, refer to the supplementary description of response parameters.
        self.content = content
        # The dashboard metadata object, including the current permission and the concurrency control revision Revision.
        self.dashboard = dashboard
        # The data update time.
        self.data_update_time = data_update_time
        # The JSON string for the confirmed filter values.
        self.filter_values = filter_values
        # The JSON string for the global filter definition.
        self.filters = filters
        # The time when the version was created.
        self.gmt_create = gmt_create
        # Indicates whether unpublished changes exist.
        self.has_unpublished_changes = has_unpublished_changes
        # The JSON string for the insight slot configuration.
        self.insight_slots = insight_slots
        # The current permission.
        self.permission = permission
        # The current published version number.
        self.published_version = published_version
        # The list of query configurations and pinned references.
        self.queries = queries
        # The refresh interval in seconds.
        self.refresh_interval_seconds = refresh_interval_seconds
        # The refresh policy.
        self.refresh_policy = refresh_policy
        # The request ID.
        self.request_id = request_id
        # The source version number for the restoration.
        self.restored_from_version = restored_from_version
        # The JSON string for the author source code.
        self.source = source
        # The time zone.
        self.time_zone = time_zone
        # The actual returned version number.
        self.version = version
        # The view mode.
        self.view_mode = view_mode

    def validate(self):
        if self.dashboard:
            self.dashboard.validate()
        if self.queries:
            for v1 in self.queries:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.change_origin is not None:
            result['ChangeOrigin'] = self.change_origin

        if self.commit_message is not None:
            result['CommitMessage'] = self.commit_message

        if self.content is not None:
            result['Content'] = self.content

        if self.dashboard is not None:
            result['Dashboard'] = self.dashboard.to_map()

        if self.data_update_time is not None:
            result['DataUpdateTime'] = self.data_update_time

        if self.filter_values is not None:
            result['FilterValues'] = self.filter_values

        if self.filters is not None:
            result['Filters'] = self.filters

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.has_unpublished_changes is not None:
            result['HasUnpublishedChanges'] = self.has_unpublished_changes

        if self.insight_slots is not None:
            result['InsightSlots'] = self.insight_slots

        if self.permission is not None:
            result['Permission'] = self.permission

        if self.published_version is not None:
            result['PublishedVersion'] = self.published_version

        result['Queries'] = []
        if self.queries is not None:
            for k1 in self.queries:
                result['Queries'].append(k1.to_map() if k1 else None)

        if self.refresh_interval_seconds is not None:
            result['RefreshIntervalSeconds'] = self.refresh_interval_seconds

        if self.refresh_policy is not None:
            result['RefreshPolicy'] = self.refresh_policy

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.restored_from_version is not None:
            result['RestoredFromVersion'] = self.restored_from_version

        if self.source is not None:
            result['Source'] = self.source

        if self.time_zone is not None:
            result['TimeZone'] = self.time_zone

        if self.version is not None:
            result['Version'] = self.version

        if self.view_mode is not None:
            result['ViewMode'] = self.view_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChangeOrigin') is not None:
            self.change_origin = m.get('ChangeOrigin')

        if m.get('CommitMessage') is not None:
            self.commit_message = m.get('CommitMessage')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Dashboard') is not None:
            temp_model = main_models.GetDashboardResponseBodyDashboard()
            self.dashboard = temp_model.from_map(m.get('Dashboard'))

        if m.get('DataUpdateTime') is not None:
            self.data_update_time = m.get('DataUpdateTime')

        if m.get('FilterValues') is not None:
            self.filter_values = m.get('FilterValues')

        if m.get('Filters') is not None:
            self.filters = m.get('Filters')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('HasUnpublishedChanges') is not None:
            self.has_unpublished_changes = m.get('HasUnpublishedChanges')

        if m.get('InsightSlots') is not None:
            self.insight_slots = m.get('InsightSlots')

        if m.get('Permission') is not None:
            self.permission = m.get('Permission')

        if m.get('PublishedVersion') is not None:
            self.published_version = m.get('PublishedVersion')

        self.queries = []
        if m.get('Queries') is not None:
            for k1 in m.get('Queries'):
                temp_model = main_models.GetDashboardResponseBodyQueries()
                self.queries.append(temp_model.from_map(k1))

        if m.get('RefreshIntervalSeconds') is not None:
            self.refresh_interval_seconds = m.get('RefreshIntervalSeconds')

        if m.get('RefreshPolicy') is not None:
            self.refresh_policy = m.get('RefreshPolicy')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RestoredFromVersion') is not None:
            self.restored_from_version = m.get('RestoredFromVersion')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TimeZone') is not None:
            self.time_zone = m.get('TimeZone')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('ViewMode') is not None:
            self.view_mode = m.get('ViewMode')

        return self

class GetDashboardResponseBodyQueries(DaraModel):
    def __init__(
        self,
        connector_id: str = None,
        data_update_time: int = None,
        dialect: str = None,
        execution_config: str = None,
        filter_bindings: Any = None,
        output_contract: Any = None,
        pinned_execution_id: str = None,
        pinned_finished_at: int = None,
        query_id: str = None,
        sql: str = None,
    ):
        # The data source connector ID.
        self.connector_id = connector_id
        # The data update time.
        self.data_update_time = data_update_time
        # The SQL dialect.
        self.dialect = dialect
        # The JSON string for the execution configuration.
        self.execution_config = execution_config
        # The list of filter bindings.
        self.filter_bindings = filter_bindings
        # The output contract.
        self.output_contract = output_contract
        # The pinned execution ID.
        self.pinned_execution_id = pinned_execution_id
        # The completion time of the pinned execution.
        self.pinned_finished_at = pinned_finished_at
        # The query ID.
        self.query_id = query_id
        # The SQL template for the query.
        self.sql = sql

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connector_id is not None:
            result['ConnectorId'] = self.connector_id

        if self.data_update_time is not None:
            result['DataUpdateTime'] = self.data_update_time

        if self.dialect is not None:
            result['Dialect'] = self.dialect

        if self.execution_config is not None:
            result['ExecutionConfig'] = self.execution_config

        if self.filter_bindings is not None:
            result['FilterBindings'] = self.filter_bindings

        if self.output_contract is not None:
            result['OutputContract'] = self.output_contract

        if self.pinned_execution_id is not None:
            result['PinnedExecutionId'] = self.pinned_execution_id

        if self.pinned_finished_at is not None:
            result['PinnedFinishedAt'] = self.pinned_finished_at

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.sql is not None:
            result['Sql'] = self.sql

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectorId') is not None:
            self.connector_id = m.get('ConnectorId')

        if m.get('DataUpdateTime') is not None:
            self.data_update_time = m.get('DataUpdateTime')

        if m.get('Dialect') is not None:
            self.dialect = m.get('Dialect')

        if m.get('ExecutionConfig') is not None:
            self.execution_config = m.get('ExecutionConfig')

        if m.get('FilterBindings') is not None:
            self.filter_bindings = m.get('FilterBindings')

        if m.get('OutputContract') is not None:
            self.output_contract = m.get('OutputContract')

        if m.get('PinnedExecutionId') is not None:
            self.pinned_execution_id = m.get('PinnedExecutionId')

        if m.get('PinnedFinishedAt') is not None:
            self.pinned_finished_at = m.get('PinnedFinishedAt')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('Sql') is not None:
            self.sql = m.get('Sql')

        return self

class GetDashboardResponseBodyDashboard(DaraModel):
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
        # The description of the dashboard. It can be up to 2,000 characters in length. If not set, an empty string is returned.
        self.description = description
        # The time when the dashboard was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The time when the dashboard was last modified. The value is a UNIX timestamp in milliseconds.
        self.gmt_modified = gmt_modified
        # The latest saved version number of the dashboard, which monotonically increases starting from 1.
        self.latest_version = latest_version
        # The URL name of the dashboard. It must be unique within the same tenant, contain only lowercase letters, digits, underscores, and hyphens, and be 1 to 128 characters in length.
        self.name = name
        # The permission level of the current caller for the dashboard. Valid values: OWNER (owner, including the override permission of the primary account administrator), EDIT (editable), and READ (read-only).
        self.permission = permission
        # The currently published version number. This field is not returned if the dashboard has not been published.
        self.published_version = published_version
        # The concurrency control revision of the dashboard, which is an opaque string. You must pass this value as is to ExpectedRevision when performing subsequent write operations.
        self.revision = revision
        # The temporary signed access URL for the dashboard thumbnail (WebP image, recommended size 1200×630, no pixel size limit on the server). This field is not returned if the thumbnail has not been generated. In standard metadata and list queries, the `READ` role only reads the published version, while the `OWNER` or `EDIT` role prioritizes the latest version and falls back to the published version if the image is missing. When `DashboardVersion` is specified in `GetDashboard(IncludeContent=true)`, only the target snapshot is signed (no fallback if the image is missing, and the `READ` role can only read the published version). When a thumbnail is bound in the `UpdateDashboard` response, the bound thumbnail is directly signed.
        self.thumbnail_url = thumbnail_url
        # The display title of the dashboard, which is 1 to 128 characters in length.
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

