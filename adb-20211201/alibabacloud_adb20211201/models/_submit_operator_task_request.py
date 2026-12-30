# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitOperatorTaskRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        idempotency_key: str = None,
        inputs: str = None,
        operator: str = None,
        output: str = None,
        parameters: str = None,
        version: str = None,
    ):
        # The ID of the database cluster, which is the AnalyticDB for MySQL Data Lakehouse Edition instance to which the online operator service belongs.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The idempotency key. The value must be 1 to 128 characters in length. If this parameter is omitted, the server generates a random value. When the same key and identical request parameters are used, strict idempotent deduplication is applied. A resubmitted request directly returns the latest snapshot of the existing task without duplicate processing or billing. If the same key is used but the parameters are different, the IDEMPOTENCY_CONFLICT business error is returned.
        self.idempotency_key = idempotency_key
        # The JSON string of the input item array. The array must contain 1 to 50 items. Undeclared fields are not accepted. Each item can optionally include id (unique within the batch, must match ^[a-zA-Z0-9_-]{1,64}$; if omitted, item_0, item_1, and so on are generated in input order), uri (a managed internal lake path or an authorized customer-owned oss:// path, 1 to 4,096 characters in length; or a customer-signed internal network HTTPS GET input URL that hits the allowed_http_hosts whitelist in pure tagging read-only mode), text (plain text input, up to 32,768 characters), payload (an operator-specific structured input object, up to 32 KB), and source_version (the ETag or VersionId lock of the source object, 1 to 256 characters). The total JSON size of inputs and parameters must not exceed 256 KB.
        # 
        # This parameter is required.
        self.inputs = inputs
        # The name of the operator. The value must be 1 to 64 characters in length. By default, the current cluster enables the resize_image and redact_image operators. The actual available operators are subject to the cluster version and the hot configuration whitelist. If the operator is not supported or enabled, the HTTP 200 business error OPERATOR_NOT_FOUND or OPERATOR_DISABLED is returned.
        # 
        # This parameter is required.
        self.operator = operator
        # The JSON string of the output configuration object. It only contains prefix (1 to 1,024 characters), which points to a managed internal lake or an authorized customer-owned oss:// non-root subdirectory prefix. Pointing to internal private directories is prohibited. This parameter is required for operators that need to write files. Otherwise, items that generate file artifacts will fail. It can be omitted for pure tagging read-only operators.
        self.output = output
        # The JSON string of the operator-specific parameter object. The size must not exceed 32 KB. It is dynamically validated by mmops.online manifest.parameters_schema. If omitted, it is equivalent to an empty object. resize_image supports parameters such as width and output_format. redact_image supports targets, output_mode, and engine_profile. engine_profile only allows vlm and vlm_max. If the value is not in the allowed list of the operator or cluster, the ENGINE_PROFILE_FORBIDDEN business error is returned.
        self.parameters = parameters
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.idempotency_key is not None:
            result['IdempotencyKey'] = self.idempotency_key

        if self.inputs is not None:
            result['Inputs'] = self.inputs

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.output is not None:
            result['Output'] = self.output

        if self.parameters is not None:
            result['Parameters'] = self.parameters

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('IdempotencyKey') is not None:
            self.idempotency_key = m.get('IdempotencyKey')

        if m.get('Inputs') is not None:
            self.inputs = m.get('Inputs')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('Parameters') is not None:
            self.parameters = m.get('Parameters')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

