# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class GetSessionScanResultResponseBody(DaraModel):
    def __init__(
        self,
        as_of: str = None,
        assistant_message_id: str = None,
        blocked_reason: str = None,
        can_continue: bool = None,
        code: str = None,
        content: str = None,
        credit_confirmation: main_models.GetSessionScanResultResponseBodyCreditConfirmation = None,
        failure_reason: str = None,
        generation_id: str = None,
        generation_status: str = None,
        items: List[main_models.GetSessionScanResultResponseBodyItems] = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        partial: bool = None,
        ready: bool = None,
        request_id: str = None,
        result_kind: str = None,
        status: str = None,
        task_key: str = None,
        total: int = None,
    ):
        # The query time for the suggestion handling status, in UTC.
        self.as_of = as_of
        # The message ID of the assistant\"s response in the current turn.
        self.assistant_message_id = assistant_message_id
        # The identifier for the reason why the operation cannot be executed currently. This field is empty if the operation can be executed.
        self.blocked_reason = blocked_reason
        # Indicates whether the current execution allows a new follow-up question. This value is always false for semantic optimization.
        self.can_continue = can_continue
        # The business status code. A value of 200 indicates success. A backend error code (ERR.* or InvalidParameter.*) indicates failure.
        self.code = code
        # The text content. This field is not empty and contains a maximum of 20,000 characters.
        self.content = content
        # The candidates and source turn returned when the user is required to select a skill.
        self.credit_confirmation = credit_confirmation
        # The public failure reason. This field is empty if the request is successful.
        self.failure_reason = failure_reason
        # The turn ID for custom analysis, used to locate the response within the same execution.
        self.generation_id = generation_id
        # The generation status. Valid values:
        # - QUEUED: Queued.
        # - RUNNING: Running.
        # - SUCCESS: Successful.
        # - FAILED: Failed.
        # - CANCELLED: Canceled.
        self.generation_status = generation_status
        # The list of currently readable semantic suggestions.
        self.items = items
        # The error description. This field is empty if the request is successful.
        self.message = message
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # Indicates whether partial readable results are retained despite an unsuccessful execution.
        self.partial = partial
        # Indicates whether the queried content is ready. Stop polling if the status is failed or canceled.
        self.ready = ready
        # The request tracking ID.
        self.request_id = request_id
        # The result category. Valid values: SUGGESTIONS (semantic suggestions), REPORT (initial report), and ANSWER (response for a specified turn).
        self.result_kind = result_kind
        # The scan status. Valid values:
        # - QUEUED: queued
        # - RUNNING: running
        # - SUCCESS: successful
        # - FAILED: failed
        # - CANCELLED: cancelled
        self.status = status
        # The execution ID of a scan, which is returned by the run operation or the execution record list.
        self.task_key = task_key
        # The total number of records visible based on the current permissions and filter conditions.
        self.total = total

    def validate(self):
        if self.credit_confirmation:
            self.credit_confirmation.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.as_of is not None:
            result['asOf'] = self.as_of

        if self.assistant_message_id is not None:
            result['assistantMessageId'] = self.assistant_message_id

        if self.blocked_reason is not None:
            result['blockedReason'] = self.blocked_reason

        if self.can_continue is not None:
            result['canContinue'] = self.can_continue

        if self.code is not None:
            result['code'] = self.code

        if self.content is not None:
            result['content'] = self.content

        if self.credit_confirmation is not None:
            result['creditConfirmation'] = self.credit_confirmation.to_map()

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.generation_id is not None:
            result['generationId'] = self.generation_id

        if self.generation_status is not None:
            result['generationStatus'] = self.generation_status

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.partial is not None:
            result['partial'] = self.partial

        if self.ready is not None:
            result['ready'] = self.ready

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.result_kind is not None:
            result['resultKind'] = self.result_kind

        if self.status is not None:
            result['status'] = self.status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('asOf') is not None:
            self.as_of = m.get('asOf')

        if m.get('assistantMessageId') is not None:
            self.assistant_message_id = m.get('assistantMessageId')

        if m.get('blockedReason') is not None:
            self.blocked_reason = m.get('blockedReason')

        if m.get('canContinue') is not None:
            self.can_continue = m.get('canContinue')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('creditConfirmation') is not None:
            temp_model = main_models.GetSessionScanResultResponseBodyCreditConfirmation()
            self.credit_confirmation = temp_model.from_map(m.get('creditConfirmation'))

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('generationId') is not None:
            self.generation_id = m.get('generationId')

        if m.get('generationStatus') is not None:
            self.generation_status = m.get('generationStatus')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.GetSessionScanResultResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('partial') is not None:
            self.partial = m.get('partial')

        if m.get('ready') is not None:
            self.ready = m.get('ready')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('resultKind') is not None:
            self.result_kind = m.get('resultKind')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class GetSessionScanResultResponseBodyItems(DaraModel):
    def __init__(
        self,
        graph_name: str = None,
        handling_status: str = None,
        resource_name: str = None,
        risk_level: str = None,
        suggestion_id: str = None,
        suggestion_summary: str = None,
    ):
        # The technical name of the graph associated with the analysis.
        self.graph_name = graph_name
        # The handling status of the suggestion at the time of the query.
        self.handling_status = handling_status
        # The technical name of the resource targeted by the suggestion.
        self.resource_name = resource_name
        # The risk level of the suggestion. Valid values: LOW, MEDIUM, and HIGH.
        self.risk_level = risk_level
        # The ID of the readable optimization suggestions associated with this execute.
        self.suggestion_id = suggestion_id
        # The content summary of the optimization suggestions.
        self.suggestion_summary = suggestion_summary

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.handling_status is not None:
            result['handlingStatus'] = self.handling_status

        if self.resource_name is not None:
            result['resourceName'] = self.resource_name

        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level

        if self.suggestion_id is not None:
            result['suggestionId'] = self.suggestion_id

        if self.suggestion_summary is not None:
            result['suggestionSummary'] = self.suggestion_summary

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('handlingStatus') is not None:
            self.handling_status = m.get('handlingStatus')

        if m.get('resourceName') is not None:
            self.resource_name = m.get('resourceName')

        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')

        if m.get('suggestionId') is not None:
            self.suggestion_id = m.get('suggestionId')

        if m.get('suggestionSummary') is not None:
            self.suggestion_summary = m.get('suggestionSummary')

        return self

class GetSessionScanResultResponseBodyCreditConfirmation(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.GetSessionScanResultResponseBodyCreditConfirmationCandidates] = None,
        source_turn_id: str = None,
    ):
        # The list of target skills available for selection.
        self.candidates = candidates
        # The turn ID that generated the candidates, used as the confirmationTurnId during confirmation.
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
                temp_model = main_models.GetSessionScanResultResponseBodyCreditConfirmationCandidates()
                self.candidates.append(temp_model.from_map(k1))

        if m.get('sourceTurnId') is not None:
            self.source_turn_id = m.get('sourceTurnId')

        return self

class GetSessionScanResultResponseBodyCreditConfirmationCandidates(DaraModel):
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

