"""
QNullRenderTargetData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhinull_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QNullRenderTargetData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

  from . import QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNullRenderTargetData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNullRenderTargetData: a plain Python object standing
  in front of one C++ QNullRenderTargetData.

  C++ hands a QNullRenderTargetData around as a copy, so every C++
  QNullRenderTargetData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QNullRenderTargetData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QNullRenderTargetData
  that Python can read are attributes, 3 in all: 'rp', 'pixelSize', 'dpr';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNullRenderTargetData::~QNullRenderTargetData()': the destructor:
    Python removes its C++ QNullRenderTargetData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QNullRenderTargetData is created at the first use, not by
    'QNullRenderTargetData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNullRenderTargetData back gives a copy the ritual
    made for Python, in a new cute QNullRenderTargetData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNullRenderTargetData'

  #  What C++ makes a QNullRenderTargetData of, unasked, where a
  #  QNullRenderTargetData is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QNullRenderTargetData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  Qt's '~QNullRenderTargetData()'. Naming it makes this a value class:
  #  Python owns every C++ QNullRenderTargetData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QNullRenderTargetDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNullRenderTargetData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rp = Field()
  pixelSize = Field()
  dpr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.GET
  def _getRp(self) -> Optional[QNullRenderPassDescriptor]:
    """
    Reads Qt's data member 'QNullRenderPassDescriptor *
    QNullRenderTargetData::rp'.
    """
    #  reads the data member QNullRenderPassDescriptor *
    #      QNullRenderTargetData::rp
    address = self.uglySide.call('ritual_get_21QNullRenderTargetData2rp')
    from . import QNullRenderPassDescriptor
    return QNullRenderPassDescriptor._cuteAt(address)

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QNullRenderTargetData::pixelSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QNullRenderTargetData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QNullRenderTargetData::pixelSize
    address = self.uglySide.call(
        'ritual_get_21QNullRenderTargetData9pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QNullRenderTargetData::dpr'.
    """
    #  reads the data member float QNullRenderTargetData::dpr
    return self.uglySide.call('ritual_get_21QNullRenderTargetData3dpr')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.SET
  def _setRp(self, value: QNullRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QNullRenderPassDescriptor *
    QNullRenderTargetData::rp'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QNullRenderPassDescriptor
    if not isinstance(value, (QNullRenderPassDescriptor, NoneType)):
      raise TypeException('rp', value, QNullRenderPassDescriptor, NoneType)
    #  writes the data member QNullRenderPassDescriptor *
    #      QNullRenderTargetData::rp
    self.uglySide.call(
        'ritual_set_21QNullRenderTargetData2rp', self._addressOf(value),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QNullRenderTargetData::pixelSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QNullRenderTargetData::pixelSize
    self.uglySide.call(
        'ritual_set_21QNullRenderTargetData9pixelSize', self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QNullRenderTargetData::dpr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QNullRenderTargetData::dpr
    self.uglySide.call('ritual_set_21QNullRenderTargetData3dpr', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNullRenderTargetData:
    """
    Gives a new QNullRenderTargetData made by Qt's copy constructor: a C++
    QNullRenderTargetData of its own, which Python owns, holding what this
    one holds.
    """
    return QNullRenderTargetData(self)

  def __deepcopy__(self, memo: dict) -> QNullRenderTargetData:
    """As '__copy__': C++ copies a QNullRenderTargetData whole."""
    return QNullRenderTargetData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, a0: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QNullRenderTargetData::QNullRenderTargetData(QRhiImplementation *a0)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnullrendertargetdata.html#QNullRenderTargetData

    Parameters
    ----------

    a0 : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QNullRenderTargetData::QNullRenderTargetData(QRhiImplementation *a0)
    self._noteCreation(QNullRenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QNullRenderTargetDataC1EP18QRhiImplementation',
        self._addressOf(a0),
    ))

  @overload(THIS)
  def __init__(self, other: QNullRenderTargetData) -> None:
    """
    Notes what was given, for Qt's
    'QNullRenderTargetData::QNullRenderTargetData(const QNullRenderTargetData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnullrendertargetdata.html#QNullRenderTargetData

    Parameters
    ----------

    other : QNullRenderTargetData
      Passed on as a value: Qt reads the C++ QNullRenderTargetData, which
      stays Python's own.
    """
    #  QNullRenderTargetData::QNullRenderTargetData(const
    #      QNullRenderTargetData &other)
    self._noteCreation(QNullRenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QNullRenderTargetDataC1ERKS_',
        self._valueOf(other),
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
