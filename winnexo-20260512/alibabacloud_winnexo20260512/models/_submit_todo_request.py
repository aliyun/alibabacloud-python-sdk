# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class SubmitTodoRequest(DaraModel):
    def __init__(
        self,
        answers: List[main_models.SubmitTodoRequestAnswers] = None,
        app_token: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
        todo_id: str = None,
    ):
        # The answer array. The original text of the question must align with the to-do task question.
        # 
        # This parameter is required.
        self.answers = answers
        # The platform application token issued by the console. If specified, the operation is performed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The to-do task ID.
        self.tenant_id = tenant_id
        # The answer array. The original text of the question must align with the to-do task question.
        # 
        # This parameter is required.
        self.todo_id = todo_id

    def validate(self):
        if self.answers:
            for v1 in self.answers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['answers'] = []
        if self.answers is not None:
            for k1 in self.answers:
                result['answers'].append(k1.to_map() if k1 else None)

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.todo_id is not None:
            result['todoId'] = self.todo_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.answers = []
        if m.get('answers') is not None:
            for k1 in m.get('answers'):
                temp_model = main_models.SubmitTodoRequestAnswers()
                self.answers.append(temp_model.from_map(k1))

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('todoId') is not None:
            self.todo_id = m.get('todoId')

        return self

class SubmitTodoRequestAnswers(DaraModel):
    def __init__(
        self,
        answer: List[str] = None,
        question: str = None,
    ):
        # The array of answer values.
        # 
        # This parameter is required.
        self.answer = answer
        # The original text corresponding to questions[].question.
        # 
        # This parameter is required.
        self.question = question

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer is not None:
            result['answer'] = self.answer

        if self.question is not None:
            result['question'] = self.question

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('answer') is not None:
            self.answer = m.get('answer')

        if m.get('question') is not None:
            self.question = m.get('question')

        return self

