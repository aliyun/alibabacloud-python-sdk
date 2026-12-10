# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class ModifyAIDBClusterModelResponseBody(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        environment_variable_removals: List[str] = None,
        environment_variable_upserts: Dict[str, str] = None,
        head_diffs: List[main_models.ModifyAIDBClusterModelResponseBodyHeadDiffs] = None,
        model_type: str = None,
        preserve_head_pod: bool = None,
        preview_summary: List[str] = None,
        request_id: str = None,
        served_model_name_changed: bool = None,
        target_model_name: str = None,
        target_oss_path: str = None,
        task_id: int = None,
        total_batches: int = None,
        total_msds: int = None,
        update_strategy: str = None,
        warnings: List[str] = None,
        worker_diffs: List[main_models.ModifyAIDBClusterModelResponseBodyWorkerDiffs] = None,
    ):
        # Indicates whether the request is a dry run.
        self.dry_run = dry_run
        # The list of container environment variable names removed in this change.
        self.environment_variable_removals = environment_variable_removals
        # The container environment variables added or updated in this change. The key is the variable name.
        self.environment_variable_upserts = environment_variable_upserts
        # The list of fields changed in the head component in this update.
        self.head_diffs = head_diffs
        # The model type of the instance.
        self.model_type = model_type
        # Indicates whether the existing head pod is preserved in this update.
        self.preserve_head_pod = preserve_head_pod
        # The preview summary segments. This parameter is returned only when DryRun is set to true. The segments are displayed in the order they are returned.
        self.preview_summary = preview_summary
        # The request ID.
        self.request_id = request_id
        # Indicates whether the client-facing invocation name is modified in this change.
        self.served_model_name_changed = served_model_name_changed
        # The resolved name of the target model.
        self.target_model_name = target_model_name
        # The resolved target OSS path.
        self.target_oss_path = target_oss_path
        # The ID of the asynchronous task. This value is empty when DryRun is set to true.
        self.task_id = task_id
        # The number of change batches.
        self.total_batches = total_batches
        # The number of affected model service instances.
        self.total_msds = total_msds
        # The strategy used for this model update.
        self.update_strategy = update_strategy
        # The change warnings returned by the upstream service. The caller must display these warnings.
        self.warnings = warnings
        # The list of fields changed in the worker component in this update.
        self.worker_diffs = worker_diffs

    def validate(self):
        if self.head_diffs:
            for v1 in self.head_diffs:
                 if v1:
                    v1.validate()
        if self.worker_diffs:
            for v1 in self.worker_diffs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.environment_variable_removals is not None:
            result['EnvironmentVariableRemovals'] = self.environment_variable_removals

        if self.environment_variable_upserts is not None:
            result['EnvironmentVariableUpserts'] = self.environment_variable_upserts

        result['HeadDiffs'] = []
        if self.head_diffs is not None:
            for k1 in self.head_diffs:
                result['HeadDiffs'].append(k1.to_map() if k1 else None)

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.preserve_head_pod is not None:
            result['PreserveHeadPod'] = self.preserve_head_pod

        if self.preview_summary is not None:
            result['PreviewSummary'] = self.preview_summary

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.served_model_name_changed is not None:
            result['ServedModelNameChanged'] = self.served_model_name_changed

        if self.target_model_name is not None:
            result['TargetModelName'] = self.target_model_name

        if self.target_oss_path is not None:
            result['TargetOssPath'] = self.target_oss_path

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_batches is not None:
            result['TotalBatches'] = self.total_batches

        if self.total_msds is not None:
            result['TotalMsds'] = self.total_msds

        if self.update_strategy is not None:
            result['UpdateStrategy'] = self.update_strategy

        if self.warnings is not None:
            result['Warnings'] = self.warnings

        result['WorkerDiffs'] = []
        if self.worker_diffs is not None:
            for k1 in self.worker_diffs:
                result['WorkerDiffs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EnvironmentVariableRemovals') is not None:
            self.environment_variable_removals = m.get('EnvironmentVariableRemovals')

        if m.get('EnvironmentVariableUpserts') is not None:
            self.environment_variable_upserts = m.get('EnvironmentVariableUpserts')

        self.head_diffs = []
        if m.get('HeadDiffs') is not None:
            for k1 in m.get('HeadDiffs'):
                temp_model = main_models.ModifyAIDBClusterModelResponseBodyHeadDiffs()
                self.head_diffs.append(temp_model.from_map(k1))

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('PreserveHeadPod') is not None:
            self.preserve_head_pod = m.get('PreserveHeadPod')

        if m.get('PreviewSummary') is not None:
            self.preview_summary = m.get('PreviewSummary')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ServedModelNameChanged') is not None:
            self.served_model_name_changed = m.get('ServedModelNameChanged')

        if m.get('TargetModelName') is not None:
            self.target_model_name = m.get('TargetModelName')

        if m.get('TargetOssPath') is not None:
            self.target_oss_path = m.get('TargetOssPath')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalBatches') is not None:
            self.total_batches = m.get('TotalBatches')

        if m.get('TotalMsds') is not None:
            self.total_msds = m.get('TotalMsds')

        if m.get('UpdateStrategy') is not None:
            self.update_strategy = m.get('UpdateStrategy')

        if m.get('Warnings') is not None:
            self.warnings = m.get('Warnings')

        self.worker_diffs = []
        if m.get('WorkerDiffs') is not None:
            for k1 in m.get('WorkerDiffs'):
                temp_model = main_models.ModifyAIDBClusterModelResponseBodyWorkerDiffs()
                self.worker_diffs.append(temp_model.from_map(k1))

        return self

class ModifyAIDBClusterModelResponseBodyWorkerDiffs(DaraModel):
    def __init__(
        self,
        field: str = None,
        new_value: str = None,
        old_value: str = None,
    ):
        # The name of the changed field.
        self.field = field
        # The field value after the change.
        self.new_value = new_value
        # The field value before the change.
        self.old_value = old_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        if self.new_value is not None:
            result['NewValue'] = self.new_value

        if self.old_value is not None:
            result['OldValue'] = self.old_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('NewValue') is not None:
            self.new_value = m.get('NewValue')

        if m.get('OldValue') is not None:
            self.old_value = m.get('OldValue')

        return self

class ModifyAIDBClusterModelResponseBodyHeadDiffs(DaraModel):
    def __init__(
        self,
        field: str = None,
        new_value: str = None,
        old_value: str = None,
    ):
        # The name of the changed field.
        self.field = field
        # The field value after the change.
        self.new_value = new_value
        # The field value before the change.
        self.old_value = old_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        if self.new_value is not None:
            result['NewValue'] = self.new_value

        if self.old_value is not None:
            result['OldValue'] = self.old_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('NewValue') is not None:
            self.new_value = m.get('NewValue')

        if m.get('OldValue') is not None:
            self.old_value = m.get('OldValue')

        return self

