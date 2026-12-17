# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListWorkspaceAddonReleasesResponseBody(DaraModel):
    def __init__(
        self,
        next_token: str = None,
        releases: List[main_models.ListWorkspaceAddonReleasesResponseBodyReleases] = None,
        request_id: str = None,
        total: int = None,
    ):
        # The pagination token for the next page. An empty value indicates that no more pages are available. The example shows only the format. Do not construct the value.
        self.next_token = next_token
        # The add-on releases on the current page. To query the next page, use the nextToken value in the response.
        self.releases = releases
        # The unique identifier of the request, which is used to locate server-side requests and troubleshoot issues.
        self.request_id = request_id
        # The total number of releases that meet the query conditions, including those on subsequent pages that have not been returned.
        self.total = total

    def validate(self):
        if self.releases:
            for v1 in self.releases:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.next_token is not None:
            result['nextToken'] = self.next_token

        result['releases'] = []
        if self.releases is not None:
            for k1 in self.releases:
                result['releases'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        self.releases = []
        if m.get('releases') is not None:
            for k1 in m.get('releases'):
                temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleases()
                self.releases.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListWorkspaceAddonReleasesResponseBodyReleases(DaraModel):
    def __init__(
        self,
        addon_name: str = None,
        entity_group_id: str = None,
        entity_queries: List[main_models.ListWorkspaceAddonReleasesResponseBodyReleasesEntityQueries] = None,
        env_type: str = None,
        policy_id: str = None,
        region_id: str = None,
        release_id: str = None,
        release_name: str = None,
        status: str = None,
        storages: List[main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStorages] = None,
        workspace: str = None,
    ):
        # The name of the add-on installed by this release.
        self.addon_name = addon_name
        # The ID of the entity group used by this release to deliver data. The primary release and sub-releases installed in the same batch share this entity group.
        self.entity_group_id = entity_group_id
        # The statements used to query the workspace EntityStore and retrieve connected entities. Only queries that match the entity type bound to the add-on in the current environment are retained. This field is empty if no type is bound or the group does not contain this type.
        self.entity_queries = entity_queries
        # The environment type to which this release belongs, which is the same as the envType in the request.
        self.env_type = env_type
        # The ID of the integration policy used to install this release.
        self.policy_id = policy_id
        # The region where the release resides, which is the same as the endpoint region of this request.
        self.region_id = region_id
        # The unique identifier of the add-on release.
        self.release_id = release_id
        # The name of the add-on release.
        self.release_name = release_name
        # The installation result. Ready indicates that the release is ready. NotReady indicates that the release is not ready.
        self.status = status
        # The storage instances associated with this release.
        self.storages = storages
        # The name of the workspace to which this release belongs.
        self.workspace = workspace

    def validate(self):
        if self.entity_queries:
            for v1 in self.entity_queries:
                 if v1:
                    v1.validate()
        if self.storages:
            for v1 in self.storages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addon_name is not None:
            result['addonName'] = self.addon_name

        if self.entity_group_id is not None:
            result['entityGroupId'] = self.entity_group_id

        result['entityQueries'] = []
        if self.entity_queries is not None:
            for k1 in self.entity_queries:
                result['entityQueries'].append(k1.to_map() if k1 else None)

        if self.env_type is not None:
            result['envType'] = self.env_type

        if self.policy_id is not None:
            result['policyId'] = self.policy_id

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.release_id is not None:
            result['releaseId'] = self.release_id

        if self.release_name is not None:
            result['releaseName'] = self.release_name

        if self.status is not None:
            result['status'] = self.status

        result['storages'] = []
        if self.storages is not None:
            for k1 in self.storages:
                result['storages'].append(k1.to_map() if k1 else None)

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addonName') is not None:
            self.addon_name = m.get('addonName')

        if m.get('entityGroupId') is not None:
            self.entity_group_id = m.get('entityGroupId')

        self.entity_queries = []
        if m.get('entityQueries') is not None:
            for k1 in m.get('entityQueries'):
                temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleasesEntityQueries()
                self.entity_queries.append(temp_model.from_map(k1))

        if m.get('envType') is not None:
            self.env_type = m.get('envType')

        if m.get('policyId') is not None:
            self.policy_id = m.get('policyId')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('releaseId') is not None:
            self.release_id = m.get('releaseId')

        if m.get('releaseName') is not None:
            self.release_name = m.get('releaseName')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.storages = []
        if m.get('storages') is not None:
            for k1 in m.get('storages'):
                temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStorages()
                self.storages.append(temp_model.from_map(k1))

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ListWorkspaceAddonReleasesResponseBodyReleasesStorages(DaraModel):
    def __init__(
        self,
        api_version: str = None,
        kind: str = None,
        metadata: main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesMetadata = None,
        spec: main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesSpec = None,
        status: main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesStatus = None,
    ):
        # The API version of the storage resource.
        self.api_version = api_version
        # The kind of the storage resource. The value is fixed as StorageRequirement.
        self.kind = kind
        # The name and namespace of the storage resource.
        self.metadata = metadata
        # The expected storage type, sharing scope, region, and instance.
        self.spec = spec
        # The actual status of the storage instance, including the instance ID, project, and access endpoints.
        self.status = status

    def validate(self):
        if self.metadata:
            self.metadata.validate()
        if self.spec:
            self.spec.validate()
        if self.status:
            self.status.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_version is not None:
            result['apiVersion'] = self.api_version

        if self.kind is not None:
            result['kind'] = self.kind

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.spec is not None:
            result['spec'] = self.spec.to_map()

        if self.status is not None:
            result['status'] = self.status.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiVersion') is not None:
            self.api_version = m.get('apiVersion')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('metadata') is not None:
            temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('spec') is not None:
            temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesSpec()
            self.spec = temp_model.from_map(m.get('spec'))

        if m.get('status') is not None:
            temp_model = main_models.ListWorkspaceAddonReleasesResponseBodyReleasesStoragesStatus()
            self.status = temp_model.from_map(m.get('status'))

        return self

class ListWorkspaceAddonReleasesResponseBodyReleasesStoragesStatus(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        inter_url: str = None,
        intra_url: str = None,
        name: str = None,
        project: str = None,
        prom_metric_store: str = None,
        region: str = None,
        storage_type: str = None,
        workspace: str = None,
    ):
        # The actual storage instance ID. For the Prometheus type, this is the Prometheus instance ID.
        self.instance_id = instance_id
        # The public network access endpoint of the storage instance.
        self.inter_url = inter_url
        # The internal network access endpoint of the storage instance.
        self.intra_url = intra_url
        # The name of the storage status record.
        self.name = name
        # The actual project to which data is written.
        self.project = project
        # The name of the Prometheus metric store. This field is empty for non-Prometheus storage.
        self.prom_metric_store = prom_metric_store
        # The region where the actual storage instance resides.
        self.region = region
        # The actual storage type, which uses the same set of values as spec.storageType.
        self.storage_type = storage_type
        # The name of the workspace to which the actual storage belongs.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.inter_url is not None:
            result['interURL'] = self.inter_url

        if self.intra_url is not None:
            result['intraURL'] = self.intra_url

        if self.name is not None:
            result['name'] = self.name

        if self.project is not None:
            result['project'] = self.project

        if self.prom_metric_store is not None:
            result['promMetricStore'] = self.prom_metric_store

        if self.region is not None:
            result['region'] = self.region

        if self.storage_type is not None:
            result['storageType'] = self.storage_type

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('interURL') is not None:
            self.inter_url = m.get('interURL')

        if m.get('intraURL') is not None:
            self.intra_url = m.get('intraURL')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('promMetricStore') is not None:
            self.prom_metric_store = m.get('promMetricStore')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ListWorkspaceAddonReleasesResponseBodyReleasesStoragesSpec(DaraModel):
    def __init__(
        self,
        entity_id: str = None,
        instance: str = None,
        instance_name: str = None,
        project: str = None,
        region: str = None,
        share_scope: str = None,
        storage_type: str = None,
        user_id: str = None,
        workspace: str = None,
    ):
        # The entity ID when narrowed down to a single entity. This field is empty if no entity is specified.
        self.entity_id = entity_id
        # The specified storage instance. For the Prometheus type, this is the Prometheus instance ID. For the log type, this is the LogStore name.
        self.instance = instance
        # The display name of the storage instance.
        self.instance_name = instance_name
        # The project to which the logs or metrics belong.
        self.project = project
        # The region where the storage instance resides.
        self.region = region
        # The sharing scope of the storage. Valid values: Environment, Region, Workspace, and Custom. Policy and Environment are both shared at the environment level.
        self.share_scope = share_scope
        # The storage type. Common values include Prometheus, LogStore, TraceStore, EventStore, EntityStore, ApmStore, and PrometheusCluster.
        self.storage_type = storage_type
        # The ID of the Alibaba Cloud account to which the storage belongs.
        self.user_id = user_id
        # The name of the workspace to which the storage belongs.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_id is not None:
            result['entityId'] = self.entity_id

        if self.instance is not None:
            result['instance'] = self.instance

        if self.instance_name is not None:
            result['instanceName'] = self.instance_name

        if self.project is not None:
            result['project'] = self.project

        if self.region is not None:
            result['region'] = self.region

        if self.share_scope is not None:
            result['shareScope'] = self.share_scope

        if self.storage_type is not None:
            result['storageType'] = self.storage_type

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entityId') is not None:
            self.entity_id = m.get('entityId')

        if m.get('instance') is not None:
            self.instance = m.get('instance')

        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('shareScope') is not None:
            self.share_scope = m.get('shareScope')

        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ListWorkspaceAddonReleasesResponseBodyReleasesStoragesMetadata(DaraModel):
    def __init__(
        self,
        name: str = None,
        namespace: str = None,
    ):
        # The name of the storage resource.
        self.name = name
        # The namespace of the storage resource.
        self.namespace = namespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.namespace is not None:
            result['namespace'] = self.namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        return self

class ListWorkspaceAddonReleasesResponseBodyReleasesEntityQueries(DaraModel):
    def __init__(
        self,
        entity_type: str = None,
        spl: str = None,
    ):
        # The cloud service entity type corresponding to this query, which is the same as the entity type bound to the add-on in the current environment.
        self.entity_type = entity_type
        # The Search Processing Language (SPL) query for this entity type. Filter conditions are retained in this statement.
        self.spl = spl

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_type is not None:
            result['entityType'] = self.entity_type

        if self.spl is not None:
            result['spl'] = self.spl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entityType') is not None:
            self.entity_type = m.get('entityType')

        if m.get('spl') is not None:
            self.spl = m.get('spl')

        return self

