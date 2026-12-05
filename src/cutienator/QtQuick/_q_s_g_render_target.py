"""
QSGRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGRenderTarget to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPaintDevice, QRhiCommandBuffer
  from ..QtGui import QRhiRenderPassDescriptor, QRhiRenderTarget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintDevice = WAIT['QPaintDevice']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRenderTarget(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGRenderTarget: a plain Python object standing in
  front of one C++ QSGRenderTarget.

  C++ hands a QSGRenderTarget around as a copy, so every C++ QSGRenderTarget
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGRenderTarget yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QSGRenderTarget that Python
  can read are attributes, 5 in all: 'rt', 'rpDesc', 'cb', 'paintDevice',
  'multiViewCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRenderTarget::~QSGRenderTarget()': the destructor: Python
    removes its C++ QSGRenderTarget by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGRenderTarget is created at the first use, not by
    'QSGRenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGRenderTarget back gives a copy the ritual made for
    Python, in a new cute QSGRenderTarget.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRenderTarget'

  #  Qt's '~QSGRenderTarget()'. Naming it makes this a value class: Python
  #  owns every C++ QSGRenderTarget behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSGRenderTargetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRenderTarget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rt = Field()
  rpDesc = Field()
  cb = Field()
  paintDevice = Field()
  multiViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rt.GET
  def _getRt(self) -> Optional[QRhiRenderTarget]:
    """
    Reads Qt's data member 'QRhiRenderTarget * QSGRenderTarget::rt'.
    """
    #  reads the data member QRhiRenderTarget * QSGRenderTarget::rt
    address = self.uglySide.call('ritual_get_15QSGRenderTarget2rt')
    from ..QtGui import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @rpDesc.GET
  def _getRpDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSGRenderTarget::rpDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSGRenderTarget::rpDesc
    address = self.uglySide.call('ritual_get_15QSGRenderTarget6rpDesc')
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @cb.GET
  def _getCb(self) -> Optional[QRhiCommandBuffer]:
    """
    Reads Qt's data member 'QRhiCommandBuffer * QSGRenderTarget::cb'.
    """
    #  reads the data member QRhiCommandBuffer * QSGRenderTarget::cb
    address = self.uglySide.call('ritual_get_15QSGRenderTarget2cb')
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @paintDevice.GET
  def _getPaintDevice(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice * QSGRenderTarget::paintDevice'.
    """
    #  reads the data member QPaintDevice * QSGRenderTarget::paintDevice
    address = self.uglySide.call('ritual_get_15QSGRenderTarget11paintDevice')
    from ..QtGui import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @multiViewCount.GET
  def _getMultiViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSGRenderTarget::multiViewCount'.
    """
    #  reads the data member int QSGRenderTarget::multiViewCount
    return self.uglySide.call('ritual_get_15QSGRenderTarget14multiViewCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rt.SET
  def _setRt(self, value: QRhiRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiRenderTarget * QSGRenderTarget::rt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderTarget
    if not isinstance(value, (QRhiRenderTarget, NoneType)):
      raise TypeException('rt', value, QRhiRenderTarget, NoneType)
    #  writes the data member QRhiRenderTarget * QSGRenderTarget::rt
    self.uglySide.call(
        'ritual_set_15QSGRenderTarget2rt', self._addressOf(value),
    )

  @rpDesc.SET
  def _setRpDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSGRenderTarget::rpDesc'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'rpDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSGRenderTarget::rpDesc
    self.uglySide.call(
        'ritual_set_15QSGRenderTarget6rpDesc', self._addressOf(value),
    )

  @cb.SET
  def _setCb(self, value: QRhiCommandBuffer) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer * QSGRenderTarget::cb'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiCommandBuffer
    if not isinstance(value, (QRhiCommandBuffer, NoneType)):
      raise TypeException('cb', value, QRhiCommandBuffer, NoneType)
    #  writes the data member QRhiCommandBuffer * QSGRenderTarget::cb
    self.uglySide.call(
        'ritual_set_15QSGRenderTarget2cb', self._addressOf(value),
    )

  @paintDevice.SET
  def _setPaintDevice(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice * QSGRenderTarget::paintDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('paintDevice', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice * QSGRenderTarget::paintDevice
    self.uglySide.call(
        'ritual_set_15QSGRenderTarget11paintDevice',
        self._addressOf(value, 'QPaintDevice'),
    )

  @multiViewCount.SET
  def _setMultiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGRenderTarget::multiViewCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multiViewCount', value, int)
    #  writes the data member int QSGRenderTarget::multiViewCount
    self.uglySide.call('ritual_set_15QSGRenderTarget14multiViewCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGRenderTarget:
    """
    Gives a new QSGRenderTarget made by Qt's copy constructor: a C++
    QSGRenderTarget of its own, which Python owns, holding what this one
    holds.
    """
    return QSGRenderTarget(self)

  def __deepcopy__(self, memo: dict) -> QSGRenderTarget:
    """As '__copy__': C++ copies a QSGRenderTarget whole."""
    return QSGRenderTarget(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGRenderTarget::QSGRenderTarget()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendertarget.html#QSGRenderTarget
    """
    #  QSGRenderTarget::QSGRenderTarget()
    self._noteCreation(QSGRenderTarget, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGRenderTargetC1Ev',
    ))

  @overload(QRhiRenderTarget, QRhiRenderPassDescriptor, QRhiCommandBuffer)
  @overload(QRhiRenderTarget, QRhiRenderPassDescriptor, NoneType)
  @overload(QRhiRenderTarget, NoneType, QRhiCommandBuffer)
  @overload(QRhiRenderTarget, NoneType, NoneType)
  @overload(NoneType, QRhiRenderPassDescriptor, QRhiCommandBuffer)
  @overload(NoneType, QRhiRenderPassDescriptor, NoneType)
  @overload(NoneType, NoneType, QRhiCommandBuffer)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      rt: Optional[QRhiRenderTarget],
      rpDesc: Optional[QRhiRenderPassDescriptor],
      cb: Optional[QRhiCommandBuffer],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGRenderTarget::QSGRenderTarget(QRhiRenderTarget *rt,
    QRhiRenderPassDescriptor *rpDesc, QRhiCommandBuffer *cb)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendertarget.html#QSGRenderTarget

    Parameters
    ----------

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGRenderTarget::QSGRenderTarget(QRhiRenderTarget *rt,
    #      QRhiRenderPassDescriptor *rpDesc, QRhiCommandBuffer *cb)
    self._noteCreation(QSGRenderTarget, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN15QSGRenderTargetC1EP16QRhiRenderTargetP24QRhiRenderPassD'
        'escriptorP17QRhiCommandBuffer',
        self._addressOf(rt), self._addressOf(rpDesc), self._addressOf(cb),
    ))

  @overload(QPaintDevice)
  @overload(NoneType)
  def __init__(self, paintDevice: Optional[QPaintDevice]) -> None:
    """
    Notes what was given, for Qt's
    'QSGRenderTarget::QSGRenderTarget(QPaintDevice *paintDevice)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendertarget.html#QSGRenderTarget

    Parameters
    ----------

    paintDevice : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGRenderTarget::QSGRenderTarget(QPaintDevice *paintDevice)
    self._noteCreation(QSGRenderTarget, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGRenderTargetC1EP12QPaintDevice',
        self._addressOf(paintDevice, 'QPaintDevice'),
    ))

  @overload(THIS)
  def __init__(self, other: QSGRenderTarget) -> None:
    """
    Notes what was given, for Qt's 'QSGRenderTarget::QSGRenderTarget(const
    QSGRenderTarget &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendertarget.html#QSGRenderTarget

    Parameters
    ----------

    other : QSGRenderTarget
      Passed on as a value: Qt reads the C++ QSGRenderTarget, which stays
      Python's own.
    """
    #  QSGRenderTarget::QSGRenderTarget(const QSGRenderTarget &other)
    self._noteCreation(QSGRenderTarget, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGRenderTargetC1ERKS_', self._valueOf(other),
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
