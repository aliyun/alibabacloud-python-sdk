# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cbn20170912 import models as main_models
from darabonba.model import DaraModel

class ListVpcRelatedTransitRouterAttachmentsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        related_transit_router_attachments: List[main_models.ListVpcRelatedTransitRouterAttachmentsResponseBodyRelatedTransitRouterAttachments] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of entries per page used in this query. This value is consistent with the pagination limit in the request and does not represent the actual number of entries returned on the current page. The number of entries on the current page is the length of the RelatedTransitRouterAttachments array.
        self.max_results = max_results
        # The token for querying the next page. A non-empty string indicates that there is a next page, and this value should be passed as is in the next request. An empty string indicates that the query is complete.
        self.next_token = next_token
        # The list of transit router connections associated with the specified VPC.
        self.related_transit_router_attachments = related_transit_router_attachments
        # The ID of the request.
        self.request_id = request_id
        # The total number of connections that meet the query conditions. This value does not change with the current page size.
        self.total_count = total_count

    def validate(self):
        if self.related_transit_router_attachments:
            for v1 in self.related_transit_router_attachments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        result['RelatedTransitRouterAttachments'] = []
        if self.related_transit_router_attachments is not None:
            for k1 in self.related_transit_router_attachments:
                result['RelatedTransitRouterAttachments'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        self.related_transit_router_attachments = []
        if m.get('RelatedTransitRouterAttachments') is not None:
            for k1 in m.get('RelatedTransitRouterAttachments'):
                temp_model = main_models.ListVpcRelatedTransitRouterAttachmentsResponseBodyRelatedTransitRouterAttachments()
                self.related_transit_router_attachments.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListVpcRelatedTransitRouterAttachmentsResponseBodyRelatedTransitRouterAttachments(DaraModel):
    def __init__(
        self,
        cen_id: str = None,
        cen_owner_id: int = None,
        creation_time: str = None,
        resource_type: str = None,
        status: str = None,
        transit_router_attachment_description: str = None,
        transit_router_attachment_id: str = None,
        transit_router_attachment_name: str = None,
        transit_router_id: str = None,
    ):
        # The ID of the CEN instance to which the connection belongs.
        self.cen_id = cen_id
        # The ID of the Alibaba Cloud account to which the Cloud Enterprise Network (CEN) instance of the connection belongs. This account may be different from the account to which the VPC belongs or the account of the caller.
        self.cen_owner_id = cen_owner_id
        # The time when the transit router connection was created. The time is displayed in ISO 8601 standard format and in UTC. Format: YYYY-MM-DDThh:mmZ.
        self.creation_time = creation_time
        # The type of the resource associated with the connection. For example, VPC indicates a virtual private cloud.
        self.resource_type = resource_type
        # The status of the transit router connection.
        self.status = status
        # The description of the transit router connection.
        self.transit_router_attachment_description = transit_router_attachment_description
        # The ID of the transit router connection.
        self.transit_router_attachment_id = transit_router_attachment_id
        # The name of the transit router connection.
        self.transit_router_attachment_name = transit_router_attachment_name
        # The ID of the transit router instance to which the connection belongs.
        self.transit_router_id = transit_router_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cen_id is not None:
            result['CenId'] = self.cen_id

        if self.cen_owner_id is not None:
            result['CenOwnerId'] = self.cen_owner_id

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.status is not None:
            result['Status'] = self.status

        if self.transit_router_attachment_description is not None:
            result['TransitRouterAttachmentDescription'] = self.transit_router_attachment_description

        if self.transit_router_attachment_id is not None:
            result['TransitRouterAttachmentId'] = self.transit_router_attachment_id

        if self.transit_router_attachment_name is not None:
            result['TransitRouterAttachmentName'] = self.transit_router_attachment_name

        if self.transit_router_id is not None:
            result['TransitRouterId'] = self.transit_router_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CenId') is not None:
            self.cen_id = m.get('CenId')

        if m.get('CenOwnerId') is not None:
            self.cen_owner_id = m.get('CenOwnerId')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TransitRouterAttachmentDescription') is not None:
            self.transit_router_attachment_description = m.get('TransitRouterAttachmentDescription')

        if m.get('TransitRouterAttachmentId') is not None:
            self.transit_router_attachment_id = m.get('TransitRouterAttachmentId')

        if m.get('TransitRouterAttachmentName') is not None:
            self.transit_router_attachment_name = m.get('TransitRouterAttachmentName')

        if m.get('TransitRouterId') is not None:
            self.transit_router_id = m.get('TransitRouterId')

        return self

