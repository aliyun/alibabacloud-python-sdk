# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class ListVideoAutoFlipJobResponseBody(DaraModel):
    def __init__(
        self,
        jobs: List[main_models.ListVideoAutoFlipJobResponseBodyJobs] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total: int = None,
    ):
        # 当前页任务，按创建时间倒序；无数据返回空数组。
        # 
        # This parameter is required.
        self.jobs = jobs
        # 本次查询页码。
        # 
        # This parameter is required.
        self.page_number = page_number
        # 本次查询每页数量。
        # 
        # This parameter is required.
        self.page_size = page_size
        # 本次请求 ID，由平台生成并由后端回填。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 成功响应固定为 true
        # 
        # This parameter is required.
        self.success = success
        # 匹配条件的任务总数。
        # 
        # This parameter is required.
        self.total = total

    def validate(self):
        if self.jobs:
            for v1 in self.jobs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Jobs'] = []
        if self.jobs is not None:
            for k1 in self.jobs:
                result['Jobs'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.jobs = []
        if m.get('Jobs') is not None:
            for k1 in m.get('Jobs'):
                temp_model = main_models.ListVideoAutoFlipJobResponseBodyJobs()
                self.jobs.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListVideoAutoFlipJobResponseBodyJobs(DaraModel):
    def __init__(
        self,
        current_step: str = None,
        display_error_message: str = None,
        error_code: str = None,
        error_message: str = None,
        gmt_create_time: str = None,
        gmt_modified_time: str = None,
        job_id: str = None,
        media_id: str = None,
        output_height: int = None,
        output_width: int = None,
        result: main_models.ListVideoAutoFlipJobResponseBodyJobsResult = None,
        retryable: bool = None,
        status: str = None,
        user_data: str = None,
    ):
        # 当前任务步骤。
        # 
        # This parameter is required.
        self.current_step = current_step
        # 仅 FAILED 时有值，可向用户展示，语言由本次查询的 YikeLang 决定。
        self.display_error_message = display_error_message
        # 仅 FAILED 时有值，为任务错误码；不是请求级错误映射的根 ErrorCode。
        self.error_code = error_code
        # 仅 FAILED 时有值，任务失败的英文公共描述。
        self.error_message = error_message
        # 创建时间，ISO-8601 UTC 字符串。
        # 
        # This parameter is required.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_create_time = gmt_create_time
        # 最近修改时间，ISO-8601 UTC 字符串。
        # 
        # This parameter is required.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_modified_time = gmt_modified_time
        # 任务业务 ID，由提交接口返回。
        # 
        # This parameter is required.
        self.job_id = job_id
        # 提交任务时的源视频媒资 ID。
        # 
        # This parameter is required.
        self.media_id = media_id
        # 输出视频高度（像素），必填正整数；无默认值。不限于竖屏或 9:16 比例。
        # 
        # This parameter is required.
        self.output_height = output_height
        # 输出视频宽度（像素），必填正整数；无默认值。比例和实际处理能力由下游决定。
        # 
        # This parameter is required.
        self.output_width = output_width
        # 仅 Status=FINISHED 时有值，其余为 null。
        self.result = result
        # 仅 FAILED 时有值，true 表示临时性错误；需要重做时换新的 ClientToken 提交，同 token 不复活任务。
        self.retryable = retryable
        # 业务任务状态。FINISHED 为成功，FAILED 为失败；查询成功不代表任务已成功。
        # 
        # This parameter is required.
        self.status = status
        # 提交时保存的自定义 JSON 字符串，未传为 null。
        self.user_data = user_data

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_step is not None:
            result['CurrentStep'] = self.current_step

        if self.display_error_message is not None:
            result['DisplayErrorMessage'] = self.display_error_message

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_modified_time is not None:
            result['GmtModifiedTime'] = self.gmt_modified_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.output_height is not None:
            result['OutputHeight'] = self.output_height

        if self.output_width is not None:
            result['OutputWidth'] = self.output_width

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.retryable is not None:
            result['Retryable'] = self.retryable

        if self.status is not None:
            result['Status'] = self.status

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentStep') is not None:
            self.current_step = m.get('CurrentStep')

        if m.get('DisplayErrorMessage') is not None:
            self.display_error_message = m.get('DisplayErrorMessage')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtModifiedTime') is not None:
            self.gmt_modified_time = m.get('GmtModifiedTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('OutputHeight') is not None:
            self.output_height = m.get('OutputHeight')

        if m.get('OutputWidth') is not None:
            self.output_width = m.get('OutputWidth')

        if m.get('Result') is not None:
            temp_model = main_models.ListVideoAutoFlipJobResponseBodyJobsResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Retryable') is not None:
            self.retryable = m.get('Retryable')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class ListVideoAutoFlipJobResponseBodyJobsResult(DaraModel):
    def __init__(
        self,
        media_id: str = None,
        media_url: str = None,
    ):
        # 产物视频的新媒资 ID；作为产物持久标识保存。
        # 
        # This parameter is required.
        self.media_id = media_id
        # 产物播放/下载签名 URL，每次查询从媒资服务获取。不要持久化；媒资不可用或地址查询失败时为 null，可稍后重查或通过 MediaId 查询。
        self.media_url = media_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_url is not None:
            result['MediaUrl'] = self.media_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaUrl') is not None:
            self.media_url = m.get('MediaUrl')

        return self

