# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PollTaskResultRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        instance_id: str = None,
        lang: str = None,
        page_num: int = None,
        page_size: int = None,
        task_no: str = None,
        task_result_status: int = None,
        user_client_ip: str = None,
    ):
        # The domain name.
        self.domain_name = domain_name
        # The ID of the domain name instance.
        # 
        # After a registrant profile is created, the system automatically generates the ID. You can call the [QueryRegistrantProfiles](https://help.aliyun.com/document_detail/67701.html) operation to query the registrant profile ID.
        self.instance_id = instance_id
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The page number.
        # 
        # This parameter is required.
        self.page_num = page_num
        # The number of entries per page. Maximum value: **1000**.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The task ID.
        self.task_no = task_no
        # The task result type. Valid values:
        # - **2**: Success.
        # - **3**: Failure.
        self.task_result_status = task_result_status
        # The IP address of the user. You can set this parameter to **127.0.0.1**.
        self.user_client_ip = user_client_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.task_no is not None:
            result['TaskNo'] = self.task_no

        if self.task_result_status is not None:
            result['TaskResultStatus'] = self.task_result_status

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TaskNo') is not None:
            self.task_no = m.get('TaskNo')

        if m.get('TaskResultStatus') is not None:
            self.task_result_status = m.get('TaskResultStatus')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

