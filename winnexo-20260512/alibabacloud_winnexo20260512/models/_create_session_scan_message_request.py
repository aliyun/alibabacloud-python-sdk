# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class CreateSessionScanMessageRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        confirmation_turn_id: str = None,
        content: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        reference_file_ids: List[str] = None,
        request_key: str = None,
        segments: List[main_models.CreateSessionScanMessageRequestSegments] = None,
        skill_codes: List[str] = None,
        target_skill_code: str = None,
        task_key: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If this parameter is passed, the operation is executed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The ID of the turn from which the candidate originates when confirming a credit skill candidate. You must also pass the target skill code.
        self.confirmation_turn_id = confirmation_turn_id
        # The text content. This parameter cannot be empty and can contain up to 20,000 characters.
        # 
        # This parameter is required.
        self.content = content
        # The proxy user identifier, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserId. If both are passed, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). Pass either this parameter or opsUserCode. If both are passed, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The IDs of accessible reference files. You can specify up to 20 IDs.
        self.reference_file_ids = reference_file_ids
        # The idempotency key for the same submission, which must be 1 to 128 characters in length. Use the original value for retries and a new value for new operations.
        # 
        # This parameter is required.
        self.request_key = request_key
        # The ordered text and skill reference segments. You can specify up to 100 segments.
        self.segments = segments
        # The codes of referenced skills. You can specify up to 20 codes, which must be consistent with the ordered reference segments.
        self.skill_codes = skill_codes
        # The code of the skill to be analyzed. This parameter can be specified only for credit analysis.
        self.target_skill_code = target_skill_code
        # The execution ID of a scan, which is returned by the run operation or the execution record list.
        # 
        # This parameter is required.
        self.task_key = task_key
        # The tenant ID. This is a common parameter. If this parameter is not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        if self.segments:
            for v1 in self.segments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.confirmation_turn_id is not None:
            result['confirmationTurnId'] = self.confirmation_turn_id

        if self.content is not None:
            result['content'] = self.content

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.reference_file_ids is not None:
            result['referenceFileIds'] = self.reference_file_ids

        if self.request_key is not None:
            result['requestKey'] = self.request_key

        result['segments'] = []
        if self.segments is not None:
            for k1 in self.segments:
                result['segments'].append(k1.to_map() if k1 else None)

        if self.skill_codes is not None:
            result['skillCodes'] = self.skill_codes

        if self.target_skill_code is not None:
            result['targetSkillCode'] = self.target_skill_code

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('confirmationTurnId') is not None:
            self.confirmation_turn_id = m.get('confirmationTurnId')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('referenceFileIds') is not None:
            self.reference_file_ids = m.get('referenceFileIds')

        if m.get('requestKey') is not None:
            self.request_key = m.get('requestKey')

        self.segments = []
        if m.get('segments') is not None:
            for k1 in m.get('segments'):
                temp_model = main_models.CreateSessionScanMessageRequestSegments()
                self.segments.append(temp_model.from_map(k1))

        if m.get('skillCodes') is not None:
            self.skill_codes = m.get('skillCodes')

        if m.get('targetSkillCode') is not None:
            self.target_skill_code = m.get('targetSkillCode')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

class CreateSessionScanMessageRequestSegments(DaraModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
        skill_code: str = None,
        type: str = None,
    ):
        # The text content. This parameter cannot be empty and can contain up to 20,000 characters.
        self.content = content
        # The display name of the skill reference segment.
        self.name = name
        # The unique code of the skill.
        self.skill_code = skill_code
        # The type of the reference segment. Valid values: text: text. skill: skill.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.name is not None:
            result['name'] = self.name

        if self.skill_code is not None:
            result['skillCode'] = self.skill_code

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('skillCode') is not None:
            self.skill_code = m.get('skillCode')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

