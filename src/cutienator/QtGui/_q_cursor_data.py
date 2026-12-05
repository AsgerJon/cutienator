"""
QCursorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcursor_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QCursorData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCursorData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCursorData: a plain Python object standing in front
  of one C++ QCursorData.

  C++ hands a QCursorData around as a copy, so every C++ QCursorData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCursorData that has a ritual and that Python can
  call so far, 1 name in all: 'update'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCursorData that Python can
  read are attributes, 7 in all: 'ref', 'cshape', 'bm', 'bmm', 'pixmap',
  'hx', 'hy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCursorData::~QCursorData()': the destructor: Python removes its
    C++ QCursorData by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 leans on 'QCursorData.

  What to expect
  --------------

  - The C++ QCursorData is created at the first use, not by
    'QCursorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCursorData back gives a copy the ritual made for
    Python, in a new cute QCursorData.
  - Each name of Qt's QCursorData that has no cute function yet, 'cleanup',
    'initialize', 'setBitmap', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCursorData'

  #  What C++ makes a QCursorData of, unasked, where a QCursorData is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QCursorData is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('Qt.CursorShape',)

  #  Qt's '~QCursorData()'. Naming it makes this a value class: Python owns
  #  every C++ QCursorData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QCursorDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCursorData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ref = Field()
  cshape = Field()
  bm = Field()
  bmm = Field()
  pixmap = Field()
  hx = Field()
  hy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QCursorData::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCursorData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QCursorData::ref
    address = self.uglySide.call('ritual_get_11QCursorData3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @cshape.GET
  def _getCshape(self) -> Qt.CursorShape:
    """
    Reads Qt's data member 'Qt::CursorShape QCursorData::cshape'.
    """
    #  reads the data member Qt::CursorShape QCursorData::cshape
    return Qt.CursorShape(self.uglySide.call(
        'ritual_get_11QCursorData6cshape',
    ))

  @bm.GET
  def _getBm(self) -> Optional[QBitmap]:
    """
    Reads Qt's data member 'QBitmap * QCursorData::bm'.
    """
    #  reads the data member QBitmap * QCursorData::bm
    address = self.uglySide.call('ritual_get_11QCursorData2bm')
    from . import QBitmap
    return QBitmap._cuteAt(address)

  @bmm.GET
  def _getBmm(self) -> Optional[QBitmap]:
    """
    Reads Qt's data member 'QBitmap * QCursorData::bmm'.
    """
    #  reads the data member QBitmap * QCursorData::bmm
    address = self.uglySide.call('ritual_get_11QCursorData3bmm')
    from . import QBitmap
    return QBitmap._cuteAt(address)

  @pixmap.GET
  def _getPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QCursorData::pixmap' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCursorData. It keeps this object alive while it is held.
    """
    #  reads the data member QPixmap QCursorData::pixmap
    address = self.uglySide.call('ritual_get_11QCursorData6pixmap')
    from . import QPixmap
    return QPixmap._cuteInside(address, self)

  @hx.GET
  def _getHx(self) -> int:
    """
    Reads Qt's data member 'short QCursorData::hx'.
    """
    #  reads the data member short QCursorData::hx
    return self.uglySide.call('ritual_get_11QCursorData2hx')

  @hy.GET
  def _getHy(self) -> int:
    """
    Reads Qt's data member 'short QCursorData::hy'.
    """
    #  reads the data member short QCursorData::hy
    return self.uglySide.call('ritual_get_11QCursorData2hy')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QCursorData::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QCursorData::ref
    self.uglySide.call('ritual_set_11QCursorData3ref', self._valueOf(value))

  @cshape.SET
  def _setCshape(self, value: Qt.CursorShape) -> None:
    """
    Writes Qt's data member 'Qt::CursorShape QCursorData::cshape'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CursorShape):
      raise TypeException('cshape', value, Qt.CursorShape)
    #  writes the data member Qt::CursorShape QCursorData::cshape
    self.uglySide.call('ritual_set_11QCursorData6cshape', value.value)

  @bm.SET
  def _setBm(self, value: QBitmap) -> None:
    """
    Writes Qt's data member 'QBitmap * QCursorData::bm'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBitmap
    if not isinstance(value, (QBitmap, NoneType)):
      raise TypeException('bm', value, QBitmap, NoneType)
    #  writes the data member QBitmap * QCursorData::bm
    self.uglySide.call('ritual_set_11QCursorData2bm', self._addressOf(value))

  @bmm.SET
  def _setBmm(self, value: QBitmap) -> None:
    """
    Writes Qt's data member 'QBitmap * QCursorData::bmm'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBitmap
    if not isinstance(value, (QBitmap, NoneType)):
      raise TypeException('bmm', value, QBitmap, NoneType)
    #  writes the data member QBitmap * QCursorData::bmm
    self.uglySide.call(
        'ritual_set_11QCursorData3bmm', self._addressOf(value),
    )

  @pixmap.SET
  def _setPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QCursorData::pixmap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('pixmap', value, QPixmap)
    #  writes the data member QPixmap QCursorData::pixmap
    self.uglySide.call(
        'ritual_set_11QCursorData6pixmap', self._valueOf(value),
    )

  @hx.SET
  def _setHx(self, value: int) -> None:
    """
    Writes Qt's data member 'short QCursorData::hx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hx', value, int)
    #  writes the data member short QCursorData::hx
    self.uglySide.call('ritual_set_11QCursorData2hx', value)

  @hy.SET
  def _setHy(self, value: int) -> None:
    """
    Writes Qt's data member 'short QCursorData::hy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hy', value, int)
    #  writes the data member short QCursorData::hy
    self.uglySide.call('ritual_set_11QCursorData2hy', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCursorData:
    """
    Gives a new QCursorData made by Qt's copy constructor: a C++ QCursorData
    of its own, which Python owns, holding what this one holds.
    """
    return QCursorData(self)

  def __deepcopy__(self, memo: dict) -> QCursorData:
    """As '__copy__': C++ copies a QCursorData whole."""
    return QCursorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(Qt.CursorShape)
  def __init__(self, s: Qt.CursorShape = Qt.CursorShape.ArrowCursor) -> None:
    """
    Notes what was given, for Qt's 'QCursorData::QCursorData(Qt::CursorShape
    s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcursordata.html#QCursorData

    Parameters
    ----------

    s : Qt.CursorShape
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CursorShape.ArrowCursor.
    """
    #  QCursorData::QCursorData(Qt::CursorShape s)
    self._noteCreation(QCursorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QCursorDataC1EN2Qt11CursorShapeE', s.value,
    ))

  @overload(THIS)
  def __init__(self, other: QCursorData) -> None:
    """
    Notes what was given, for Qt's 'QCursorData::QCursorData(const
    QCursorData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcursordata.html#QCursorData

    Parameters
    ----------

    other : QCursorData
      Passed on as a value: Qt reads the C++ QCursorData, which stays
      Python's own.
    """
    #  QCursorData::QCursorData(const QCursorData &other)
    self._noteCreation(QCursorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QCursorDataC1ERKS_', self._valueOf(other),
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

  def update(self) -> None:
    """
    Calls Qt's 'void QCursorData::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qcursordata.html#update
    """
    #  void QCursorData::update()
    self.uglySide.call('ritual_ZN11QCursorData6updateEv')

  @staticmethod
  def cleanup(*__, **_) -> Never:
    """
    Qt's 'void QCursorData::cleanup()': leans on 'QCursorData::initialized',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QCursorData.cleanup' has no cute function yet. Qt's 'void "
        "QCursorData::cleanup()': leans on 'QCursorData::initialized', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'void QCursorData::initialize()': leans on
    'QCursorData::initialized', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCursorData.initialize' has no cute function yet. Qt's 'void "
        "QCursorData::initialize()': leans on 'QCursorData::initialized', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setBitmap(*__, **_) -> Never:
    """
    Qt's 'QCursorData *QCursorData::setBitmap(const QBitmap &bitmap, const
    QBitmap &mask, int hotX, int hotY, qreal devicePixelRatio)': leans on
    'QCursorData::initialized', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCursorData.setBitmap' has no cute function yet. Qt's "
        "'QCursorData *QCursorData::setBitmap(const QBitmap &bitmap, const "
        "QBitmap &mask, int hotX, int hotY, qreal devicePixelRatio)': leans "
        "on 'QCursorData::initialized', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
