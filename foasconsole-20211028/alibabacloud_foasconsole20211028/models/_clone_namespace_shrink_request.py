# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloneNamespaceShrinkRequest(DaraModel):
    def __init__(
        self,
        clone_deployment_with_state: bool = None,
        clone_type: str = None,
        clone_version: str = None,
        deployment_clone_type: str = None,
        deployment_ids_shrink: str = None,
        error_handling_mode: str = None,
        region: str = None,
        running_stream_deployment_clone_mode: str = None,
        selected_clone_types_shrink: str = None,
        source_instance_id: str = None,
        source_namespace: str = None,
        target_instance_id: str = None,
        target_namespace: str = None,
    ):
        # Specifies whether to clone stream jobs with state.
        self.clone_deployment_with_state = clone_deployment_with_state
        # The clone type.
        self.clone_type = clone_type
        # The version identifier in the clone configuration.
        self.clone_version = clone_version
        # The deployment clone type. Valid values: ALL, PART.
        self.deployment_clone_type = deployment_clone_type
        # The IDs of the deployed jobs to clone.
        self.deployment_ids_shrink = deployment_ids_shrink
        # The error handling policy for cloning failures.
        self.error_handling_mode = error_handling_mode
        # The region ID of the source and destination workspaces.
        # 
        # This parameter is required.
        self.region = region
        # The clone mode for running stream jobs. Valid values: SKIP, DO_NOT_SKIP.
        self.running_stream_deployment_clone_mode = running_stream_deployment_clone_mode
        # The list of resource types selected for cloning.
        self.selected_clone_types_shrink = selected_clone_types_shrink
        # The ID of the source workspace.
        # 
        # This parameter is required.
        self.source_instance_id = source_instance_id
        # The name of the source project.
        # 
        # This parameter is required.
        self.source_namespace = source_namespace
        # The ID of the destination workspace.
        # 
        # This parameter is required.
        self.target_instance_id = target_instance_id
        # The name of the destination project.
        # 
        # This parameter is required.
        self.target_namespace = target_namespace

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

        if self.deployment_clone_type is not None:
            result['DeploymentCloneType'] = self.deployment_clone_type

        if self.deployment_ids_shrink is not None:
            result['DeploymentIds'] = self.deployment_ids_shrink

        if self.error_handling_mode is not None:
            result['ErrorHandlingMode'] = self.error_handling_mode

        if self.region is not None:
            result['Region'] = self.region

        if self.running_stream_deployment_clone_mode is not None:
            result['RunningStreamDeploymentCloneMode'] = self.running_stream_deployment_clone_mode

        if self.selected_clone_types_shrink is not None:
            result['SelectedCloneTypes'] = self.selected_clone_types_shrink

        if self.source_instance_id is not None:
            result['SourceInstanceId'] = self.source_instance_id

        if self.source_namespace is not None:
            result['SourceNamespace'] = self.source_namespace

        if self.target_instance_id is not None:
            result['TargetInstanceId'] = self.target_instance_id

        if self.target_namespace is not None:
            result['TargetNamespace'] = self.target_namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloneDeploymentWithState') is not None:
            self.clone_deployment_with_state = m.get('CloneDeploymentWithState')

        if m.get('CloneType') is not None:
            self.clone_type = m.get('CloneType')

        if m.get('CloneVersion') is not None:
            self.clone_version = m.get('CloneVersion')

        if m.get('DeploymentCloneType') is not None:
            self.deployment_clone_type = m.get('DeploymentCloneType')

        if m.get('DeploymentIds') is not None:
            self.deployment_ids_shrink = m.get('DeploymentIds')

        if m.get('ErrorHandlingMode') is not None:
            self.error_handling_mode = m.get('ErrorHandlingMode')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RunningStreamDeploymentCloneMode') is not None:
            self.running_stream_deployment_clone_mode = m.get('RunningStreamDeploymentCloneMode')

        if m.get('SelectedCloneTypes') is not None:
            self.selected_clone_types_shrink = m.get('SelectedCloneTypes')

        if m.get('SourceInstanceId') is not None:
            self.source_instance_id = m.get('SourceInstanceId')

        if m.get('SourceNamespace') is not None:
            self.source_namespace = m.get('SourceNamespace')

        if m.get('TargetInstanceId') is not None:
            self.target_instance_id = m.get('TargetInstanceId')

        if m.get('TargetNamespace') is not None:
            self.target_namespace = m.get('TargetNamespace')

        return self

