# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeInstanceResponseBody(DaraModel):
    def __init__(
        self,
        ability_type: str = None,
        applicable_operations: List[str] = None,
        concurrency: int = None,
        description: str = None,
        instance_id: str = None,
        max_available_concurrency: int = None,
        modify_time: int = None,
        modify_user_name: str = None,
        name: str = None,
        nlu_service_params_json: str = None,
        request_id: str = None,
        shared_concurrency_enabled: bool = None,
        shared_hybrid_concurrency_enabled: bool = None,
        status: str = None,
        union_instance_id: str = None,
        union_source: str = None,
    ):
        # The capability type of the instance.<br>Valid values:<br>- DEFAULT: All capabilities.<br>- VOICE_ONLY: Voice capabilities only, excluding dialog intervention.
        self.ability_type = ability_type
        # The list of applicable operations.
        self.applicable_operations = applicable_operations
        # The instance concurrency.
        self.concurrency = concurrency
        # The description.
        self.description = description
        # The instance ID.
        self.instance_id = instance_id
        # The configured concurrency upper limit of the navigation instance. This value equals the sum of the guaranteed concurrency, valid subscribed shared concurrency, and valid hybrid shared concurrency, and does not represent the real-time remaining concurrency. A value of -1 is returned when the parent concurrency configuration is insufficient to cover the configured guaranteed concurrency.
        self.max_available_concurrency = max_available_concurrency
        # The update time.
        self.modify_time = modify_time
        # The updater.
        self.modify_user_name = modify_user_name
        # The instance name.
        self.name = name
        # The natural language understanding (NLU) service parameters, represented as a JSON object string. The specific content corresponds to the service type used.
        self.nlu_service_params_json = nlu_service_params_json
        # The request ID.
        self.request_id = request_id
        # Specifies whether the navigation instance is allowed to use the subscribed shared concurrency of the associated Cloud Call Center instance. Valid values: true: Allowed. false: Not allowed.
        self.shared_concurrency_enabled = shared_concurrency_enabled
        # Specifies whether the navigation instance is allowed to use hybrid billing shared concurrency. A value of true is returned only when the tenant uses the hybrid billing mode and both the associated Cloud Call Center instance and the navigation instance have hybrid sharing enabled. Otherwise, false is returned.
        self.shared_hybrid_concurrency_enabled = shared_hybrid_concurrency_enabled
        # The status.
        self.status = status
        # The ID of the associated source instance.
        self.union_instance_id = union_instance_id
        # The source of the associated instance.
        self.union_source = union_source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ability_type is not None:
            result['AbilityType'] = self.ability_type

        if self.applicable_operations is not None:
            result['ApplicableOperations'] = self.applicable_operations

        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency

        if self.description is not None:
            result['Description'] = self.description

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.max_available_concurrency is not None:
            result['MaxAvailableConcurrency'] = self.max_available_concurrency

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.modify_user_name is not None:
            result['ModifyUserName'] = self.modify_user_name

        if self.name is not None:
            result['Name'] = self.name

        if self.nlu_service_params_json is not None:
            result['NluServiceParamsJson'] = self.nlu_service_params_json

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.shared_concurrency_enabled is not None:
            result['SharedConcurrencyEnabled'] = self.shared_concurrency_enabled

        if self.shared_hybrid_concurrency_enabled is not None:
            result['SharedHybridConcurrencyEnabled'] = self.shared_hybrid_concurrency_enabled

        if self.status is not None:
            result['Status'] = self.status

        if self.union_instance_id is not None:
            result['UnionInstanceId'] = self.union_instance_id

        if self.union_source is not None:
            result['UnionSource'] = self.union_source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AbilityType') is not None:
            self.ability_type = m.get('AbilityType')

        if m.get('ApplicableOperations') is not None:
            self.applicable_operations = m.get('ApplicableOperations')

        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxAvailableConcurrency') is not None:
            self.max_available_concurrency = m.get('MaxAvailableConcurrency')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('ModifyUserName') is not None:
            self.modify_user_name = m.get('ModifyUserName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NluServiceParamsJson') is not None:
            self.nlu_service_params_json = m.get('NluServiceParamsJson')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SharedConcurrencyEnabled') is not None:
            self.shared_concurrency_enabled = m.get('SharedConcurrencyEnabled')

        if m.get('SharedHybridConcurrencyEnabled') is not None:
            self.shared_hybrid_concurrency_enabled = m.get('SharedHybridConcurrencyEnabled')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UnionInstanceId') is not None:
            self.union_instance_id = m.get('UnionInstanceId')

        if m.get('UnionSource') is not None:
            self.union_source = m.get('UnionSource')

        return self

