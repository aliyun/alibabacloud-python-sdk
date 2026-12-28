# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class DescribeCloneNamespaceResponseBody(DaraModel):
    def __init__(
        self,
        clone_namespaces: List[main_models.DescribeCloneNamespaceResponseBodyCloneNamespaces] = None,
        page_index: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
        total_page: int = None,
    ):
        # The list of project namespace cloning records.
        self.clone_namespaces = clone_namespaces
        # The current page number.
        self.page_index = page_index
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records.
        self.total_count = total_count
        # The total number of pages.
        self.total_page = total_page

    def validate(self):
        if self.clone_namespaces:
            for v1 in self.clone_namespaces:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CloneNamespaces'] = []
        if self.clone_namespaces is not None:
            for k1 in self.clone_namespaces:
                result['CloneNamespaces'].append(k1.to_map() if k1 else None)

        if self.page_index is not None:
            result['PageIndex'] = self.page_index

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.total_page is not None:
            result['TotalPage'] = self.total_page

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.clone_namespaces = []
        if m.get('CloneNamespaces') is not None:
            for k1 in m.get('CloneNamespaces'):
                temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespaces()
                self.clone_namespaces.append(temp_model.from_map(k1))

        if m.get('PageIndex') is not None:
            self.page_index = m.get('PageIndex')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('TotalPage') is not None:
            self.total_page = m.get('TotalPage')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespaces(DaraModel):
    def __init__(
        self,
        failure: str = None,
        namespace_clone_conf: main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneConf = None,
        namespace_clone_context: main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContext = None,
        namespace_clone_id: str = None,
        namespace_clone_progress: List[main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgress] = None,
        source_instance_id: str = None,
        source_instance_name: str = None,
        source_namespace: str = None,
        source_workspace: str = None,
        state: str = None,
        status: str = None,
        target_instance_id: str = None,
        target_instance_name: str = None,
        target_namespace: str = None,
        target_workspace: str = None,
    ):
        # The reason for the cloning failure.
        self.failure = failure
        # The project namespace cloning configuration.
        self.namespace_clone_conf = namespace_clone_conf
        # The renaming and job status information during the cloning process.
        self.namespace_clone_context = namespace_clone_context
        # The ID of the project namespace cloning record.
        self.namespace_clone_id = namespace_clone_id
        # The cloning progress for each resource kind.
        self.namespace_clone_progress = namespace_clone_progress
        # The instance ID of the source workspace.
        self.source_instance_id = source_instance_id
        # The name of the source workspace.
        self.source_instance_name = source_instance_name
        # The name of the source project namespace.
        self.source_namespace = source_namespace
        # The ID of the source workspace.
        self.source_workspace = source_workspace
        # The expected state.
        self.state = state
        # The current status.
        self.status = status
        # The instance ID of the target workspace.
        self.target_instance_id = target_instance_id
        # The name of the target workspace.
        self.target_instance_name = target_instance_name
        # The name of the target project namespace.
        self.target_namespace = target_namespace
        # The ID of the target workspace.
        self.target_workspace = target_workspace

    def validate(self):
        if self.namespace_clone_conf:
            self.namespace_clone_conf.validate()
        if self.namespace_clone_context:
            self.namespace_clone_context.validate()
        if self.namespace_clone_progress:
            for v1 in self.namespace_clone_progress:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failure is not None:
            result['Failure'] = self.failure

        if self.namespace_clone_conf is not None:
            result['NamespaceCloneConf'] = self.namespace_clone_conf.to_map()

        if self.namespace_clone_context is not None:
            result['NamespaceCloneContext'] = self.namespace_clone_context.to_map()

        if self.namespace_clone_id is not None:
            result['NamespaceCloneId'] = self.namespace_clone_id

        result['NamespaceCloneProgress'] = []
        if self.namespace_clone_progress is not None:
            for k1 in self.namespace_clone_progress:
                result['NamespaceCloneProgress'].append(k1.to_map() if k1 else None)

        if self.source_instance_id is not None:
            result['SourceInstanceId'] = self.source_instance_id

        if self.source_instance_name is not None:
            result['SourceInstanceName'] = self.source_instance_name

        if self.source_namespace is not None:
            result['SourceNamespace'] = self.source_namespace

        if self.source_workspace is not None:
            result['SourceWorkspace'] = self.source_workspace

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        if self.target_instance_id is not None:
            result['TargetInstanceId'] = self.target_instance_id

        if self.target_instance_name is not None:
            result['TargetInstanceName'] = self.target_instance_name

        if self.target_namespace is not None:
            result['TargetNamespace'] = self.target_namespace

        if self.target_workspace is not None:
            result['TargetWorkspace'] = self.target_workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Failure') is not None:
            self.failure = m.get('Failure')

        if m.get('NamespaceCloneConf') is not None:
            temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneConf()
            self.namespace_clone_conf = temp_model.from_map(m.get('NamespaceCloneConf'))

        if m.get('NamespaceCloneContext') is not None:
            temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContext()
            self.namespace_clone_context = temp_model.from_map(m.get('NamespaceCloneContext'))

        if m.get('NamespaceCloneId') is not None:
            self.namespace_clone_id = m.get('NamespaceCloneId')

        self.namespace_clone_progress = []
        if m.get('NamespaceCloneProgress') is not None:
            for k1 in m.get('NamespaceCloneProgress'):
                temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgress()
                self.namespace_clone_progress.append(temp_model.from_map(k1))

        if m.get('SourceInstanceId') is not None:
            self.source_instance_id = m.get('SourceInstanceId')

        if m.get('SourceInstanceName') is not None:
            self.source_instance_name = m.get('SourceInstanceName')

        if m.get('SourceNamespace') is not None:
            self.source_namespace = m.get('SourceNamespace')

        if m.get('SourceWorkspace') is not None:
            self.source_workspace = m.get('SourceWorkspace')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetInstanceId') is not None:
            self.target_instance_id = m.get('TargetInstanceId')

        if m.get('TargetInstanceName') is not None:
            self.target_instance_name = m.get('TargetInstanceName')

        if m.get('TargetNamespace') is not None:
            self.target_namespace = m.get('TargetNamespace')

        if m.get('TargetWorkspace') is not None:
            self.target_workspace = m.get('TargetWorkspace')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgress(DaraModel):
    def __init__(
        self,
        clone_progress: main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgressCloneProgress = None,
        resource_kind: str = None,
    ):
        # The cloning statistics for the resource kind.
        self.clone_progress = clone_progress
        # The resource kind.
        self.resource_kind = resource_kind

    def validate(self):
        if self.clone_progress:
            self.clone_progress.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clone_progress is not None:
            result['CloneProgress'] = self.clone_progress.to_map()

        if self.resource_kind is not None:
            result['ResourceKind'] = self.resource_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloneProgress') is not None:
            temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgressCloneProgress()
            self.clone_progress = temp_model.from_map(m.get('CloneProgress'))

        if m.get('ResourceKind') is not None:
            self.resource_kind = m.get('ResourceKind')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneProgressCloneProgress(DaraModel):
    def __init__(
        self,
        failed: int = None,
        failures: Dict[str, str] = None,
        success: int = None,
        total: int = None,
    ):
        # The resource count of resources that failed to clone.
        self.failed = failed
        # The details of cloning failures.
        self.failures = failures
        # The resource count of successfully cloned resources.
        self.success = success
        # The total number of resources for the resource kind.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed is not None:
            result['Failed'] = self.failed

        if self.failures is not None:
            result['Failures'] = self.failures

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Failed') is not None:
            self.failed = m.get('Failed')

        if m.get('Failures') is not None:
            self.failures = m.get('Failures')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContext(DaraModel):
    def __init__(
        self,
        renamed_meta_data: Dict[str, List[main_models.CloneNamespacesNamespaceCloneContextRenamedMetaDataValue]] = None,
        state_clone_context: main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContext = None,
    ):
        # The metadata renaming records.
        self.renamed_meta_data = renamed_meta_data
        # The job information for stateful and stateless cloning.
        self.state_clone_context = state_clone_context

    def validate(self):
        if self.renamed_meta_data:
            for v1 in self.renamed_meta_data.values():
                for v2 in v1:
                     if v2:
                        v2.validate()
        if self.state_clone_context:
            self.state_clone_context.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['RenamedMetaData'] = {}
        if self.renamed_meta_data is not None:
            for k1, v1 in self.renamed_meta_data.items():
                l1 = []
                for k2 in v1:
                    l1.append(k2.to_map() if k2 else None)
                result['RenamedMetaData'][k1] = l1

        if self.state_clone_context is not None:
            result['StateCloneContext'] = self.state_clone_context.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.renamed_meta_data = {}
        if m.get('RenamedMetaData') is not None:
            for k1, v1 in m.get('RenamedMetaData').items():
                l1 = []
                for k2 in v1:
                    temp_model = main_models.CloneNamespacesNamespaceCloneContextRenamedMetaDataValue()
                    l1.append(temp_model.from_map(k2))
                self.renamed_meta_data[k1] = l1

        if m.get('StateCloneContext') is not None:
            temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContext()
            self.state_clone_context = temp_model.from_map(m.get('StateCloneContext'))

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContext(DaraModel):
    def __init__(
        self,
        deployments_with_state: List[main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithState] = None,
        deployments_without_state: List[main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithoutState] = None,
    ):
        # The list of jobs cloned with state.
        self.deployments_with_state = deployments_with_state
        # The list of jobs cloned without state.
        self.deployments_without_state = deployments_without_state

    def validate(self):
        if self.deployments_with_state:
            for v1 in self.deployments_with_state:
                 if v1:
                    v1.validate()
        if self.deployments_without_state:
            for v1 in self.deployments_without_state:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DeploymentsWithState'] = []
        if self.deployments_with_state is not None:
            for k1 in self.deployments_with_state:
                result['DeploymentsWithState'].append(k1.to_map() if k1 else None)

        result['DeploymentsWithoutState'] = []
        if self.deployments_without_state is not None:
            for k1 in self.deployments_without_state:
                result['DeploymentsWithoutState'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.deployments_with_state = []
        if m.get('DeploymentsWithState') is not None:
            for k1 in m.get('DeploymentsWithState'):
                temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithState()
                self.deployments_with_state.append(temp_model.from_map(k1))

        self.deployments_without_state = []
        if m.get('DeploymentsWithoutState') is not None:
            for k1 in m.get('DeploymentsWithoutState'):
                temp_model = main_models.DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithoutState()
                self.deployments_without_state.append(temp_model.from_map(k1))

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithoutState(DaraModel):
    def __init__(
        self,
        target_id: str = None,
        target_name: str = None,
    ):
        # The ID of the job in the target project namespace.
        self.target_id = target_id
        # The name of the job in the target project namespace.
        self.target_name = target_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneContextStateCloneContextDeploymentsWithState(DaraModel):
    def __init__(
        self,
        target_id: str = None,
        target_name: str = None,
    ):
        # The ID of the job in the target project namespace.
        self.target_id = target_id
        # The name of the job in the target project namespace.
        self.target_name = target_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        return self

class DescribeCloneNamespaceResponseBodyCloneNamespacesNamespaceCloneConf(DaraModel):
    def __init__(
        self,
        clone_deployment_with_state: bool = None,
        clone_type: str = None,
        clone_version: str = None,
        error_handling_mode: str = None,
        selected_clone_types: List[str] = None,
        storage_type: str = None,
    ):
        # Specifies whether to clone streaming jobs with state.
        self.clone_deployment_with_state = clone_deployment_with_state
        # The cloning type.
        self.clone_type = clone_type
        # The version identifier in the cloning configuration.
        self.clone_version = clone_version
        # The error handling policy for cloning failures.
        self.error_handling_mode = error_handling_mode
        # The list of selected resource types to clone.
        self.selected_clone_types = selected_clone_types
        # The storage type.
        self.storage_type = storage_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clone_deployment_with_state is not None:
            result['CloneDeploymentWithState'] = self.clone_deployment_with_state

        if self.clone_type is not None:
            result['CloneType'] = self.clone_type

        if self.clone_version is not None:
            result['CloneVersion'] = self.clone_version

        if self.error_handling_mode is not None:
            result['ErrorHandlingMode'] = self.error_handling_mode

        if self.selected_clone_types is not None:
            result['SelectedCloneTypes'] = self.selected_clone_types

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloneDeploymentWithState') is not None:
            self.clone_deployment_with_state = m.get('CloneDeploymentWithState')

        if m.get('CloneType') is not None:
            self.clone_type = m.get('CloneType')

        if m.get('CloneVersion') is not None:
            self.clone_version = m.get('CloneVersion')

        if m.get('ErrorHandlingMode') is not None:
            self.error_handling_mode = m.get('ErrorHandlingMode')

        if m.get('SelectedCloneTypes') is not None:
            self.selected_clone_types = m.get('SelectedCloneTypes')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        return self

