# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class CreateTodoRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        assignee_user_ids: List[str] = None,
        collaboration_group_id: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        priority: str = None,
        questions: List[main_models.CreateTodoRequestQuestions] = None,
        source_context: Dict[str, Any] = None,
        source_type: str = None,
        tenant_id: str = None,
        title: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is performed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The list of platform user IDs of the assignees. You can specify 1 to 100 IDs. Duplicate IDs are removed.
        # 
        # This parameter is required.
        self.assignee_user_ids = assignee_user_ids
        # The ID of the collaboration workspace. This parameter is optional.
        self.collaboration_group_id = collaboration_group_id
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The priority.
        self.priority = priority
        # The list of questions. You can specify 1 to N questions.
        # 
        # This parameter is required.
        self.questions = questions
        # The source context. The value is passed through and stored in the database as-is without verification.
        # 
        # This parameter is required.
        self.source_context = source_context
        # The source of the to-do item. Only OPEN_API is supported.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id
        # The title of the to-do item. The title can be up to 200 characters in length.
        # 
        # This parameter is required.
        self.title = title

    def validate(self):
        if self.questions:
            for v1 in self.questions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.assignee_user_ids is not None:
            result['assigneeUserIds'] = self.assignee_user_ids

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.priority is not None:
            result['priority'] = self.priority

        result['questions'] = []
        if self.questions is not None:
            for k1 in self.questions:
                result['questions'].append(k1.to_map() if k1 else None)

        if self.source_context is not None:
            result['sourceContext'] = self.source_context

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('assigneeUserIds') is not None:
            self.assignee_user_ids = m.get('assigneeUserIds')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        self.questions = []
        if m.get('questions') is not None:
            for k1 in m.get('questions'):
                temp_model = main_models.CreateTodoRequestQuestions()
                self.questions.append(temp_model.from_map(k1))

        if m.get('sourceContext') is not None:
            self.source_context = m.get('sourceContext')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

class CreateTodoRequestQuestions(DaraModel):
    def __init__(
        self,
        allow_custom: bool = None,
        custom_label: str = None,
        custom_max_length: int = None,
        custom_placeholder: str = None,
        max_length: int = None,
        mode: str = None,
        options: List[main_models.CreateTodoRequestQuestionsOptions] = None,
        placeholder: str = None,
        question: str = None,
        required: bool = None,
    ):
        # Specifies whether custom input is allowed.
        self.allow_custom = allow_custom
        # The text for the custom input item.
        self.custom_label = custom_label
        # The maximum length of custom input.
        self.custom_max_length = custom_max_length
        # The placeholder for custom input.
        self.custom_placeholder = custom_placeholder
        # The maximum length for text questions.
        self.max_length = max_length
        # The response mode. Valid values: SINGLE_CHOICE, MULTI_CHOICE, and TEXT.
        # 
        # This parameter is required.
        self.mode = mode
        # The list of options for the question. This parameter is required for choice questions. Each option includes the option text (label), additional description (description), and whether it is recommended (recommended).
        self.options = options
        # The placeholder for text questions.
        self.placeholder = placeholder
        # The text of the question. This is a reference key and must be unique within the list.
        # 
        # This parameter is required.
        self.question = question
        # Specifies whether the question is required.
        self.required = required

    def validate(self):
        if self.options:
            for v1 in self.options:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_custom is not None:
            result['allowCustom'] = self.allow_custom

        if self.custom_label is not None:
            result['customLabel'] = self.custom_label

        if self.custom_max_length is not None:
            result['customMaxLength'] = self.custom_max_length

        if self.custom_placeholder is not None:
            result['customPlaceholder'] = self.custom_placeholder

        if self.max_length is not None:
            result['maxLength'] = self.max_length

        if self.mode is not None:
            result['mode'] = self.mode

        result['options'] = []
        if self.options is not None:
            for k1 in self.options:
                result['options'].append(k1.to_map() if k1 else None)

        if self.placeholder is not None:
            result['placeholder'] = self.placeholder

        if self.question is not None:
            result['question'] = self.question

        if self.required is not None:
            result['required'] = self.required

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowCustom') is not None:
            self.allow_custom = m.get('allowCustom')

        if m.get('customLabel') is not None:
            self.custom_label = m.get('customLabel')

        if m.get('customMaxLength') is not None:
            self.custom_max_length = m.get('customMaxLength')

        if m.get('customPlaceholder') is not None:
            self.custom_placeholder = m.get('customPlaceholder')

        if m.get('maxLength') is not None:
            self.max_length = m.get('maxLength')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        self.options = []
        if m.get('options') is not None:
            for k1 in m.get('options'):
                temp_model = main_models.CreateTodoRequestQuestionsOptions()
                self.options.append(temp_model.from_map(k1))

        if m.get('placeholder') is not None:
            self.placeholder = m.get('placeholder')

        if m.get('question') is not None:
            self.question = m.get('question')

        if m.get('required') is not None:
            self.required = m.get('required')

        return self

class CreateTodoRequestQuestionsOptions(DaraModel):
    def __init__(
        self,
        description: str = None,
        label: str = None,
        recommended: bool = None,
    ):
        # The additional description of the option.
        self.description = description
        # The text of the option. This is a reference key.
        # 
        # This parameter is required.
        self.label = label
        # Specifies whether the option is recommended.
        self.recommended = recommended

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.label is not None:
            result['label'] = self.label

        if self.recommended is not None:
            result['recommended'] = self.recommended

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('recommended') is not None:
            self.recommended = m.get('recommended')

        return self

