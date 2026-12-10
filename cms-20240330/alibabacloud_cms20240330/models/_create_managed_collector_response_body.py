# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateManagedCollectorResponseBody(DaraModel):
    def __init__(
        self,
        collector_id: str = None,
        request_id: str = None,
        revision: int = None,
        status: str = None,
        validation: main_models.CreateManagedCollectorResponseBodyValidation = None,
    ):
        # The instance identity of the managed Collector. This value is returned by the create operation. Use the same instance identity for query, update, and delete operations.
        self.collector_id = collector_id
        # The unique identifier of the request. This ID is used to locate server-side requests and troubleshoot issues.
        self.request_id = request_id
        # The revision number of the instance, which indicates the instance change revision accepted by the control plane. When you update the instance, pass the current value obtained from the query operation to expectedVersion.
        self.revision = revision
        # Instance status of the instance. Valid values: Creating, Running, Updating, Failed, Deleting, and Deleted. Instance status after an operation is accepted does not indicate that the asynchronous deployment or cleanup is complete.
        self.status = status
        # The control plane dry run result. This parameter is returned only for dry run requests and does not start the Collector.
        self.validation = validation

    def validate(self):
        if self.validation:
            self.validation.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.collector_id is not None:
            result['collectorId'] = self.collector_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.revision is not None:
            result['revision'] = self.revision

        if self.status is not None:
            result['status'] = self.status

        if self.validation is not None:
            result['validation'] = self.validation.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('collectorId') is not None:
            self.collector_id = m.get('collectorId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('validation') is not None:
            temp_model = main_models.CreateManagedCollectorResponseBodyValidation()
            self.validation = temp_model.from_map(m.get('validation'))

        return self

class CreateManagedCollectorResponseBodyValidation(DaraModel):
    def __init__(
        self,
        listeners_change: bool = None,
        pod_replacement: bool = None,
        valid: bool = None,
    ):
        # Indicates whether this change involves listener adjustments for the private network receiver protocols. Valid values:
        # - true: Adjustment is required.
        # - false: Adjustment is not required.
        self.listeners_change = listeners_change
        # Indicates whether this change involves workload replacement. Valid values:
        # - true: Replacement is required.
        # - false: Replacement is not required.
        self.pod_replacement = pod_replacement
        # Indicates whether the control plane dry run is passed. A value of true indicates that the dry run is passed. The dry run does not start the Collector and does not replace the configuration compatibility verification after the target open source version is run.
        self.valid = valid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.listeners_change is not None:
            result['listenersChange'] = self.listeners_change

        if self.pod_replacement is not None:
            result['podReplacement'] = self.pod_replacement

        if self.valid is not None:
            result['valid'] = self.valid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('listenersChange') is not None:
            self.listeners_change = m.get('listenersChange')

        if m.get('podReplacement') is not None:
            self.pod_replacement = m.get('podReplacement')

        if m.get('valid') is not None:
            self.valid = m.get('valid')

        return self

