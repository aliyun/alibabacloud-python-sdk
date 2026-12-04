# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListLivyServerResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListLivyServerResponseBodyData] = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of Livy servers that meet the filter conditions.
        self.data = data
        # The error code returned when the API request fails.
        self.error_code = error_code
        # The error message returned when the API request fails.
        self.error_msg = error_msg
        # The HTTP status code of the API request.
        self.http_code = http_code
        # The unique identifier of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListLivyServerResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListLivyServerResponseBodyData(DaraModel):
    def __init__(
        self,
        access_token: str = None,
        cluster: str = None,
        config: str = None,
        error_msg: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        inst_id: str = None,
        name: str = None,
        project_name: str = None,
        quota_nick_name: str = None,
        status: str = None,
        tenant_id: str = None,
        user_id: str = None,
        user_type: str = None,
    ):
        # The JSON Web Token (JWT) used to access the Livy server. This field may be empty if the server has not generated a token. The example shows a fictitious token.
        self.access_token = access_token
        # The identifier of the compute cluster that runs the Livy server. This field may be empty if the instance is not started.
        self.cluster = cluster
        # The configuration of the Livy server. The value is a JSON object string where both keys and values are strings.
        self.config = config
        # The reason recorded when the Livy server fails to run.
        self.error_msg = error_msg
        # The time when the Livy server was created.
        self.gmt_create = gmt_create
        # The time when the Livy server was last updated.
        self.gmt_modified = gmt_modified
        # The ID of the MaxCompute instance that runs the Livy server. This field may be empty if the instance is not started.
        self.inst_id = inst_id
        # The name of the Livy server. The name is unique for each user.
        self.name = name
        # The name of the MaxCompute project to which the Livy server belongs.
        self.project_name = project_name
        # The name of the MaxCompute compute quota used by the Livy server.
        self.quota_nick_name = quota_nick_name
        # The status of the Livy server. Valid values: Waiting, Starting, Running, Restarting, Terminating, Terminated, and Failed.
        self.status = status
        # The ID of the MaxCompute tenant to which the Livy server belongs.
        self.tenant_id = tenant_id
        # The ID of the user to which the Livy server belongs.
        self.user_id = user_id
        # The account type of the user to which the Livy server belongs. A value of customer indicates an Alibaba Cloud account. A value of sub indicates a RAM user. A value of AssumedRoleUser indicates an STS temporary identity.
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token is not None:
            result['accessToken'] = self.access_token

        if self.cluster is not None:
            result['cluster'] = self.cluster

        if self.config is not None:
            result['config'] = self.config

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.name is not None:
            result['name'] = self.name

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota_nick_name is not None:
            result['quotaNickName'] = self.quota_nick_name

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.user_type is not None:
            result['userType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessToken') is not None:
            self.access_token = m.get('accessToken')

        if m.get('cluster') is not None:
            self.cluster = m.get('cluster')

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quotaNickName') is not None:
            self.quota_nick_name = m.get('quotaNickName')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('userType') is not None:
            self.user_type = m.get('userType')

        return self

