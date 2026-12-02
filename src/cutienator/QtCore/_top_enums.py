"""
The 14 enums Qt writes at the top of QtCore, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class AceLeadingDot(CuteNum):
  """The enum 'AceLeadingDot' of Qt, with the 2 names Qt gives in it."""

  AllowLeadingDot = Kee[int](0)
  ForbidLeadingDot = Kee[int](1)


class AceOperation(CuteNum):
  """The enum 'AceOperation' of Qt, with the 2 names Qt gives in it."""

  ToAceOnly = Kee[int](0)
  NormalizeAce = Kee[int](1)


class DataEndianness(CuteNum):
  """The enum 'DataEndianness' of Qt, with the 3 names Qt gives in it."""

  DetectEndianness = Kee[int](0)
  BigEndianness = Kee[int](1)
  LittleEndianness = Kee[int](2)


class FilterMountInfo(CuteNum, scoped=True):
  """
  The enum 'FilterMountInfo' of Qt, with the 2 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  All = Kee[int](0)
  Filtered = Kee[int](1)


class QCborKnownTags(CuteNum, scoped=True):
  """
  The enum 'QCborKnownTags' of Qt, with the 23 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  DateTimeString = Kee[int](0)
  UnixTime_t = Kee[int](1)
  PositiveBignum = Kee[int](2)
  NegativeBignum = Kee[int](3)
  Decimal = Kee[int](4)
  Bigfloat = Kee[int](5)
  COSE_Encrypt0 = Kee[int](16)
  COSE_Mac0 = Kee[int](17)
  COSE_Sign1 = Kee[int](18)
  ExpectedBase64url = Kee[int](21)
  ExpectedBase64 = Kee[int](22)
  ExpectedBase16 = Kee[int](23)
  EncodedCbor = Kee[int](24)
  Url = Kee[int](32)
  Base64url = Kee[int](33)
  Base64 = Kee[int](34)
  RegularExpression = Kee[int](35)
  MimeMessage = Kee[int](36)
  Uuid = Kee[int](37)
  COSE_Encrypt = Kee[int](96)
  COSE_Mac = Kee[int](97)
  COSE_Sign = Kee[int](98)
  Signature = Kee[int](55799)


class QCborSimpleType(CuteNum, scoped=True):
  """
  The enum 'QCborSimpleType' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  FALSE = Kee[int](20)
  TRUE = Kee[int](21)
  Null = Kee[int](22)
  Undefined = Kee[int](23)


class QRandomGeneratorControl(CuteNum):
  """
  The enum 'QRandomGeneratorControl' of Qt, with the 4 names Qt gives in it.
  """

  UseSystemRNG = Kee[int](1)
  SkipSystemRNG = Kee[int](2)
  SetRandomData = Kee[int](4)
  RandomDataMask = Kee[int](4294967280)


class QtMsgType(CuteNum):
  """The enum 'QtMsgType' of Qt, with the 6 names Qt gives in it."""

  QtDebugMsg = Kee[int](0)
  QtWarningMsg = Kee[int](1)
  QtCriticalMsg = Kee[int](2)
  QtFatalMsg = Kee[int](3)
  QtInfoMsg = Kee[int](4)
  QtSystemMsg = Kee[int](2)


