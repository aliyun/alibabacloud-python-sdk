# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteInstallCodeRequest(DaraModel):
    def __init__(
        self,
        captcha_code: str = None,
        resource_directory_account_id: int = None,
    ):
        # The installation code.
        # >You can call the [DescribeInstallCodes](~~DescribeInstallCodes~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.captcha_code = captcha_code
        # The ID of the member accounts in the resource folder. The member account is an Alibaba Cloud account.
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.captcha_code is not None:
            result['CaptchaCode'] = self.captcha_code

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaptchaCode') is not None:
            self.captcha_code = m.get('CaptchaCode')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

