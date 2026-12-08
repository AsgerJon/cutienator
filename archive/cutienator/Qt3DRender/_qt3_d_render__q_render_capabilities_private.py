"""
Qt3DRender::QRenderCapabilitiesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapabilities_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderCapabilitiesPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate, QStringList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderCapabilitiesPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderCapabilitiesPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QRenderCapabilitiesPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DRender::QRenderCapabilitiesPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderCapabilitiesPrivate that has a
  ritual and that Python can call so far, 3 names in all: 'q_func', 'get',
  'toString'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::QRenderCapabilitiesPrivate that Python can read
  are attributes, 25 in all: 'm_valid', 'm_api', 'm_profile',
  'm_majorVersion', 'm_minorVersion', 'm_extensions', 'm_vendor',
  'm_renderer', 'm_version', 'm_glslVersion', 'm_maxSamples',
  'm_maxTextureSize', 'm_maxTextureUnits', 'm_maxTextureLayers',
  'm_supportsUBO', 'm_maxUBOSize', 'm_maxUBOBindings', 'm_supportsSSBO',
  'm_maxSSBOSize', 'm_maxSSBOBindings', 'm_supportsImageStore',
  'm_maxImageUnits', 'm_supportCompute', 'm_maxComputeInvocations',
  'm_maxComputeSharedMemorySize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderCapabilities
    *Qt3DRender::QRenderCapabilitiesPrivate::q_func() const': takes in Python
    what 'QRenderCapabilities
    *Qt3DRender::QRenderCapabilitiesPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderCapabilitiesPrivate is created at the first
    use, not by 'Qt3DRender::QRenderCapabilitiesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderCapabilitiesPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DRender.QRenderCapabilities'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DRender.QRenderCapabilities],
  ) -> Optional[QRenderCapabilitiesPrivate]:
    """
    Calls Qt's 'const QRenderCapabilitiesPrivate
    *Qt3DRender::QRenderCapabilitiesPrivate::get(const QRenderCapabilities
    *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapabilitiesprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DRender.QRenderCapabilities]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRenderCapabilitiesPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRenderCapabilitiesPrivate
    #      *Qt3DRender::QRenderCapabilitiesPrivate::get(const
    #      QRenderCapabilities *q)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivate3getEPKNS_19QRend'
        'erCapabilitiesE',
        CuteMixin._addressOf(q),
    )
    return QRenderCapabilitiesPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderCapabilitiesPrivate'

  #  A C++ Qt3DRender::QRenderCapabilitiesPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderCapabilitiesPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderCapabilitiesPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_valid = Field()
  m_api = Field()
  m_profile = Field()
  m_majorVersion = Field()
  m_minorVersion = Field()
  m_extensions = Field()
  m_vendor = Field()
  m_renderer = Field()
  m_version = Field()
  m_glslVersion = Field()
  m_maxSamples = Field()
  m_maxTextureSize = Field()
  m_maxTextureUnits = Field()
  m_maxTextureLayers = Field()
  m_supportsUBO = Field()
  m_maxUBOSize = Field()
  m_maxUBOBindings = Field()
  m_supportsSSBO = Field()
  m_maxSSBOSize = Field()
  m_maxSSBOBindings = Field()
  m_supportsImageStore = Field()
  m_maxImageUnits = Field()
  m_supportCompute = Field()
  m_maxComputeInvocations = Field()
  m_maxComputeSharedMemorySize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_valid'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_valid
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate7m_valid',
    )

  @m_api.GET
  def _getM_api(self) -> Qt3DRender.QRenderCapabilities.API:
    """
    Reads Qt's data member 'Qt3DRender::QRenderCapabilities::API
    Qt3DRender::QRenderCapabilitiesPrivate::m_api'.
    """
    #  reads the data member QRenderCapabilities::API
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_api
    return Qt3DRender.QRenderCapabilities.API(self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate5m_api',
    ))

  @m_profile.GET
  def _getM_profile(self) -> Qt3DRender.QRenderCapabilities.Profile:
    """
    Reads Qt's data member 'Qt3DRender::QRenderCapabilities::Profile
    Qt3DRender::QRenderCapabilitiesPrivate::m_profile'.
    """
    #  reads the data member QRenderCapabilities::Profile
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_profile
    return Qt3DRender.QRenderCapabilities.Profile(self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate9m_profile',
    ))

  @m_majorVersion.GET
  def _getM_majorVersion(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_majorVersio'
        'n',
    )

  @m_minorVersion.GET
  def _getM_minorVersion(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_minorVersio'
        'n',
    )

  @m_extensions.GET
  def _getM_extensions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    Qt3DRender::QRenderCapabilitiesPrivate::m_extensions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderCapabilitiesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_extensions
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_extensions',
    )
    return QStringList._cuteInside(address, self)

  @m_vendor.GET
  def _getM_vendor(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_vendor'.
    """
    #  reads the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_vendor
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate8m_vendor',
    )

  @m_renderer.GET
  def _getM_renderer(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_renderer'.
    """
    #  reads the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_renderer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate10m_renderer',
    )

  @m_version.GET
  def _getM_version(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_version'.
    """
    #  reads the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_version
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate9m_version',
    )

  @m_glslVersion.GET
  def _getM_glslVersion(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion'.
    """
    #  reads the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_glslVersion',
    )

  @m_maxSamples.GET
  def _getM_maxSamples(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxSamples',
    )

  @m_maxTextureSize.GET
  def _getM_maxTextureSize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxTextureS'
        'ize',
    )

  @m_maxTextureUnits.GET
  def _getM_maxTextureUnits(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxTextureU'
        'nits',
    )

  @m_maxTextureLayers.GET
  def _getM_maxTextureLayers(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate18m_maxTextureL'
        'ayers',
    )

  @m_supportsUBO.GET
  def _getM_supportsUBO(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_supportsUBO',
    )

  @m_maxUBOSize.GET
  def _getM_maxUBOSize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxUBOSize',
    )

  @m_maxUBOBindings.GET
  def _getM_maxUBOBindings(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxUBOBindi'
        'ngs',
    )

  @m_supportsSSBO.GET
  def _getM_supportsSSBO(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_supportsSSB'
        'O',
    )

  @m_maxSSBOSize.GET
  def _getM_maxSSBOSize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_maxSSBOSize',
    )

  @m_maxSSBOBindings.GET
  def _getM_maxSSBOBindings(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxSSBOBind'
        'ings',
    )

  @m_supportsImageStore.GET
  def _getM_supportsImageStore(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate20m_supportsIma'
        'geStore',
    )

  @m_maxImageUnits.GET
  def _getM_maxImageUnits(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate15m_maxImageUni'
        'ts',
    )

  @m_supportCompute.GET
  def _getM_supportCompute(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_supportComp'
        'ute',
    )

  @m_maxComputeInvocations.GET
  def _getM_maxComputeInvocations(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate23m_maxComputeI'
        'nvocations',
    )

  @m_maxComputeSharedMemorySize.GET
  def _getM_maxComputeSharedMemorySize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeSharedMemorySize'.
    """
    #  reads the data member int Qt3DRender::QRenderCapabilitiesPrivate::
    #      m_maxComputeSharedMemorySize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate28m_maxComputeS'
        'haredMemorySize',
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::QRenderCapabilitiesPrivate::toString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapabilitiesprivate.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::QRenderCapabilitiesPrivate::toString() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender26QRenderCapabilitiesPrivate8toStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_valid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_valid
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate7m_valid', value,
    )

  @m_api.SET
  def _setM_api(self, value: Qt3DRender.QRenderCapabilities.API) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderCapabilities::API
    Qt3DRender::QRenderCapabilitiesPrivate::m_api'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderCapabilities.API):
      raise TypeException('m_api', value, Qt3DRender.QRenderCapabilities.API)
    #  writes the data member QRenderCapabilities::API
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_api
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate5m_api',
        value.value,
    )

  @m_profile.SET
  def _setM_profile(
      self,
      value: Qt3DRender.QRenderCapabilities.Profile,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderCapabilities::Profile
    Qt3DRender::QRenderCapabilitiesPrivate::m_profile'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderCapabilities.Profile):
      raise TypeException(
          'm_profile', value, Qt3DRender.QRenderCapabilities.Profile)
    #  writes the data member QRenderCapabilities::Profile
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_profile
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate9m_profile',
        value.value,
    )

  @m_majorVersion.SET
  def _setM_majorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_majorVersion', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_majorVersio'
        'n',
        value,
    )

  @m_minorVersion.SET
  def _setM_minorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minorVersion', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_minorVersio'
        'n',
        value,
    )

  @m_extensions.SET
  def _setM_extensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    Qt3DRender::QRenderCapabilitiesPrivate::m_extensions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_extensions', value, QStringList)
    #  writes the data member QStringList
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_extensions
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_extensions',
        self._valueOf(value),
    )

  @m_vendor.SET
  def _setM_vendor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_vendor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_vendor', value, str)
    #  writes the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_vendor
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate8m_vendor',
        value,
    )

  @m_renderer.SET
  def _setM_renderer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_renderer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_renderer', value, str)
    #  writes the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate10m_renderer',
        value,
    )

  @m_version.SET
  def _setM_version(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_version', value, str)
    #  writes the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_version
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate9m_version',
        value,
    )

  @m_glslVersion.SET
  def _setM_glslVersion(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_glslVersion', value, str)
    #  writes the data member QString
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_glslVersion',
        value,
    )

  @m_maxSamples.SET
  def _setM_maxSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxSamples', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxSamples',
        value,
    )

  @m_maxTextureSize.SET
  def _setM_maxTextureSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureSize', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxTextureS'
        'ize',
        value,
    )

  @m_maxTextureUnits.SET
  def _setM_maxTextureUnits(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureUnits', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxTextureU'
        'nits',
        value,
    )

  @m_maxTextureLayers.SET
  def _setM_maxTextureLayers(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureLayers', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate18m_maxTextureL'
        'ayers',
        value,
    )

  @m_supportsUBO.SET
  def _setM_supportsUBO(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsUBO', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_supportsUBO',
        value,
    )

  @m_maxUBOSize.SET
  def _setM_maxUBOSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxUBOSize', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxUBOSize',
        value,
    )

  @m_maxUBOBindings.SET
  def _setM_maxUBOBindings(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxUBOBindings', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxUBOBindi'
        'ngs',
        value,
    )

  @m_supportsSSBO.SET
  def _setM_supportsSSBO(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsSSBO', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_supportsSSB'
        'O',
        value,
    )

  @m_maxSSBOSize.SET
  def _setM_maxSSBOSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxSSBOSize', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_maxSSBOSize',
        value,
    )

  @m_maxSSBOBindings.SET
  def _setM_maxSSBOBindings(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxSSBOBindings', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxSSBOBind'
        'ings',
        value,
    )

  @m_supportsImageStore.SET
  def _setM_supportsImageStore(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsImageStore', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate20m_supportsIma'
        'geStore',
        value,
    )

  @m_maxImageUnits.SET
  def _setM_maxImageUnits(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxImageUnits', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate15m_maxImageUni'
        'ts',
        value,
    )

  @m_supportCompute.SET
  def _setM_supportCompute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportCompute', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_supportComp'
        'ute',
        value,
    )

  @m_maxComputeInvocations.SET
  def _setM_maxComputeInvocations(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxComputeInvocations', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate23m_maxComputeI'
        'nvocations',
        value,
    )

  @m_maxComputeSharedMemorySize.SET
  def _setM_maxComputeSharedMemorySize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeSharedMemorySize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxComputeSharedMemorySize', value, int)
    #  writes the data member int Qt3DRender::QRenderCapabilitiesPrivate::
    #      m_maxComputeSharedMemorySize
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate28m_maxComputeS'
        'haredMemorySize',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderCapabilitiesPrivate::QRenderCapabilitiesPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapabilitiesprivate.html
    """
    #  Qt3DRender::QRenderCapabilitiesPrivate::QRenderCapabilitiesPrivate()
    self._noteCreation(QRenderCapabilitiesPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivateC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def q_func(self) -> Optional[Qt3DRender.QRenderCapabilities]:
    """
    Calls Qt's 'QRenderCapabilities
    *Qt3DRender::QRenderCapabilitiesPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapabilitiesprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderCapabilities]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderCapabilities *Qt3DRender::QRenderCapabilitiesPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderCapabilities._cuteAt(address)
