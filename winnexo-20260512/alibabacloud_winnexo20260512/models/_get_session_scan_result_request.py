# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSessionScanResultRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        generation_id: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        page_number: int = None,
        page_size: int = None,
        task_key: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If provided, the operation is executed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The turn ID for custom analysis, used to locate the response within the same execution.
        self.generation_id = generation_id
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserId. If both are passed, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserCode. If both are passed, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The execution ID of a scan, which is returned by the run operation or the execution record list.
        # 
        # This parameter is required.
        self.task_key = task_key
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.generation_id is not None:
            result['generationId'] = self.generation_id

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('generationId') is not None:
            self.generation_id = m.get('generationId')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

