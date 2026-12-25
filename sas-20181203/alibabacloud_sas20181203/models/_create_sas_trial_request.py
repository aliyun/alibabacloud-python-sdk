# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class CreateSasTrialRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        from_ecs: bool = None,
        lang: str = None,
        request_form: main_models.CreateSasTrialRequestRequestForm = None,
        resource_directory_account_id: int = None,
        try_type: int = None,
        try_version: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use different tokens for different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to perform a dry run on the request. A value of true indicates that only the request is checked and no actual operation is performed. A value of false indicates that the request is normally executed. Default value: false. When DryRun is set to true, the trial eligibility of the account is still verified. If the trial conditions are not met, the error code -501 may still be returned.
        self.dry_run = dry_run
        # Specifies whether the request is initiated from the ECS console. Valid values:
        # - **true**: Yes.
        # - **false**: No.
        self.from_ecs = from_ecs
        # The language of the request and response. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The reason for applying for the trial. You must provide a reason for a second trial.
        self.request_form = request_form
        # The member accounts ID (Alibaba Cloud account) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The trial type. Valid values:
        # - **0**: Trial not allowed.
        # - **1**: First trial.
        # - **2**: Second trial.
        # 
        # > Call the [GetCanTrySas](https://help.aliyun.com/document_detail/2623574.html) operation to obtain this parameter. You can enable the trial only when this value is not 0.
        self.try_type = try_type
        # The trial edition. Valid values:
        # - **3**: Enterprise Edition.
        # - **7**: Ultimate Edition.
        # 
        # > Call the [GetCanTrySas](https://help.aliyun.com/document_detail/2623574.html) operation to obtain this parameter.
        self.try_version = try_version

    def validate(self):
        if self.request_form:
            self.request_form.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.from_ecs is not None:
            result['FromEcs'] = self.from_ecs

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.request_form is not None:
            result['RequestForm'] = self.request_form.to_map()

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.try_type is not None:
            result['TryType'] = self.try_type

        if self.try_version is not None:
            result['TryVersion'] = self.try_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('FromEcs') is not None:
            self.from_ecs = m.get('FromEcs')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RequestForm') is not None:
            temp_model = main_models.CreateSasTrialRequestRequestForm()
            self.request_form = temp_model.from_map(m.get('RequestForm'))

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TryType') is not None:
            self.try_type = m.get('TryType')

        if m.get('TryVersion') is not None:
            self.try_version = m.get('TryVersion')

        return self

class CreateSasTrialRequestRequestForm(DaraModel):
    def __init__(
        self,
        try_reason: str = None,
    ):
        # The reason for applying for the trial.
        self.try_reason = try_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.try_reason is not None:
            result['TryReason'] = self.try_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TryReason') is not None:
            self.try_reason = m.get('TryReason')

        return self

