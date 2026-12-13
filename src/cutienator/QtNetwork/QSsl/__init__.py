"""
The namespace 'QSsl' of Qt, a package of 'cutienator.QtNetwork': what Qt
writes inside it, under the names C++ has for it.

  from cutienator.QtNetwork import QSsl
  QSsl.AlertLevel

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'AlertLevel',
    'AlertType',
    'AlternativeNameEntryType',
    'EncodingFormat',
    'ImplementedClass',
    'KeyAlgorithm',
    'KeyType',
    'SslOption',
    'SslOptions',
    'SslProtocol',
    'SupportedFeature',
    'EmailEntry',
    'DnsEntry',
    'IpAddressEntry',
    'Pem',
    'Der',
    'Opaque',
    'Rsa',
    'Dsa',
    'Ec',
    'Dh',
    'MlDsa',
    'PrivateKey',
    'PublicKey',
    'SslOptionDisableEmptyFragments',
    'SslOptionDisableSessionTickets',
    'SslOptionDisableCompression',
    'SslOptionDisableServerNameIndication',
    'SslOptionDisableLegacyRenegotiation',
    'SslOptionDisableSessionSharing',
    'SslOptionDisableSessionPersistence',
    'SslOptionDisableServerCipherPreference',
    'TlsV1_0',
    'TlsV1_1',
    'TlsV1_2',
    'AnyProtocol',
    'SecureProtocols',
    'TlsV1_0OrLater',
    'TlsV1_1OrLater',
    'TlsV1_2OrLater',
    'DtlsV1_0',
    'DtlsV1_0OrLater',
    'DtlsV1_2',
    'DtlsV1_2OrLater',
    'TlsV1_3',
    'TlsV1_3OrLater',
    'UnknownProtocol',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._alert_level import AlertLevel
  from ._alert_type import AlertType
  from ._alternative_name_entry_type import AlternativeNameEntryType
  from ._encoding_format import EncodingFormat
  from ._implemented_class import ImplementedClass
  from ._key_algorithm import KeyAlgorithm
  from ._key_type import KeyType
  from ._ssl_option import SslOption
  from ._ssl_option import SslOptions
  from ._ssl_protocol import SslProtocol
  from ._supported_feature import SupportedFeature

  EmailEntry = AlternativeNameEntryType.EmailEntry
  DnsEntry = AlternativeNameEntryType.DnsEntry
  IpAddressEntry = AlternativeNameEntryType.IpAddressEntry
  Pem = EncodingFormat.Pem
  Der = EncodingFormat.Der
  Opaque = KeyAlgorithm.Opaque
  Rsa = KeyAlgorithm.Rsa
  Dsa = KeyAlgorithm.Dsa
  Ec = KeyAlgorithm.Ec
  Dh = KeyAlgorithm.Dh
  MlDsa = KeyAlgorithm.MlDsa
  PrivateKey = KeyType.PrivateKey
  PublicKey = KeyType.PublicKey
  SslOptionDisableEmptyFragments = SslOption.SslOptionDisableEmptyFragments
  SslOptionDisableSessionTickets = SslOption.SslOptionDisableSessionTickets
  SslOptionDisableCompression = SslOption.SslOptionDisableCompression
  SslOptionDisableServerNameIndication = (
      SslOption.SslOptionDisableServerNameIndication)
  SslOptionDisableLegacyRenegotiation = (
      SslOption.SslOptionDisableLegacyRenegotiation)
  SslOptionDisableSessionSharing = SslOption.SslOptionDisableSessionSharing
  SslOptionDisableSessionPersistence = (
      SslOption.SslOptionDisableSessionPersistence)
  SslOptionDisableServerCipherPreference = (
      SslOption.SslOptionDisableServerCipherPreference)
  TlsV1_0 = SslProtocol.TlsV1_0
  TlsV1_1 = SslProtocol.TlsV1_1
  TlsV1_2 = SslProtocol.TlsV1_2
  AnyProtocol = SslProtocol.AnyProtocol
  SecureProtocols = SslProtocol.SecureProtocols
  TlsV1_0OrLater = SslProtocol.TlsV1_0OrLater
  TlsV1_1OrLater = SslProtocol.TlsV1_1OrLater
  TlsV1_2OrLater = SslProtocol.TlsV1_2OrLater
  DtlsV1_0 = SslProtocol.DtlsV1_0
  DtlsV1_0OrLater = SslProtocol.DtlsV1_0OrLater
  DtlsV1_2 = SslProtocol.DtlsV1_2
  DtlsV1_2OrLater = SslProtocol.DtlsV1_2OrLater
  TlsV1_3 = SslProtocol.TlsV1_3
  TlsV1_3OrLater = SslProtocol.TlsV1_3OrLater
  UnknownProtocol = SslProtocol.UnknownProtocol
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QSsl'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {}
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'AlertLevel': '_alert_level',
      'AlertType': '_alert_type',
      'AlternativeNameEntryType': '_alternative_name_entry_type',
      'EncodingFormat': '_encoding_format',
      'ImplementedClass': '_implemented_class',
      'KeyAlgorithm': '_key_algorithm',
      'KeyType': '_key_type',
      'SslOption': '_ssl_option',
      'SslOptions': '_ssl_option',
      'SslProtocol': '_ssl_protocol',
      'SupportedFeature': '_supported_feature',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'EmailEntry': 'AlternativeNameEntryType',
      'DnsEntry': 'AlternativeNameEntryType',
      'IpAddressEntry': 'AlternativeNameEntryType',
      'Pem': 'EncodingFormat',
      'Der': 'EncodingFormat',
      'Opaque': 'KeyAlgorithm',
      'Rsa': 'KeyAlgorithm',
      'Dsa': 'KeyAlgorithm',
      'Ec': 'KeyAlgorithm',
      'Dh': 'KeyAlgorithm',
      'MlDsa': 'KeyAlgorithm',
      'PrivateKey': 'KeyType',
      'PublicKey': 'KeyType',
      'SslOptionDisableEmptyFragments': 'SslOption',
      'SslOptionDisableSessionTickets': 'SslOption',
      'SslOptionDisableCompression': 'SslOption',
      'SslOptionDisableServerNameIndication': 'SslOption',
      'SslOptionDisableLegacyRenegotiation': 'SslOption',
      'SslOptionDisableSessionSharing': 'SslOption',
      'SslOptionDisableSessionPersistence': 'SslOption',
      'SslOptionDisableServerCipherPreference': 'SslOption',
      'TlsV1_0': 'SslProtocol',
      'TlsV1_1': 'SslProtocol',
      'TlsV1_2': 'SslProtocol',
      'AnyProtocol': 'SslProtocol',
      'SecureProtocols': 'SslProtocol',
      'TlsV1_0OrLater': 'SslProtocol',
      'TlsV1_1OrLater': 'SslProtocol',
      'TlsV1_2OrLater': 'SslProtocol',
      'DtlsV1_0': 'SslProtocol',
      'DtlsV1_0OrLater': 'SslProtocol',
      'DtlsV1_2': 'SslProtocol',
      'DtlsV1_2OrLater': 'SslProtocol',
      'TlsV1_3': 'SslProtocol',
      'TlsV1_3OrLater': 'SslProtocol',
      'UnknownProtocol': 'SslProtocol',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtNetwork.QSsl import AlertLevel'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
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
