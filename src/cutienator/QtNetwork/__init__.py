"""
The 'cutienator.QtNetwork' package provides the cute classes of the part
of Qt named QtNetwork, under the name PySide6 has for it.

  from cutienator.QtNetwork import QDnsDomainNameRecord

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QDnsDomainNameRecord',
    'QDnsHostAddressRecord',
    'QDnsMailExchangeRecord',
    'QDnsServiceRecord',
    'QDnsTextRecord',
    'QHttp1Configuration',
    'QHttp2Configuration',
    'QHttpHeaderRangeSpec',
    'QIPv6Address',
    'QOcspResponse',
    'QSslCertificateExtension',
    'QHttpHeaderRangeSet',
    'QSslKeyingMaterial',
    'QFormDataBuilder',
    'QSslCipher',
    'QSslEllipticCurve',
    'QAuthenticator',
    'QDnsTlsAssociationRecord',
    'QHostAddress',
    'QHstsPolicy',
    'QHttpHeaders',
    'QLocalSocket',
    'QNetworkCookie',
    'QNetworkInformation',
    'QNetworkInterface',
    'QNetworkProxyQuery',
    'QSslDiffieHellmanParameters',
    'QSslKey',
    'QSslPreSharedKeyAuthenticator',
    'QFormDataPartBuilder',
    'QHostInfo',
    'QLocalServer',
    'QNetworkAddressEntry',
    'QNetworkCacheMetaData',
    'QNetworkCookieJar',
    'QNetworkProxyFactory',
    'QSslCertificate',
    'QAbstractNetworkCache',
    'QSslError',
    'QNetworkProxy',
    'QAbstractSocket',
    'QSslConfiguration',
    'QNetworkRequest',
    'QTcpSocket',
    'QSslSocket',
    'QNetworkDatagram',
    'QNetworkDiskCache',
    'QDnsLookup',
    'QHttpPart',
    'QNetworkRequestFactory',
    'QSctpSocket',
    'QUdpSocket',
    'QDtls',
    'QDtlsClientVerifier',
    'QHttpMultiPart',
    'QTcpServer',
    'QNetworkAccessManager',
    'QNetworkReply',
    'QSctpServer',
    'QSslServer',
    'QRestAccessManager',
    'QRestReply',
    'QDtlsError',
    'QOcspCertificateStatus',
    'QOcspRevocationReason',
    'QSsl',
    'QPasswordDigestor',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_dns_domain_name_record import QDnsDomainNameRecord
  from ._q_dns_host_address_record import QDnsHostAddressRecord
  from ._q_dns_mail_exchange_record import QDnsMailExchangeRecord
  from ._q_dns_service_record import QDnsServiceRecord
  from ._q_dns_text_record import QDnsTextRecord
  from ._q_http1_configuration import QHttp1Configuration
  from ._q_http2_configuration import QHttp2Configuration
  from ._q_http_header_range_spec import QHttpHeaderRangeSpec
  from ._q_i_pv6_address import QIPv6Address
  from ._q_ocsp_response import QOcspResponse
  from ._q_ssl_certificate_extension import QSslCertificateExtension
  from ._q_http_header_range_set import QHttpHeaderRangeSet
  from ._q_ssl_keying_material import QSslKeyingMaterial
  from ._q_form_data_builder import QFormDataBuilder
  from ._q_ssl_cipher import QSslCipher
  from ._q_ssl_elliptic_curve import QSslEllipticCurve
  from ._q_authenticator import QAuthenticator
  from ._q_dns_tls_association_record import QDnsTlsAssociationRecord
  from ._q_host_address import QHostAddress
  from ._q_hsts_policy import QHstsPolicy
  from ._q_http_headers import QHttpHeaders
  from ._q_local_socket import QLocalSocket
  from ._q_network_cookie import QNetworkCookie
  from ._q_network_information import QNetworkInformation
  from ._q_network_interface import QNetworkInterface
  from ._q_network_proxy_query import QNetworkProxyQuery
  from ._q_ssl_diffie_hellman_parameters import QSslDiffieHellmanParameters
  from ._q_ssl_key import QSslKey
  from ._q_ssl_pre_shared_key_authenticator import (
      QSslPreSharedKeyAuthenticator)
  from ._q_form_data_part_builder import QFormDataPartBuilder
  from ._q_host_info import QHostInfo
  from ._q_local_server import QLocalServer
  from ._q_network_address_entry import QNetworkAddressEntry
  from ._q_network_cache_meta_data import QNetworkCacheMetaData
  from ._q_network_cookie_jar import QNetworkCookieJar
  from ._q_network_proxy_factory import QNetworkProxyFactory
  from ._q_ssl_certificate import QSslCertificate
  from ._q_abstract_network_cache import QAbstractNetworkCache
  from ._q_ssl_error import QSslError
  from ._q_network_proxy import QNetworkProxy
  from ._q_abstract_socket import QAbstractSocket
  from ._q_ssl_configuration import QSslConfiguration
  from ._q_network_request import QNetworkRequest
  from ._q_tcp_socket import QTcpSocket
  from ._q_ssl_socket import QSslSocket
  from ._q_network_datagram import QNetworkDatagram
  from ._q_network_disk_cache import QNetworkDiskCache
  from ._q_dns_lookup import QDnsLookup
  from ._q_http_part import QHttpPart
  from ._q_network_request_factory import QNetworkRequestFactory
  from ._q_sctp_socket import QSctpSocket
  from ._q_udp_socket import QUdpSocket
  from ._q_dtls import QDtls
  from ._q_dtls_client_verifier import QDtlsClientVerifier
  from ._q_http_multi_part import QHttpMultiPart
  from ._q_tcp_server import QTcpServer
  from ._q_network_access_manager import QNetworkAccessManager
  from ._q_network_reply import QNetworkReply
  from ._q_sctp_server import QSctpServer
  from ._q_ssl_server import QSslServer
  from ._q_rest_access_manager import QRestAccessManager
  from ._q_rest_reply import QRestReply
  from ._q_dtls_error import QDtlsError
  from ._q_ocsp_certificate_status import QOcspCertificateStatus
  from ._q_ocsp_revocation_reason import QOcspRevocationReason
  from . import QSsl
  from . import QPasswordDigestor
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QDnsDomainNameRecord': '_q_dns_domain_name_record',
      'QDnsHostAddressRecord': '_q_dns_host_address_record',
      'QDnsMailExchangeRecord': '_q_dns_mail_exchange_record',
      'QDnsServiceRecord': '_q_dns_service_record',
      'QDnsTextRecord': '_q_dns_text_record',
      'QHttp1Configuration': '_q_http1_configuration',
      'QHttp2Configuration': '_q_http2_configuration',
      'QHttpHeaderRangeSpec': '_q_http_header_range_spec',
      'QIPv6Address': '_q_i_pv6_address',
      'QOcspResponse': '_q_ocsp_response',
      'QSslCertificateExtension': '_q_ssl_certificate_extension',
      'QHttpHeaderRangeSet': '_q_http_header_range_set',
      'QSslKeyingMaterial': '_q_ssl_keying_material',
      'QFormDataBuilder': '_q_form_data_builder',
      'QSslCipher': '_q_ssl_cipher',
      'QSslEllipticCurve': '_q_ssl_elliptic_curve',
      'QAuthenticator': '_q_authenticator',
      'QDnsTlsAssociationRecord': '_q_dns_tls_association_record',
      'QHostAddress': '_q_host_address',
      'QHstsPolicy': '_q_hsts_policy',
      'QHttpHeaders': '_q_http_headers',
      'QLocalSocket': '_q_local_socket',
      'QNetworkCookie': '_q_network_cookie',
      'QNetworkInformation': '_q_network_information',
      'QNetworkInterface': '_q_network_interface',
      'QNetworkProxyQuery': '_q_network_proxy_query',
      'QSslDiffieHellmanParameters': '_q_ssl_diffie_hellman_parameters',
      'QSslKey': '_q_ssl_key',
      'QSslPreSharedKeyAuthenticator': '_q_ssl_pre_shared_key_authenticator',
      'QFormDataPartBuilder': '_q_form_data_part_builder',
      'QHostInfo': '_q_host_info',
      'QLocalServer': '_q_local_server',
      'QNetworkAddressEntry': '_q_network_address_entry',
      'QNetworkCacheMetaData': '_q_network_cache_meta_data',
      'QNetworkCookieJar': '_q_network_cookie_jar',
      'QNetworkProxyFactory': '_q_network_proxy_factory',
      'QSslCertificate': '_q_ssl_certificate',
      'QAbstractNetworkCache': '_q_abstract_network_cache',
      'QSslError': '_q_ssl_error',
      'QNetworkProxy': '_q_network_proxy',
      'QAbstractSocket': '_q_abstract_socket',
      'QSslConfiguration': '_q_ssl_configuration',
      'QNetworkRequest': '_q_network_request',
      'QTcpSocket': '_q_tcp_socket',
      'QSslSocket': '_q_ssl_socket',
      'QNetworkDatagram': '_q_network_datagram',
      'QNetworkDiskCache': '_q_network_disk_cache',
      'QDnsLookup': '_q_dns_lookup',
      'QHttpPart': '_q_http_part',
      'QNetworkRequestFactory': '_q_network_request_factory',
      'QSctpSocket': '_q_sctp_socket',
      'QUdpSocket': '_q_udp_socket',
      'QDtls': '_q_dtls',
      'QDtlsClientVerifier': '_q_dtls_client_verifier',
      'QHttpMultiPart': '_q_http_multi_part',
      'QTcpServer': '_q_tcp_server',
      'QNetworkAccessManager': '_q_network_access_manager',
      'QNetworkReply': '_q_network_reply',
      'QSctpServer': '_q_sctp_server',
      'QSslServer': '_q_ssl_server',
      'QRestAccessManager': '_q_rest_access_manager',
      'QRestReply': '_q_rest_reply',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'QDtlsError': '_q_dtls_error',
      'QOcspCertificateStatus': '_q_ocsp_certificate_status',
      'QOcspRevocationReason': '_q_ocsp_revocation_reason',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QSsl',
      'QPasswordDigestor',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_dtls_client_verifier',
       'QDtlsClientVerifier.GeneratorParameters'):
          'QDtlsClientVerifier.GeneratorParameters',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtNetwork import QDnsDomainNameRecord'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
