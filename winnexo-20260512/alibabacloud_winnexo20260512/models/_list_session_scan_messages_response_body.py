# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListSessionScanMessagesResponseBody(DaraModel):
    def __init__(
        self,
        blocked_reason: str = None,
        can_continue: bool = None,
        code: str = None,
        has_more: bool = None,
        initial_assistant_message_id: str = None,
        items: List[main_models.ListSessionScanMessagesResponseBodyItems] = None,
        message: str = None,
        next_before_failed_generation_id: str = None,
        next_before_message_id: str = None,
        request_id: str = None,
        unaccepted_generations: List[main_models.ListSessionScanMessagesResponseBodyUnacceptedGenerations] = None,
    ):
        # The identifier of the reason why the operation cannot be performed currently. This parameter is empty if the operation can be performed.
        self.blocked_reason = blocked_reason
        # Specifies whether the current execution allows a new round of follow-up questions. The value is always false for semantic optimization.
        self.can_continue = can_continue
        # The business status code. A value of 200 indicates success. A backend error code such as ERR.* or InvalidParameter.* indicates failure.
        self.code = code
        # Specifies whether there are earlier messages.
        self.has_more = has_more
        # The initial report message ID of the current execution.
        self.initial_assistant_message_id = initial_assistant_message_id
        # The list of result messages on the current page.
        self.items = items
        # The error description. This parameter is empty if the request is successful.
        self.message = message
        # The cursor used to retrieve earlier failed turns.
        self.next_before_failed_generation_id = next_before_failed_generation_id
        # The cursor used to retrieve earlier messages.
        self.next_before_message_id = next_before_message_id
        # The request tracking ID.
        self.request_id = request_id
        # The failed turns that are not accepted by the generation service.
        self.unaccepted_generations = unaccepted_generations

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()
        if self.unaccepted_generations:
            for v1 in self.unaccepted_generations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blocked_reason is not None:
            result['blockedReason'] = self.blocked_reason

        if self.can_continue is not None:
            result['canContinue'] = self.can_continue

        if self.code is not None:
            result['code'] = self.code

        if self.has_more is not None:
            result['hasMore'] = self.has_more

        if self.initial_assistant_message_id is not None:
            result['initialAssistantMessageId'] = self.initial_assistant_message_id

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.next_before_failed_generation_id is not None:
            result['nextBeforeFailedGenerationId'] = self.next_before_failed_generation_id

        if self.next_before_message_id is not None:
            result['nextBeforeMessageId'] = self.next_before_message_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['unacceptedGenerations'] = []
        if self.unaccepted_generations is not None:
            for k1 in self.unaccepted_generations:
                result['unacceptedGenerations'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blockedReason') is not None:
            self.blocked_reason = m.get('blockedReason')

        if m.get('canContinue') is not None:
            self.can_continue = m.get('canContinue')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')

        if m.get('initialAssistantMessageId') is not None:
            self.initial_assistant_message_id = m.get('initialAssistantMessageId')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListSessionScanMessagesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextBeforeFailedGenerationId') is not None:
            self.next_before_failed_generation_id = m.get('nextBeforeFailedGenerationId')

        if m.get('nextBeforeMessageId') is not None:
            self.next_before_message_id = m.get('nextBeforeMessageId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.unaccepted_generations = []
        if m.get('unacceptedGenerations') is not None:
            for k1 in m.get('unacceptedGenerations'):
                temp_model = main_models.ListSessionScanMessagesResponseBodyUnacceptedGenerations()
                self.unaccepted_generations.append(temp_model.from_map(k1))

        return self

class ListSessionScanMessagesResponseBodyUnacceptedGenerations(DaraModel):
    def __init__(
        self,
        assistant_message_id: str = None,
        created_at: str = None,
        failure_reason: str = None,
        generation_id: str = None,
        generation_status: str = None,
        phase: str = None,
        question: str = None,
        submit_status: str = None,
    ):
        # The message ID of the assistant\"s answer in the current turn.
        self.assistant_message_id = assistant_message_id
        # The time when the record was created. The time is displayed in UTC.
        self.created_at = created_at
        # The public failure reason. This parameter is empty if the generation is successful.
        self.failure_reason = failure_reason
        # The turn ID of the custom analysis, which is used to locate the answer within the same execution.
        self.generation_id = generation_id
        # The generation status. Valid values: QUEUED (queued), RUNNING (generating), SUCCESS (successful), FAILED (failed), and CANCELLED (canceled).
        self.generation_status = generation_status
        # The processing phase of the generation in the current turn.
        self.phase = phase
        # The original question content, which is visible only to the original questioner.
        self.question = question
        # The acceptance status of the generation request. A value of PENDING indicates pending acceptance, and ACCEPTED indicates accepted.
        self.submit_status = submit_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assistant_message_id is not None:
            result['assistantMessageId'] = self.assistant_message_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.generation_id is not None:
            result['generationId'] = self.generation_id

        if self.generation_status is not None:
            result['generationStatus'] = self.generation_status

        if self.phase is not None:
            result['phase'] = self.phase

        if self.question is not None:
            result['question'] = self.question

        if self.submit_status is not None:
            result['submitStatus'] = self.submit_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assistantMessageId') is not None:
            self.assistant_message_id = m.get('assistantMessageId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('generationId') is not None:
            self.generation_id = m.get('generationId')

        if m.get('generationStatus') is not None:
            self.generation_status = m.get('generationStatus')

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('question') is not None:
            self.question = m.get('question')

        if m.get('submitStatus') is not None:
            self.submit_status = m.get('submitStatus')

        return self

class ListSessionScanMessagesResponseBodyItems(DaraModel):
    def __init__(
        self,
        content: str = None,
        created_at: str = None,
        credit_confirmation: main_models.ListSessionScanMessagesResponseBodyItemsCreditConfirmation = None,
        generation_id: str = None,
        message_id: str = None,
        role: str = None,
        status: str = None,
    ):
        # The text content. The value cannot be empty and can contain up to 20,000 characters.
        self.content = content
        # The time when the record was created. The time is displayed in UTC.
        self.created_at = created_at
        # The candidates and source turn returned when the user is required to select a skill.
        self.credit_confirmation = credit_confirmation
        # The turn ID of the custom analysis, which is used to locate the answer within the same execution.
        self.generation_id = generation_id
        # The message ID.
        self.message_id = message_id
        # The message role. A value of user indicates the questioner, and assistant indicates the assistant.
        self.role = role
        # The message status. A value of COMPLETED indicates that the message is completed.
        self.status = status

    def validate(self):
        if self.credit_confirmation:
            self.credit_confirmation.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.credit_confirmation is not None:
            result['creditConfirmation'] = self.credit_confirmation.to_map()

        if self.generation_id is not None:
            result['generationId'] = self.generation_id

        if self.message_id is not None:
            result['messageId'] = self.message_id

        if self.role is not None:
            result['role'] = self.role

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('creditConfirmation') is not None:
            temp_model = main_models.ListSessionScanMessagesResponseBodyItemsCreditConfirmation()
            self.credit_confirmation = temp_model.from_map(m.get('creditConfirmation'))

        if m.get('generationId') is not None:
            self.generation_id = m.get('generationId')

        if m.get('messageId') is not None:
            self.message_id = m.get('messageId')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ListSessionScanMessagesResponseBodyItemsCreditConfirmation(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.ListSessionScanMessagesResponseBodyItemsCreditConfirmationCandidates] = None,
        source_turn_id: str = None,
    ):
        # The list of target skills available for selection.
        self.candidates = candidates
        # The turn ID that generated the candidates, which is used as the confirmationTurnId during confirmation.
        self.source_turn_id = source_turn_id

    def validate(self):
        if self.candidates:
            for v1 in self.candidates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['candidates'] = []
        if self.candidates is not None:
            for k1 in self.candidates:
                result['candidates'].append(k1.to_map() if k1 else None)

        if self.source_turn_id is not None:
            result['sourceTurnId'] = self.source_turn_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.candidates = []
        if m.get('candidates') is not None:
            for k1 in m.get('candidates'):
                temp_model = main_models.ListSessionScanMessagesResponseBodyItemsCreditConfirmationCandidates()
                self.candidates.append(temp_model.from_map(k1))

        if m.get('sourceTurnId') is not None:
            self.source_turn_id = m.get('sourceTurnId')

        return self

class ListSessionScanMessagesResponseBodyItemsCreditConfirmationCandidates(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        skill_code: str = None,
    ):
        # The display name of the skill.
        self.display_name = display_name
        # The unique code of the skill.
        self.skill_code = skill_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.skill_code is not None:
            result['skillCode'] = self.skill_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('skillCode') is not None:
            self.skill_code = m.get('skillCode')

        return self

