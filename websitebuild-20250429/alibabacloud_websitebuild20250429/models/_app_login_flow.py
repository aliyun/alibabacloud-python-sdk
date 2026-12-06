# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class AppLoginFlow(DaraModel):
    def __init__(
        self,
        expires_at: str = None,
        id: str = None,
        methods: List[str] = None,
        next: main_models.AppLoginFlowNext = None,
    ):
        # The expiration time of the logon flow, in ISO 8601 UTC format.
        self.expires_at = expires_at
        # The logon flow ID, which is passed back as FlowId in subsequent requests.
        self.id = id
        # The allowed logon methods, with code supported in the initial version.
        self.methods = methods
        # The steps that can be submitted for the current flow and their validation information. To continue the logon, select a value from `Steps` as `Step` and pass `Generation` as is to `ExpectedGeneration`. When the flow ends, `Steps` is empty.
        self.next = next

    def validate(self):
        if self.next:
            self.next.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.id is not None:
            result['Id'] = self.id

        if self.methods is not None:
            result['Methods'] = self.methods

        if self.next is not None:
            result['Next'] = self.next.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Methods') is not None:
            self.methods = m.get('Methods')

        if m.get('Next') is not None:
            temp_model = main_models.AppLoginFlowNext()
            self.next = temp_model.from_map(m.get('Next'))

        return self

class AppLoginFlowNext(DaraModel):
    def __init__(
        self,
        code_expires_at: str = None,
        generation: int = None,
        resend_after_seconds: int = None,
        steps: List[str] = None,
    ):
        # The expiration time of the verification code, in ISO 8601 UTC format. This is returned only during the challenge stage.
        self.code_expires_at = code_expires_at
        # The current verification code generation, which is initially 0. Pass it as is to ExpectedGeneration when submitting the next step.
        self.generation = generation
        # The remaining seconds until a code can be resent. This is returned when a code-sending step already exists.
        self.resend_after_seconds = resend_after_seconds
        # The submittable steps for the current stage. Resending still requires meeting the cooldown period. An empty array is returned in the terminal state.
        self.steps = steps

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_expires_at is not None:
            result['CodeExpiresAt'] = self.code_expires_at

        if self.generation is not None:
            result['Generation'] = self.generation

        if self.resend_after_seconds is not None:
            result['ResendAfterSeconds'] = self.resend_after_seconds

        if self.steps is not None:
            result['Steps'] = self.steps

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodeExpiresAt') is not None:
            self.code_expires_at = m.get('CodeExpiresAt')

        if m.get('Generation') is not None:
            self.generation = m.get('Generation')

        if m.get('ResendAfterSeconds') is not None:
            self.resend_after_seconds = m.get('ResendAfterSeconds')

        if m.get('Steps') is not None:
            self.steps = m.get('Steps')

        return self

