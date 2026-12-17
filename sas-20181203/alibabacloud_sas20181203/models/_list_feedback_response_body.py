# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListFeedbackResponseBody(DaraModel):
    def __init__(
        self,
        feedbacks: List[main_models.ListFeedbackResponseBodyFeedbacks] = None,
        page_info: main_models.ListFeedbackResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of feedback tickets.
        self.feedbacks = feedbacks
        # The pagination information of the query results.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.feedbacks:
            for v1 in self.feedbacks:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Feedbacks'] = []
        if self.feedbacks is not None:
            for k1 in self.feedbacks:
                result['Feedbacks'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.feedbacks = []
        if m.get('Feedbacks') is not None:
            for k1 in m.get('Feedbacks'):
                temp_model = main_models.ListFeedbackResponseBodyFeedbacks()
                self.feedbacks.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListFeedbackResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListFeedbackResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        max_results: int = None,
        next_token: str = None,
        total_count: int = None,
    ):
        # The number of entries on the current page.
        self.count = count
        # The page number of the current page displayed in a paged query when using paging.
        # 
        # > This parameter is not returned if **UseNextToken** is set to **true**.
        self.current_page = current_page
        # The number of entries returned per page.
        self.max_results = max_results
        # The NextToken value returned when the NextToken method is used.
        # 
        # > This parameter is returned only when the NextToken method is used. If this parameter is empty, no more data is available.
        self.next_token = next_token
        # The total number of entries returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListFeedbackResponseBodyFeedbacks(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        feedback_id: str = None,
        read_status: int = None,
        result_user_message: str = None,
        status: int = None,
        user_content: str = None,
    ):
        # The time when the feedback ticket was created. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The ID of the feedback ticket.
        self.feedback_id = feedback_id
        # Specifies whether the ticket is read. Valid values:
        # - **1**: Unread.
        # - **2**: Read.
        self.read_status = read_status
        # The reply message for the feedback ticket.
        self.result_user_message = result_user_message
        # The status of the feedback ticket. Valid values:
        # 
        # - **1**: Processing.
        # - **2**: Accepted.
        # - **3**: Rejected.
        self.status = status
        # The feedback content.
        self.user_content = user_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.feedback_id is not None:
            result['FeedbackId'] = self.feedback_id

        if self.read_status is not None:
            result['ReadStatus'] = self.read_status

        if self.result_user_message is not None:
            result['ResultUserMessage'] = self.result_user_message

        if self.status is not None:
            result['Status'] = self.status

        if self.user_content is not None:
            result['UserContent'] = self.user_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FeedbackId') is not None:
            self.feedback_id = m.get('FeedbackId')

        if m.get('ReadStatus') is not None:
            self.read_status = m.get('ReadStatus')

        if m.get('ResultUserMessage') is not None:
            self.result_user_message = m.get('ResultUserMessage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UserContent') is not None:
            self.user_content = m.get('UserContent')

        return self

