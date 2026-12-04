# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveUserFromVpcEndpointServiceRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        region_id: str = None,
        service_id: str = None,
        user_arn: str = None,
        user_id: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must make sure that the value is unique among different requests. **ClientToken** supports only ASCII characters.
        self.client_token = client_token
        # Specifies whether to perform a dry run for the request. Valid values:
        # 
        # - **true**: The system performs a dry run without removing the user from the service whitelist. The system checks whether your AccessKey pair is valid, whether the Resource Access Management (RAM) user has the required authorization, and whether the required parameters are specified. If the request fails the dry run, the system returns the corresponding error. If the request passes the dry run, the system returns the `DryRunOperation` error code.
        # 
        # - **false** (default): The system sends a normal request. If the request passes the dry run, the system returns a 2xx HTTP status code and removes the user from the service whitelist.
        self.dry_run = dry_run
        # The region ID of the service whitelist to be removed. You can invoke the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the endpoint service.
        # 
        # This parameter is required.
        self.service_id = service_id
        # The service whitelist in ARN format. Valid values:
        # - *
        # - acs:ram:*:<Alibaba Cloud account UID>:*
        # Specify either UserARN or UserId. UserARN is recommended.
        # 
        # Note: If you enter an Alibaba Cloud account UID for UserARN, the system automatically converts it to the ARN format. For example, if you enter 1234567890, the system automatically converts it to acs:ram:*:1234567890:*.
        # Note: If you specify both UserId and UserARN, they must be semantically consistent. For example, if UserId is set to 1234567890 and UserARN is also specified, UserARN must be acs:ram:*:1234567890:* or 1234567890.
        self.user_arn = user_arn
        # The service whitelist in UID format. Enter the UID of the Alibaba Cloud account from which you want to revoke authorization.
        # Specify either UserARN or UserId. UserARN is recommended.
        # 
        # Note: If you specify both UserId and UserARN, they must be semantically consistent. For example, if UserId is set to 1234567890 and UserARN is also specified, UserARN must be acs:ram:*:1234567890:* or 1234567890.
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

