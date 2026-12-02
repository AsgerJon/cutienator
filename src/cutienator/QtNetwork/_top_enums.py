"""
The 4 enums Qt writes at the top of QtNetwork, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class AddressClassification(CuteNum):
  """
  The enum 'AddressClassification' of Qt, with the 11 names Qt gives in it.
  """

  LoopbackAddress = Kee[int](1)
  LocalNetAddress = Kee[int](2)
  LinkLocalAddress = Kee[int](3)
  MulticastAddress = Kee[int](4)
  BroadcastAddress = Kee[int](5)
  GlobalAddress = Kee[int](16)
  TestNetworkAddress = Kee[int](17)
  PrivateNetworkAddress = Kee[int](18)
  UniqueLocalAddress = Kee[int](19)
  SiteLocalAddress = Kee[int](20)
  UnknownAddress = Kee[int](0)


class QDtlsError(CuteNum, scoped=True):
  """
  The enum 'QDtlsError' of Qt, with the 9 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  NoError = Kee[int](0)
  InvalidInputParameters = Kee[int](1)
  InvalidOperation = Kee[int](2)
  UnderlyingSocketError = Kee[int](3)
  RemoteClosedConnectionError = Kee[int](4)
  PeerVerificationError = Kee[int](5)
  TlsInitializationError = Kee[int](6)
  TlsFatalError = Kee[int](7)
  TlsNonFatalError = Kee[int](8)


class QOcspCertificateStatus(CuteNum, scoped=True):
  """
  The enum 'QOcspCertificateStatus' of Qt, with the 3 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Good = Kee[int](0)
  Revoked = Kee[int](1)
  Unknown = Kee[int](2)


class QOcspRevocationReason(CuteNum, scoped=True):
  """
  The enum 'QOcspRevocationReason' of Qt, with the 9 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](-1)
  Unspecified = Kee[int](0)
  KeyCompromise = Kee[int](1)
  CACompromise = Kee[int](2)
  AffiliationChanged = Kee[int](3)
  Superseded = Kee[int](4)
  CessationOfOperation = Kee[int](5)
  CertificateHold = Kee[int](6)
  RemoveFromCRL = Kee[int](7)