class QtPluginMetaDataKeys(CuteNum, scoped=True):
  """
  The enum 'QtPluginMetaDataKeys' of Qt, with the 7 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  QtVersion = Kee[int](0)
  Requirements = Kee[int](1)
  IID = Kee[int](2)
  ClassName = Kee[int](3)
  MetaData = Kee[int](4)
  URI = Kee[int](5)
  IsDebug = Kee[int](6)


class QtPrivate_6_12_0(CuteNum):
  """The enum 'QtPrivate_6_12_0' of Qt, with the 1 names Qt gives in it."""

  QObjectPrivateVersion = Kee[int](396288)


class RNGType(CuteNum):
  """The enum 'RNGType' of Qt, with the 2 names Qt gives in it."""

  SystemRNG = Kee[int](0)
  MersenneTwister = Kee[int](1)


class StrayCharacterMode(CuteNum):
  """The enum 'StrayCharacterMode' of Qt, with the 2 names Qt gives in it."""

  TrailingJunkProhibited = Kee[int](0)
  TrailingJunkAllowed = Kee[int](1)


class X86CpuArchitectures(CuteNum):
  """
  The enum 'X86CpuArchitectures' of Qt, with the 75 names Qt gives in it.
  """

  CpuArchx8664 = Kee[int](1)
  CpuArchCore2 = Kee[int](7)
  CpuArchNHM = Kee[int](183)
  CpuArchWSM = Kee[int](183)
  CpuArchSNB = Kee[int](695)
  CpuArchIVB = Kee[int](1719)
  CpuArchHSW = Kee[int](16127)
  CpuArchBDW = Kee[int](16127)
  CpuArchBDX = Kee[int](16127)
  CpuArchSKL = Kee[int](16127)
  CpuArchSKX = Kee[int](1769215)
  CpuArchCLX = Kee[int](1769215)
  CpuArchCPX = Kee[int](1769215)
  CpuArchPLC = Kee[int](3931903)
  CpuArchSNC = Kee[int](515636991)
  CpuArchWLC = Kee[int](1606156031)
  CpuArchGLC = Kee[int](1610350335)
  CpuArchRPC = Kee[int](1610350335)
  CpuArchRWC = Kee[int](1610350335)
  CpuArchSLM = Kee[int](247)
  CpuArchGLM = Kee[int](247)
  CpuArchTNT = Kee[int](37748983)
  CpuArchGRT = Kee[int](1195392767)
  CpuArchCMT = Kee[int](26965196543)
  CpuArchCNL = Kee[int](3931903)
  CpuArchICL = Kee[int](515636991)
  CpuArchTGL = Kee[int](1606156031)
  CpuArchADL = Kee[int](1195392767)
  CpuArchRPL = Kee[int](1195392767)
  CpuArchMTL = Kee[int](26965196543)
  CpuArchARL = Kee[int](26965196543)
  CpuArchLNL = Kee[int](26965196543)
  CpuArchICX = Kee[int](515636991)
  CpuArchSPR = Kee[int](1610350335)
  CpuArchEMR = Kee[int](1610350335)
  CpuArchGNR = Kee[int](1610350335)
  CpuArchSRF = Kee[int](26965196543)
  CpuArchGRR = Kee[int](31260163839)
  CpuArchCWF = Kee[int](26965196543)
  CpuArchNehalem = Kee[int](183)
  CpuArchWestmere = Kee[int](183)
  CpuArchSandyBridge = Kee[int](695)
  CpuArchIvyBridge = Kee[int](1719)
  CpuArchHaswell = Kee[int](16127)
  CpuArchBroadwell = Kee[int](16127)
  CpuArchSkylake = Kee[int](16127)
  CpuArchSkylakeAvx512 = Kee[int](1769215)
  CpuArchCascadeLake = Kee[int](1769215)
  CpuArchCooperLake = Kee[int](1769215)
  CpuArchPalmCove = Kee[int](3931903)
  CpuArchCannonLake = Kee[int](3931903)
  CpuArchSunnyCove = Kee[int](515636991)
  CpuArchIceLakeClient = Kee[int](515636991)
  CpuArchIceLakeServer = Kee[int](515636991)
  CpuArchWillowCove = Kee[int](1606156031)
  CpuArchTigerLake = Kee[int](1606156031)
  CpuArchGoldenCove = Kee[int](1610350335)
  CpuArchAlderLake = Kee[int](1195392767)
  CpuArchRaptorCove = Kee[int](1610350335)
  CpuArchRaptorLake = Kee[int](1195392767)
  CpuArchRedwoodCove = Kee[int](1610350335)
  CpuArchMeteorLake = Kee[int](26965196543)
  CpuArchArrowLake = Kee[int](26965196543)
  CpuArchLunarLake = Kee[int](26965196543)
  CpuArchSapphireRapids = Kee[int](1610350335)
  CpuArchEmeraldRapids = Kee[int](1610350335)
  CpuArchGraniteRapids = Kee[int](1610350335)
  CpuArchSilvermont = Kee[int](247)
  CpuArchGoldmont = Kee[int](247)
  CpuArchTremont = Kee[int](37748983)
  CpuArchGracemont = Kee[int](1195392767)
  CpuArchCrestmont = Kee[int](26965196543)
  CpuArchGrandRidge = Kee[int](31260163839)
  CpuArchSierraForest = Kee[int](26965196543)
  CpuArchClearwaterForest = Kee[int](26965196543)


class X86CpuFeatures(CuteNum):
  """The enum 'X86CpuFeatures' of Qt, with the 36 names Qt gives in it."""

  CpuFeatureSSE2 = Kee[int](1)
  CpuFeatureSSE3 = Kee[int](2)
  CpuFeatureSSSE3 = Kee[int](4)
  CpuFeatureFMA = Kee[int](8)
  CpuFeatureSSE4_1 = Kee[int](16)
  CpuFeatureSSE4_2 = Kee[int](32)
  CpuFeatureMOVBE = Kee[int](64)
  CpuFeaturePOPCNT = Kee[int](128)
  CpuFeatureAES = Kee[int](256)
  CpuFeatureAVX = Kee[int](512)
  CpuFeatureF16C = Kee[int](1024)
  CpuFeatureBMI = Kee[int](2048)
  CpuFeatureAVX2 = Kee[int](4096)
  CpuFeatureBMI2 = Kee[int](8192)
  CpuFeatureAVX512F = Kee[int](16384)
  CpuFeatureAVX512DQ = Kee[int](32768)
  CpuFeatureAVX512IFMA = Kee[int](65536)
  CpuFeatureAVX512CD = Kee[int](131072)
  CpuFeatureSHA = Kee[int](262144)
  CpuFeatureAVX512BW = Kee[int](524288)
  CpuFeatureAVX512VL = Kee[int](1048576)
  CpuFeatureAVX512VBMI = Kee[int](2097152)
  CpuFeatureWAITPKG = Kee[int](4194304)
  CpuFeatureAVX512VBMI2 = Kee[int](8388608)
  CpuFeatureSHSTK = Kee[int](16777216)
  CpuFeatureGFNI = Kee[int](33554432)
  CpuFeatureVAES = Kee[int](67108864)
  CpuFeatureAVX512BITALG = Kee[int](134217728)
  CpuFeatureAVX512VPOPCNTDQ = Kee[int](268435456)
  CpuFeatureHYBRID = Kee[int](536870912)
  CpuFeatureIBT = Kee[int](1073741824)
  CpuFeatureAVX512FP16 = Kee[int](2147483648)
  CpuFeatureRAOINT = Kee[int](4294967296)
  CpuFeatureCMPCCXADD = Kee[int](8589934592)
  CpuFeatureAVXIFMA = Kee[int](17179869184)
  CpuFeatureLAM = Kee[int](34359738368)
