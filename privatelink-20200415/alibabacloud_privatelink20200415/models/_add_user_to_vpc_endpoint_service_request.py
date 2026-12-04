# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddUserToVpcEndpointServiceRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        region_id: str = None,
        service_id: str = None,
        user_arn: str = None,
        user_id: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must make sure that it is unique among different requests. **ClientToken** can contain only ASCII characters.
        self.client_token = client_token
        # Specifies whether to perform a dry run on the request. Valid values:
        # - **true**: performs a dry run and does not add the account to the service whitelist. The system checks whether the required parameters are specified, the request format is valid, and the service limits are met. If the request fails the check, the corresponding error is returned. If the request passes the check, the `DryRunOperation` error code is returned.
        # - **false** (default): sends a regular request. If the request passes the check, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the region where you want to add an account to the service whitelist. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the endpoint service.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The service whitelist in ARN format. Valid values:
        # - `*`: grants permissions to all Alibaba Cloud accounts.
        # - `acs:ram:*:<Alibaba Cloud account UID>:*` (the Alibaba Cloud account UID is the UID of the Alibaba Cloud account): grants permissions to a specified Alibaba Cloud account, including all RAM users, groups, and roles under the account. Currently, only authorization at the Alibaba Cloud account granularity is supported, and granular access control for RAM users, groups, or roles is not supported.
        # 
        # Specify either UserARN or UserId. We recommend that you use UserARN.
        # 
        # >Notice: If the input for UserARN is an Alibaba Cloud account UID, the system will automatically transform it to the ARN format. For example, if you enter 1234567890, the system will automatically transform it to `acs:ram:*:1234567890:*`.
        # 
        # >Notice: If you specify the Settings for both UserId and UserARN, their semantics must be consistent. For example, if the UserId Settings is 1234567890 and you also specify the UserARN Settings, the UserARN Settings must be `acs:ram:*:1234567890:*` or 1234567890.
        self.user_arn = user_arn
        # The service whitelist in UID format. Enter the UID of the Alibaba Cloud account.
        # 
        # Specify either UserARN or UserId. We recommend that you use UserARN.
        # 
        # >Notice: If both UserId and UserARN are specified, they must be semantically consistent. For example, if UserId is set to 1234567890 and UserARN is also specified, UserARN must be `acs:ram:*:1234567890:*` or 1234567890.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.service_id is not None:
            result['ServiceId'] = self.service_id

        if self.user_arn is not None:
            result['UserARN'] = self.user_arn

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ServiceId') is not None:
            self.service_id = m.get('ServiceId')

        if m.get('UserARN') is not None:
            self.user_arn = m.get('UserARN')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

