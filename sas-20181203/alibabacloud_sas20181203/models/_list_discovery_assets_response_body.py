# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListDiscoveryAssetsResponseBody(DaraModel):
    def __init__(
        self,
        discovery_assets: List[main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssets] = None,
        page_info: main_models.ListDiscoveryAssetsResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The asset discovery list.
        self.discovery_assets = discovery_assets
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.discovery_assets:
            for v1 in self.discovery_assets:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DiscoveryAssets'] = []
        if self.discovery_assets is not None:
            for k1 in self.discovery_assets:
                result['DiscoveryAssets'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.discovery_assets = []
        if m.get('DiscoveryAssets') is not None:
            for k1 in m.get('DiscoveryAssets'):
                temp_model = main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssets()
                self.discovery_assets.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListDiscoveryAssetsResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListDiscoveryAssetsResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries on the current page.
        self.count = count
        # The current page number.
        self.current_page = current_page
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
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

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListDiscoveryAssetsResponseBodyDiscoveryAssets(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        application_list: List[str] = None,
        asset_count: int = None,
        asset_detail: str = None,
        asset_info: main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssetsAssetInfo = None,
        brand: str = None,
        cert_type: str = None,
        cert_version: str = None,
        country: str = None,
        create_time: int = None,
        dns: str = None,
        domain: str = None,
        domain_status: str = None,
        expire_time: int = None,
        isp: str = None,
        id: int = None,
        ip_address: str = None,
        issuer: str = None,
        license_status: str = None,
        owner_department: str = None,
        port: str = None,
        port_count: int = None,
        product: str = None,
        protocol: str = None,
        reg: str = None,
        related_domain: List[str] = None,
        related_ip: List[str] = None,
        resource_id: str = None,
        resource_name: str = None,
        root_domain: str = None,
        serial_number: str = None,
        service: str = None,
        source: str = None,
        status: str = None,
        sub_domain: str = None,
        tag_list: List[main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssetsTagList] = None,
        web_name: str = None,
        web_url: str = None,
        web_version: str = None,
    ):
        # The public key algorithm of the certificate.
        self.algorithm = algorithm
        # The list of application components.
        self.application_list = application_list
        # The number of cloud assets associated with the IP address.
        self.asset_count = asset_count
        # The asset details. The value is a JSON string and is returned only in the subdomain scenario. Keys include portPreview (port preview list), portTotalCount, urlCount, pageUrlCount, apiUrlCount, staticUrlCount, and apiCount.
        self.asset_detail = asset_detail
        # The associated cloud asset information.
        self.asset_info = asset_info
        # The organization of the certificate subject.
        self.brand = brand
        # The certificate type.
        self.cert_type = cert_type
        # The certificate version.
        self.cert_version = cert_version
        # The country to which the IP address belongs.
        self.country = country
        # The creation time. The value is a UNIX timestamp in milliseconds. In the subdomain scenario, this is the WHOIS registration time. In the certificate scenario, this is the effective period of the certificate. In the website scenario, this is the discovery time.
        self.create_time = create_time
        # The WHOIS name server information. The value is a raw string and may be a JSON array string.
        self.dns = dns
        # The subdomain. In the domain name details scenario, this is a concatenation of the domain name and port. In the cloud resource scenario, this is the asset key.
        self.domain = domain
        # The original WHOIS domain name status.
        self.domain_status = domain_status
        # The expiration time. The value is a UNIX timestamp in milliseconds. In the subdomain scenario, this is the WHOIS expiration time. In the certificate scenario, this is the expiration time of the certificate.
        self.expire_time = expire_time
        # The ISP to which the IP address belongs.
        self.isp = isp
        # The ID of the asset record.
        self.id = id
        # The IP address.
        self.ip_address = ip_address
        # The organization of the certificate issuer.
        self.issuer = issuer
        # The certificate status. Valid values:
        # - **ASSIGNED**: Normal.
        # - **EXPIRED**: Expired.
        # - **INVALID**: Invalid.
        self.license_status = license_status
        # The owning department. This field is returned only in the subdomain scenario.
        self.owner_department = owner_department
        # The port.
        self.port = port
        # The number of open ports for the IP address.
        self.port_count = port_count
        # The product fingerprint.
        self.product = product
        # The protocol.
        self.protocol = protocol
        # The domain name registrar.
        self.reg = reg
        # The list of associated domain names.
        self.related_domain = related_domain
        # The list of associated IP addresses.
        self.related_ip = related_ip
        # The ID of the cloud resource associated with the certificate.
        self.resource_id = resource_id
        # The name of the cloud resource associated with the certificate.
        self.resource_name = resource_name
        # The root domain name.
        self.root_domain = root_domain
        # The certificate serial number sequence.
        self.serial_number = serial_number
        # The service fingerprint.
        self.service = service
        # The asset source. Valid values:
        # - **CLOUD_ASSET**: Cloud asset.
        # - **MULTI_CLOUD_ASSET**: Multi-cloud asset.
        # - **OUT_CLOUD**: Asset outside the cloud.
        # - **BLUE_TEAM_SCAN**: Blue team scan.
        # - **ALIYUN_OPENAPI**: Alibaba Cloud OpenAPI.
        # - **BLUE_TEAM_CUSTOM_FEATURE**: Blue team custom feature.
        self.source = source
        # The ownership status of the asset. Valid values:
        # - **ASSIGNED**: Confirmed.
        # - **UNCONFIRMED**: Unconfirmed.
        # - **UNDER_INVESTIGATION**: Under investigation.
        # - **IGNORED**: Ignored.
        # - **NOT_OWNED**: Not owned.
        self.status = status
        # The subdomain to which the website belongs.
        self.sub_domain = sub_domain
        # The list of asset tags. The list returns only TagId.
        self.tag_list = tag_list
        # The website name. This field is not returned in the current version.
        self.web_name = web_name
        # The website URL.
        self.web_url = web_url
        # The website version. This field is not returned in the current version.
        self.web_version = web_version

    def validate(self):
        if self.asset_info:
            self.asset_info.validate()
        if self.tag_list:
            for v1 in self.tag_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.application_list is not None:
            result['ApplicationList'] = self.application_list

        if self.asset_count is not None:
            result['AssetCount'] = self.asset_count

        if self.asset_detail is not None:
            result['AssetDetail'] = self.asset_detail

        if self.asset_info is not None:
            result['AssetInfo'] = self.asset_info.to_map()

        if self.brand is not None:
            result['Brand'] = self.brand

        if self.cert_type is not None:
            result['CertType'] = self.cert_type

        if self.cert_version is not None:
            result['CertVersion'] = self.cert_version

        if self.country is not None:
            result['Country'] = self.country

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dns is not None:
            result['Dns'] = self.dns

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.domain_status is not None:
            result['DomainStatus'] = self.domain_status

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.isp is not None:
            result['ISP'] = self.isp

        if self.id is not None:
            result['Id'] = self.id

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.license_status is not None:
            result['LicenseStatus'] = self.license_status

        if self.owner_department is not None:
            result['OwnerDepartment'] = self.owner_department

        if self.port is not None:
            result['Port'] = self.port

        if self.port_count is not None:
            result['PortCount'] = self.port_count

        if self.product is not None:
            result['Product'] = self.product

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.reg is not None:
            result['Reg'] = self.reg

        if self.related_domain is not None:
            result['RelatedDomain'] = self.related_domain

        if self.related_ip is not None:
            result['RelatedIP'] = self.related_ip

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_name is not None:
            result['ResourceName'] = self.resource_name

        if self.root_domain is not None:
            result['RootDomain'] = self.root_domain

        if self.serial_number is not None:
            result['SerialNumber'] = self.serial_number

        if self.service is not None:
            result['Service'] = self.service

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        if self.sub_domain is not None:
            result['SubDomain'] = self.sub_domain

        result['TagList'] = []
        if self.tag_list is not None:
            for k1 in self.tag_list:
                result['TagList'].append(k1.to_map() if k1 else None)

        if self.web_name is not None:
            result['WebName'] = self.web_name

        if self.web_url is not None:
            result['WebUrl'] = self.web_url

        if self.web_version is not None:
            result['WebVersion'] = self.web_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('ApplicationList') is not None:
            self.application_list = m.get('ApplicationList')

        if m.get('AssetCount') is not None:
            self.asset_count = m.get('AssetCount')

        if m.get('AssetDetail') is not None:
            self.asset_detail = m.get('AssetDetail')

        if m.get('AssetInfo') is not None:
            temp_model = main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssetsAssetInfo()
            self.asset_info = temp_model.from_map(m.get('AssetInfo'))

        if m.get('Brand') is not None:
            self.brand = m.get('Brand')

        if m.get('CertType') is not None:
            self.cert_type = m.get('CertType')

        if m.get('CertVersion') is not None:
            self.cert_version = m.get('CertVersion')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Dns') is not None:
            self.dns = m.get('Dns')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('DomainStatus') is not None:
            self.domain_status = m.get('DomainStatus')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('ISP') is not None:
            self.isp = m.get('ISP')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('LicenseStatus') is not None:
            self.license_status = m.get('LicenseStatus')

        if m.get('OwnerDepartment') is not None:
            self.owner_department = m.get('OwnerDepartment')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('PortCount') is not None:
            self.port_count = m.get('PortCount')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Reg') is not None:
            self.reg = m.get('Reg')

        if m.get('RelatedDomain') is not None:
            self.related_domain = m.get('RelatedDomain')

        if m.get('RelatedIP') is not None:
            self.related_ip = m.get('RelatedIP')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceName') is not None:
            self.resource_name = m.get('ResourceName')

        if m.get('RootDomain') is not None:
            self.root_domain = m.get('RootDomain')

        if m.get('SerialNumber') is not None:
            self.serial_number = m.get('SerialNumber')

        if m.get('Service') is not None:
            self.service = m.get('Service')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubDomain') is not None:
            self.sub_domain = m.get('SubDomain')

        self.tag_list = []
        if m.get('TagList') is not None:
            for k1 in m.get('TagList'):
                temp_model = main_models.ListDiscoveryAssetsResponseBodyDiscoveryAssetsTagList()
                self.tag_list.append(temp_model.from_map(k1))

        if m.get('WebName') is not None:
            self.web_name = m.get('WebName')

        if m.get('WebUrl') is not None:
            self.web_url = m.get('WebUrl')

        if m.get('WebVersion') is not None:
            self.web_version = m.get('WebVersion')

        return self

class ListDiscoveryAssetsResponseBodyDiscoveryAssetsTagList(DaraModel):
    def __init__(
        self,
        tag_id: int = None,
    ):
        # The tag ID.
        self.tag_id = tag_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_id is not None:
            result['TagId'] = self.tag_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagId') is not None:
            self.tag_id = m.get('TagId')

        return self

class ListDiscoveryAssetsResponseBodyDiscoveryAssetsAssetInfo(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        instance_id: str = None,
        instance_name: str = None,
        region_id: str = None,
        vendor: int = None,
    ):
        # The subtype of the cloud asset.
        self.asset_sub_type = asset_sub_type
        # The cloud asset type.
        self.asset_type = asset_type
        # The instance ID of the cloud asset.
        self.instance_id = instance_id
        # The name of the cloud asset instance. If the name is empty, the instance ID is returned.
        self.instance_name = instance_name
        # The region ID of the cloud asset.
        self.region_id = region_id
        # The vendor of the cloud asset. A value of 0 indicates Alibaba Cloud.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

