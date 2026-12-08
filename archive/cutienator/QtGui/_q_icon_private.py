"""
QIconPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qicon_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QIconPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from . import QIcon, QIconEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIcon = WAIT['QIcon']
  QIconEngine = WAIT['QIconEngine']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIconPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconPrivate: a plain Python object standing in front
  of one C++ QIconPrivate.

  C++ hands a QIconPrivate around as a copy, so every C++ QIconPrivate behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIconPrivate that has a ritual and that Python can
  call so far, 2 names in all: 'get', 'pixmapDevicePixelRatio'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QIconPrivate that Python can read are attributes, 5 in all: 'engine',
  'ref', 'serialNum', 'detach_no', 'is_mask'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconPrivate::~QIconPrivate()': the destructor: Python removes its
    C++ QIconPrivate by it, and has no other use for it.
  - Qt's 'const QIconPrivate *QIconPrivate::get(const QIcon *icon)': takes in
    Python what 'QIconPrivate *QIconPrivate::get(QIcon *icon)' takes.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QIconPrivate is created at the first use, not by
    'QIconPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIconPrivate back gives a copy the ritual made for
    Python, in a new cute QIconPrivate.
  - Each name of Qt's QIconPrivate that has no cute function yet,
    'clearIconCache', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QIconPrivate, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class IconEngineHook(CuteNum):
    """
    The enum 'QIconPrivate::IconEngineHook' of Qt, with the 1 names Qt gives
    in it.
    """

    PlatformIconHook = Kee[int](1000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIcon)
  @overload(NoneType)
  def get(icon: Optional[QIcon]) -> Optional[QIconPrivate]:
    """
    Calls Qt's 'QIconPrivate *QIconPrivate::get(QIcon *icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconprivate.html#get

    Parameters
    ----------

    icon : Optional[QIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QIconPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconPrivate *QIconPrivate::get(QIcon *icon)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QIconPrivate3getEP5QIcon',
        CuteMixin._addressOf(icon),
    )
    return QIconPrivate._cuteAt(address)

  @staticmethod
  @overload(float, QSize, QSize)
  def pixmapDevicePixelRatio(
      displayDevicePixelRatio: float,
      requestedSize: QSize,
      actualSize: QSize,
  ) -> float:
    """
    Calls Qt's 'qreal QIconPrivate::pixmapDevicePixelRatio(qreal
    displayDevicePixelRatio, const QSize &requestedSize, const QSize
    &actualSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconprivate.html#pixmapDevicePixelRatio

    Parameters
    ----------

    displayDevicePixelRatio : float
      Passed on as it is.

    requestedSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    actualSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  qreal QIconPrivate::pixmapDevicePixelRatio(qreal
    #      displayDevicePixelRatio, const QSize &requestedSize, const QSize
    #      &actualSize)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QIconPrivate22pixmapDevicePixelRatioEdRK5QSizeS2_',
        displayDevicePixelRatio, CuteMixin._valueOf(requestedSize),
        CuteMixin._valueOf(actualSize),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconPrivate'

  #  Qt's '~QIconPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QIconPrivate behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QIconPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  engine = Field()
  ref = Field()
  serialNum = Field()
  detach_no = Field()
  is_mask = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QIconEngine]:
    """
    Reads Qt's data member 'QIconEngine * QIconPrivate::engine'.
    """
    #  reads the data member QIconEngine * QIconPrivate::engine
    address = self.uglySide.call('ritual_get_12QIconPrivate6engine')
    from . import QIconEngine
    return QIconEngine._cuteAt(address)

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QIconPrivate::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QIconPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QIconPrivate::ref
    address = self.uglySide.call('ritual_get_12QIconPrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @serialNum.GET
  def _getSerialNum(self) -> int:
    """
    Reads Qt's data member 'int QIconPrivate::serialNum'.
    """
    #  reads the data member int QIconPrivate::serialNum
    return self.uglySide.call('ritual_get_12QIconPrivate9serialNum')

  @detach_no.GET
  def _getDetach_no(self) -> int:
    """
    Reads Qt's data member 'int QIconPrivate::detach_no'.
    """
    #  reads the data member int QIconPrivate::detach_no
    return self.uglySide.call('ritual_get_12QIconPrivate9detach_no')

  @is_mask.GET
  def _getIs_mask(self) -> bool:
    """
    Reads Qt's data member 'bool QIconPrivate::is_mask'.
    """
    #  reads the data member bool QIconPrivate::is_mask
    return self.uglySide.call('ritual_get_12QIconPrivate7is_mask')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QIconEngine) -> None:
    """
    Writes Qt's data member 'QIconEngine * QIconPrivate::engine'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QIconEngine
    if not isinstance(value, (QIconEngine, NoneType)):
      raise TypeException('engine', value, QIconEngine, NoneType)
    #  writes the data member QIconEngine * QIconPrivate::engine
    self.uglySide.call(
        'ritual_set_12QIconPrivate6engine', self._addressOf(value),
    )

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QIconPrivate::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QIconPrivate::ref
    self.uglySide.call('ritual_set_12QIconPrivate3ref', self._valueOf(value))

  @serialNum.SET
  def _setSerialNum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIconPrivate::serialNum'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serialNum', value, int)
    #  writes the data member int QIconPrivate::serialNum
    self.uglySide.call('ritual_set_12QIconPrivate9serialNum', value)

  @detach_no.SET
  def _setDetach_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIconPrivate::detach_no'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detach_no', value, int)
    #  writes the data member int QIconPrivate::detach_no
    self.uglySide.call('ritual_set_12QIconPrivate9detach_no', value)

  @is_mask.SET
  def _setIs_mask(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIconPrivate::is_mask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('is_mask', value, bool)
    #  writes the data member bool QIconPrivate::is_mask
    self.uglySide.call('ritual_set_12QIconPrivate7is_mask', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIconPrivate:
    """
    Gives a new QIconPrivate made by Qt's copy constructor: a C++
    QIconPrivate of its own, which Python owns, holding what this one holds.
    """
    return QIconPrivate(self)

  def __deepcopy__(self, memo: dict) -> QIconPrivate:
    """As '__copy__': C++ copies a QIconPrivate whole."""
    return QIconPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIconEngine)
  @overload(NoneType)
  def __init__(self, e: Optional[QIconEngine]) -> None:
    """
    Notes what was given, for Qt's 'QIconPrivate::QIconPrivate(QIconEngine
    *e)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconprivate.html#QIconPrivate

    Parameters
    ----------

    e : Optional[QIconEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QIconPrivate::QIconPrivate(QIconEngine *e)
    self._noteCreation(QIconPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QIconPrivateC1EP11QIconEngine',
        self._addressOf(e),
    ))

  @overload(THIS)
  def __init__(self, other: QIconPrivate) -> None:
    """
    Notes what was given, for Qt's 'QIconPrivate::QIconPrivate(const
    QIconPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconprivate.html#QIconPrivate

    Parameters
    ----------

    other : QIconPrivate
      Passed on as a value: Qt reads the C++ QIconPrivate, which stays
      Python's own.
    """
    #  QIconPrivate::QIconPrivate(const QIconPrivate &other)
    self._noteCreation(QIconPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QIconPrivateC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def clearIconCache(*__, **_) -> Never:
    """
    Qt's 'void QIconPrivate::clearIconCache()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'qt_cleanup_icon_cache'.
    """
    raise NotImplementedError(
        "'QIconPrivate.clearIconCache' has no cute function yet. Qt's 'void "
        "QIconPrivate::clearIconCache()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'qt_cleanup_icon_cache'.")
