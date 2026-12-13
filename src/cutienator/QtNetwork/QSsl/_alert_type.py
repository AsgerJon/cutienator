"""
AlertType is the enumerating class of 'QSsl::AlertType' of Qt, which Qt
writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class AlertType(CuteNum, scoped=True, inside='QSsl'):
  """
  The enum 'QSsl::AlertType' of Qt, with the 34 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  CloseNotify = Kee[int](0)
  UnexpectedMessage = Kee[int](10)
  BadRecordMac = Kee[int](20)
  RecordOverflow = Kee[int](22)
  DecompressionFailure = Kee[int](30)
  HandshakeFailure = Kee[int](40)
  NoCertificate = Kee[int](41)
  BadCertificate = Kee[int](42)
  UnsupportedCertificate = Kee[int](43)
  CertificateRevoked = Kee[int](44)
  CertificateExpired = Kee[int](45)
  CertificateUnknown = Kee[int](46)
  IllegalParameter = Kee[int](47)
  UnknownCa = Kee[int](48)
  AccessDenied = Kee[int](49)
  DecodeError = Kee[int](50)
  DecryptError = Kee[int](51)
  ExportRestriction = Kee[int](60)
  ProtocolVersion = Kee[int](70)
  InsufficientSecurity = Kee[int](71)
  InternalError = Kee[int](80)
  InappropriateFallback = Kee[int](86)
  UserCancelled = Kee[int](90)
  NoRenegotiation = Kee[int](100)
  MissingExtension = Kee[int](109)
  UnsupportedExtension = Kee[int](110)
  CertificateUnobtainable = Kee[int](111)
  UnrecognizedName = Kee[int](112)
  BadCertificateStatusResponse = Kee[int](113)
  BadCertificateHashValue = Kee[int](114)
  UnknownPskIdentity = Kee[int](115)
  CertificateRequired = Kee[int](116)
  NoApplicationProtocol = Kee[int](120)
  UnknownAlertMessage = Kee[int](255)
