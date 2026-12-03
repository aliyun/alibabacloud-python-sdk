# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class DescribeVulDetailsResponseBody(DaraModel):
    def __init__(
        self,
        cves: List[main_models.DescribeVulDetailsResponseBodyCves] = None,
        request_id: str = None,
    ):
        # The array of vulnerability details.
        self.cves = cves
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.cves:
            for v1 in self.cves:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Cves'] = []
        if self.cves is not None:
            for k1 in self.cves:
                result['Cves'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cves = []
        if m.get('Cves') is not None:
            for k1 in m.get('Cves'):
                temp_model = main_models.DescribeVulDetailsResponseBodyCves()
                self.cves.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeVulDetailsResponseBodyCves(DaraModel):
    def __init__(
        self,
        cve_id: str = None,
        cvss_score: str = None,
        summary: str = None,
        title: str = None,
    ):
        # The CVE ID.
        self.cve_id = cve_id
        # The Common Vulnerability Scoring System (CVSS) score of the vulnerability, which evaluates the severity of the vulnerability. A higher score indicates a more severe vulnerability. Valid values: 0 to 10.
        self.cvss_score = cvss_score
        # The vulnerability summary.
        self.summary = summary
        # The vulnerability title.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cve_id is not None:
            result['CveId'] = self.cve_id

        if self.cvss_score is not None:
            result['CvssScore'] = self.cvss_score

        if self.summary is not None:
            result['Summary'] = self.summary

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CveId') is not None:
            self.cve_id = m.get('CveId')

        if m.get('CvssScore') is not None:
            self.cvss_score = m.get('CvssScore')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

