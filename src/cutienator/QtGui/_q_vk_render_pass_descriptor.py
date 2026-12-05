"""
QVkRenderPassDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkRenderPassDescriptor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QRhiRenderPassDescriptor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiNativeHandles

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVkRenderPassDescriptor(QRhiRenderPassDescriptor):
  """
  The cute side of Qt's QVkRenderPassDescriptor: a plain Python object
  standing in front of one C++ QVkRenderPassDescriptor.

  It is built on the cute 'QRhiRenderPassDescriptor', as Qt's
  QVkRenderPassDescriptor is built on Qt's QRhiRenderPassDescriptor, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QVkRenderPassDescriptor that has a ritual and that
  Python can call so far, 6 names in all: 'destroy', 'isCompatible',
  'newCompatibleRenderPassDescriptor', 'serializedFormat', 'nativeHandles',
  'updateSerializedFormat'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QVkRenderPassDescriptor that Python can read are attributes, 9 in all:
  'rp', 'ownsRp', 'hasDepthStencil', 'hasDepthStencilResolve',
  'hasShadingRateMap', 'multiViewCount', 'serializedFormatData',
  'nativeHandlesStruct', 'lastActiveFrameSlot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkRenderPassDescriptor::~QVkRenderPassDescriptor()': the
    destructor: Python never removes a C++ QVkRenderPassDescriptor.
  - Qt's 'writes the data member VkRenderPass QVkRenderPassDescriptor::rp': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 leans on 'QVkRenderPassDescriptor.

  What to expect
  --------------

  - The C++ QVkRenderPassDescriptor is created at the first use, not by
    'QVkRenderPassDescriptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkRenderPassDescriptor.
  - Each name of Qt's QVkRenderPassDescriptor that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkRenderPassDescriptor'

  #  A C++ QVkRenderPassDescriptor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkRenderPassDescriptor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkRenderPassDescriptor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rp = Field()
  ownsRp = Field()
  hasDepthStencil = Field()
  hasDepthStencilResolve = Field()
  hasShadingRateMap = Field()
  multiViewCount = Field()
  serializedFormatData = Field()
  nativeHandlesStruct = Field()
  lastActiveFrameSlot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.GET
  def _getRp(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkRenderPass QVkRenderPassDescriptor::rp'.
    """
    #  reads the data member VkRenderPass QVkRenderPassDescriptor::rp
    return self.uglySide.call('ritual_get_23QVkRenderPassDescriptor2rp')

  @ownsRp.GET
  def _getOwnsRp(self) -> bool:
    """
    Reads Qt's data member 'bool QVkRenderPassDescriptor::ownsRp'.
    """
    #  reads the data member bool QVkRenderPassDescriptor::ownsRp
    return self.uglySide.call('ritual_get_23QVkRenderPassDescriptor6ownsRp')

  @hasDepthStencil.GET
  def _getHasDepthStencil(self) -> bool:
    """
    Reads Qt's data member 'bool QVkRenderPassDescriptor::hasDepthStencil'.
    """
    #  reads the data member bool QVkRenderPassDescriptor::hasDepthStencil
    return self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor15hasDepthStencil',
    )

  @hasDepthStencilResolve.GET
  def _getHasDepthStencilResolve(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVkRenderPassDescriptor::hasDepthStencilResolve'.
    """
    #  reads the data member bool
    #      QVkRenderPassDescriptor::hasDepthStencilResolve
    return self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor22hasDepthStencilResolve',
    )

  @hasShadingRateMap.GET
  def _getHasShadingRateMap(self) -> bool:
    """
    Reads Qt's data member 'bool QVkRenderPassDescriptor::hasShadingRateMap'.
    """
    #  reads the data member bool QVkRenderPassDescriptor::hasShadingRateMap
    return self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor17hasShadingRateMap',
    )

  @multiViewCount.GET
  def _getMultiViewCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QVkRenderPassDescriptor::multiViewCount'.
    """
    #  reads the data member uint32_t QVkRenderPassDescriptor::multiViewCount
    return self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor14multiViewCount',
    )

  @serializedFormatData.GET
  def _getSerializedFormatData(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QVkRenderPassDescriptor::serializedFormatData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVkRenderPassDescriptor. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<quint32>
    #      QVkRenderPassDescriptor::serializedFormatData
    address = self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor20serializedFormatData',
    )
    return QList['quint32']._cuteInside(address, self)

  @nativeHandlesStruct.GET
  def _getNativeHandlesStruct(self) -> QRhiVulkanRenderPassNativeHandles:
    """
    Reads Qt's data member 'QRhiVulkanRenderPassNativeHandles
    QVkRenderPassDescriptor::nativeHandlesStruct' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVkRenderPassDescriptor. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiVulkanRenderPassNativeHandles
    #      QVkRenderPassDescriptor::nativeHandlesStruct
    address = self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor19nativeHandlesStruct',
    )
    from . import QRhiVulkanRenderPassNativeHandles
    return QRhiVulkanRenderPassNativeHandles._cuteInside(address, self)

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int
    QVkRenderPassDescriptor::lastActiveFrameSlot'.
    """
    #  reads the data member int QVkRenderPassDescriptor::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_23QVkRenderPassDescriptor19lastActiveFrameSlot',
    )

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def isCompatible(self, other: Optional[QRhiRenderPassDescriptor]) -> bool:
    """
    Calls Qt's 'bool QVkRenderPassDescriptor::isCompatible(const
    QRhiRenderPassDescriptor *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html#isCompatible

    Parameters
    ----------

    other : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QVkRenderPassDescriptor::isCompatible(const
    #      QRhiRenderPassDescriptor *other) const
    ritual = (
        'ritual_ZNK23QVkRenderPassDescriptor12isCompatibleEPK24QRhiRenderPa'
        'ssDescriptor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QVkRenderPassDescriptor12isCompatibleEPK24QRhiRe'
          'nderPassDescriptor')
    return self.uglySide.call(ritual, self._addressOf(other))

  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK23QVkRenderPassDescriptor33newCompatibleRenderPassDescri'
        'ptorEv',
    )
    return QRhiRenderPassDescriptor._cuteAt(address)

  def serializedFormat(self) -> QList['quint32']:
    """
    Calls Qt's 'QVector<quint32> QVkRenderPassDescriptor::serializedFormat()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html#serializedFormat

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<quint32> QVkRenderPassDescriptor::serializedFormat() const
    ritual = 'ritual_ZNK23QVkRenderPassDescriptor16serializedFormatEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QVkRenderPassDescriptor16serializedFormatEv'
    address = self.uglySide.call(ritual)
    return QList['quint32']._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ownsRp.SET
  def _setOwnsRp(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkRenderPassDescriptor::ownsRp'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsRp', value, bool)
    #  writes the data member bool QVkRenderPassDescriptor::ownsRp
    self.uglySide.call('ritual_set_23QVkRenderPassDescriptor6ownsRp', value)

  @hasDepthStencil.SET
  def _setHasDepthStencil(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkRenderPassDescriptor::hasDepthStencil'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasDepthStencil', value, bool)
    #  writes the data member bool QVkRenderPassDescriptor::hasDepthStencil
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor15hasDepthStencil', value,
    )

  @hasDepthStencilResolve.SET
  def _setHasDepthStencilResolve(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVkRenderPassDescriptor::hasDepthStencilResolve'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasDepthStencilResolve', value, bool)
    #  writes the data member bool
    #      QVkRenderPassDescriptor::hasDepthStencilResolve
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor22hasDepthStencilResolve',
        value,
    )

  @hasShadingRateMap.SET
  def _setHasShadingRateMap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVkRenderPassDescriptor::hasShadingRateMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasShadingRateMap', value, bool)
    #  writes the data member bool QVkRenderPassDescriptor::hasShadingRateMap
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor17hasShadingRateMap', value,
    )

  @multiViewCount.SET
  def _setMultiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QVkRenderPassDescriptor::multiViewCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multiViewCount', value, int)
    #  writes the data member uint32_t
    #      QVkRenderPassDescriptor::multiViewCount
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor14multiViewCount', value,
    )

  @serializedFormatData.SET
  def _setSerializedFormatData(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QVkRenderPassDescriptor::serializedFormatData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('serializedFormatData', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QVkRenderPassDescriptor::serializedFormatData
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor20serializedFormatData',
        self._valueOf(value),
    )

  @nativeHandlesStruct.SET
  def _setNativeHandlesStruct(
      self,
      value: QRhiVulkanRenderPassNativeHandles,
  ) -> None:
    """
    Writes Qt's data member 'QRhiVulkanRenderPassNativeHandles
    QVkRenderPassDescriptor::nativeHandlesStruct'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRhiVulkanRenderPassNativeHandles
    if not isinstance(value, QRhiVulkanRenderPassNativeHandles):
      raise TypeException(
          'nativeHandlesStruct', value, QRhiVulkanRenderPassNativeHandles)
    #  writes the data member QRhiVulkanRenderPassNativeHandles
    #      QVkRenderPassDescriptor::nativeHandlesStruct
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor19nativeHandlesStruct',
        self._valueOf(value),
    )

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVkRenderPassDescriptor::lastActiveFrameSlot'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int
    #      QVkRenderPassDescriptor::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_23QVkRenderPassDescriptor19lastActiveFrameSlot', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QVkRenderPassDescriptor::QVkRenderPassDescriptor(QRhiImplementation
    *rhi)': leans on
    'QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor() const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QVkRenderPassDescriptor.__init__' has no cute function yet. Qt's "
        "'QVkRenderPassDescriptor::QVkRenderPassDescriptor(QRhiImplementatio"
        "n *rhi)': leans on "
        "'QVkRenderPassDescriptor::newCompatibleRenderPassDescriptor() "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVkRenderPassDescriptor::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html#destroy
    """
    #  void QVkRenderPassDescriptor::destroy()
    ritual = 'ritual_ZN23QVkRenderPassDescriptor7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QVkRenderPassDescriptor7destroyEv'
    self.uglySide.call(ritual)

  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QVkRenderPassDescriptor::nativeHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QVkRenderPassDescriptor::nativeHandles()
    ritual = 'ritual_ZN23QVkRenderPassDescriptor13nativeHandlesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QVkRenderPassDescriptor13nativeHandlesEv'
    address = self.uglySide.call(ritual)
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  def updateSerializedFormat(self) -> None:
    """
    Calls Qt's 'void QVkRenderPassDescriptor::updateSerializedFormat()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrenderpassdescriptor.html
    """
    #  void QVkRenderPassDescriptor::updateSerializedFormat()
    self.uglySide.call(
        'ritual_ZN23QVkRenderPassDescriptor22updateSerializedFormatEv',
    )
