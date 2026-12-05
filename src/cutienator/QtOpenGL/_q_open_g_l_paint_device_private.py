"""
QOpenGLPaintDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintdevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLPaintDevicePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

  from ..QtCore import QSize
  from . import QOpenGLPaintDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLPaintDevice = WAIT['QOpenGLPaintDevice']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLPaintDevicePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLPaintDevicePrivate: a plain Python object
  standing in front of one C++ QOpenGLPaintDevicePrivate.

  C++ hands a QOpenGLPaintDevicePrivate around as a copy, so every C++
  QOpenGLPaintDevicePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLPaintDevicePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'get', 'beginPaint', 'endPaint'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QOpenGLPaintDevicePrivate that Python can read are attributes, 7 in
  all: 'size', 'ctx', 'dpmx', 'dpmy', 'devicePixelRatio', 'flipped',
  'engine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLPaintDevicePrivate::~QOpenGLPaintDevicePrivate()': the
    destructor: Python removes its C++ QOpenGLPaintDevicePrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLPaintDevicePrivate is created at the first use, not by
    'QOpenGLPaintDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLPaintDevicePrivate back gives a copy the
    ritual made for Python, in a new cute QOpenGLPaintDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLPaintDevice)
  @overload(NoneType)
  def get(
      dev: Optional[QOpenGLPaintDevice],
  ) -> Optional[QOpenGLPaintDevicePrivate]:
    """
    Calls Qt's 'QOpenGLPaintDevicePrivate
    *QOpenGLPaintDevicePrivate::get(QOpenGLPaintDevice *dev)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglpaintdeviceprivate.html#get

    Parameters
    ----------

    dev : Optional[QOpenGLPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLPaintDevicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLPaintDevicePrivate
    #      *QOpenGLPaintDevicePrivate::get(QOpenGLPaintDevice *dev)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN25QOpenGLPaintDevicePrivate3getEP18QOpenGLPaintDevice',
        CuteMixin._addressOf(dev),
    )
    return QOpenGLPaintDevicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLPaintDevicePrivate'

  #  What C++ makes a QOpenGLPaintDevicePrivate of, unasked, where a
  #  QOpenGLPaintDevicePrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QOpenGLPaintDevicePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSize',)

  #  A C++ QOpenGLPaintDevicePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLPaintDevicePrivate'

  #  The functions Qt calls itself that QOpenGLPaintDevicePrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'beginPaint': (
          ('_ZN25QOpenGLPaintDevicePrivate10beginPaintEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'endPaint': (
          ('_ZN25QOpenGLPaintDevicePrivate8endPaintEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~QOpenGLPaintDevicePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLPaintDevicePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QOpenGLPaintDevicePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLPaintDevicePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  size = Field()
  ctx = Field()
  dpmx = Field()
  dpmy = Field()
  devicePixelRatio = Field()
  flipped = Field()
  engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QOpenGLPaintDevicePrivate::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QOpenGLPaintDevicePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QOpenGLPaintDevicePrivate::size
    address = self.uglySide.call(
        'ritual_get_25QOpenGLPaintDevicePrivate4size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @ctx.GET
  def _getCtx(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext * QOpenGLPaintDevicePrivate::ctx'.
    """
    #  reads the data member QOpenGLContext * QOpenGLPaintDevicePrivate::ctx
    address = self.uglySide.call(
        'ritual_get_25QOpenGLPaintDevicePrivate3ctx',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @dpmx.GET
  def _getDpmx(self) -> float:
    """
    Reads Qt's data member 'qreal QOpenGLPaintDevicePrivate::dpmx'.
    """
    #  reads the data member qreal QOpenGLPaintDevicePrivate::dpmx
    return self.uglySide.call('ritual_get_25QOpenGLPaintDevicePrivate4dpmx')

  @dpmy.GET
  def _getDpmy(self) -> float:
    """
    Reads Qt's data member 'qreal QOpenGLPaintDevicePrivate::dpmy'.
    """
    #  reads the data member qreal QOpenGLPaintDevicePrivate::dpmy
    return self.uglySide.call('ritual_get_25QOpenGLPaintDevicePrivate4dpmy')

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QOpenGLPaintDevicePrivate::devicePixelRatio'.
    """
    #  reads the data member qreal
    #      QOpenGLPaintDevicePrivate::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_25QOpenGLPaintDevicePrivate16devicePixelRatio',
    )

  @flipped.GET
  def _getFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLPaintDevicePrivate::flipped'.
    """
    #  reads the data member bool QOpenGLPaintDevicePrivate::flipped
    return self.uglySide.call(
        'ritual_get_25QOpenGLPaintDevicePrivate7flipped',
    )

  @engine.GET
  def _getEngine(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine *
    QOpenGLPaintDevicePrivate::engine'.
    """
    #  reads the data member QPaintEngine * QOpenGLPaintDevicePrivate::engine
    address = self.uglySide.call(
        'ritual_get_25QOpenGLPaintDevicePrivate6engine',
    )
    from ..QtGui import QPaintEngine
    return QPaintEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QOpenGLPaintDevicePrivate::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QOpenGLPaintDevicePrivate::size
    self.uglySide.call(
        'ritual_set_25QOpenGLPaintDevicePrivate4size', self._valueOf(value),
    )

  @ctx.SET
  def _setCtx(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QOpenGLPaintDevicePrivate::ctx'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('ctx', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext * QOpenGLPaintDevicePrivate::ctx
    self.uglySide.call(
        'ritual_set_25QOpenGLPaintDevicePrivate3ctx', self._addressOf(value),
    )

  @dpmx.SET
  def _setDpmx(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QOpenGLPaintDevicePrivate::dpmx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpmx', value, int, float)
    #  writes the data member qreal QOpenGLPaintDevicePrivate::dpmx
    self.uglySide.call('ritual_set_25QOpenGLPaintDevicePrivate4dpmx', value)

  @dpmy.SET
  def _setDpmy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QOpenGLPaintDevicePrivate::dpmy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpmy', value, int, float)
    #  writes the data member qreal QOpenGLPaintDevicePrivate::dpmy
    self.uglySide.call('ritual_set_25QOpenGLPaintDevicePrivate4dpmy', value)

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QOpenGLPaintDevicePrivate::devicePixelRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      QOpenGLPaintDevicePrivate::devicePixelRatio
    self.uglySide.call(
        'ritual_set_25QOpenGLPaintDevicePrivate16devicePixelRatio', value,
    )

  @flipped.SET
  def _setFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGLPaintDevicePrivate::flipped'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flipped', value, bool)
    #  writes the data member bool QOpenGLPaintDevicePrivate::flipped
    self.uglySide.call(
        'ritual_set_25QOpenGLPaintDevicePrivate7flipped', value,
    )

  @engine.SET
  def _setEngine(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine *
    QOpenGLPaintDevicePrivate::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPaintEngine
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('engine', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine *
    #      QOpenGLPaintDevicePrivate::engine
    self.uglySide.call(
        'ritual_set_25QOpenGLPaintDevicePrivate6engine',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLPaintDevicePrivate:
    """
    Gives a new QOpenGLPaintDevicePrivate made by Qt's copy constructor: a
    C++ QOpenGLPaintDevicePrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QOpenGLPaintDevicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLPaintDevicePrivate:
    """As '__copy__': C++ copies a QOpenGLPaintDevicePrivate whole."""
    return QOpenGLPaintDevicePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def __init__(self, size: QSize) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const QSize
    &size)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglpaintdeviceprivate.html

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const QSize
    #      &size)
    self._noteCreation(QOpenGLPaintDevicePrivate, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN25QOpenGLPaintDevicePrivateC1ERK5QSize',
        self._valueOf(size),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLPaintDevicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const
    QOpenGLPaintDevicePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglpaintdeviceprivate.html

    Parameters
    ----------

    other : QOpenGLPaintDevicePrivate
      Passed on as a value: Qt reads the C++ QOpenGLPaintDevicePrivate, which
      stays Python's own.
    """
    #  QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const
    #      QOpenGLPaintDevicePrivate &other)
    self._noteCreation(QOpenGLPaintDevicePrivate, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN25QOpenGLPaintDevicePrivateC1ERKS_',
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

  def beginPaint(self) -> None:
    """
    Calls Qt's 'void QOpenGLPaintDevicePrivate::beginPaint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglpaintdeviceprivate.html#beginPaint
    """
    #  void QOpenGLPaintDevicePrivate::beginPaint()
    ritual = 'ritual_ZN25QOpenGLPaintDevicePrivate10beginPaintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QOpenGLPaintDevicePrivate10beginPaintEv'
    self.uglySide.call(ritual)

  def endPaint(self) -> None:
    """
    Calls Qt's 'void QOpenGLPaintDevicePrivate::endPaint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglpaintdeviceprivate.html#endPaint
    """
    #  void QOpenGLPaintDevicePrivate::endPaint()
    ritual = 'ritual_ZN25QOpenGLPaintDevicePrivate8endPaintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QOpenGLPaintDevicePrivate8endPaintEv'
    self.uglySide.call(ritual)
