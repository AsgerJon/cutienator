"""
glyph_metrics_t binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means glyph_metrics_t to be private: it declares the class in a header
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
  from . import QFixed, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFixed = WAIT['QFixed']
  QTransform = WAIT['QTransform']


class glyph_metrics_t(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's glyph_metrics_t: a plain Python object standing in
  front of one C++ glyph_metrics_t.

  C++ hands a glyph_metrics_t around as a copy, so every C++ glyph_metrics_t
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's glyph_metrics_t that has a ritual and that Python
  can call so far, 4 names in all: 'transformed', 'isValid', 'leftBearing',
  'rightBearing'. It can be made from Python, in 3 ways; see '__init__'. The
  data members of Qt's glyph_metrics_t that Python can read are attributes, 6
  in all: 'x', 'y', 'width', 'height', 'xoff', 'yoff'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'glyph_metrics_t::~glyph_metrics_t()': the destructor: Python
    removes its C++ glyph_metrics_t by it, and has no other use for it.

  What to expect
  --------------

  - The C++ glyph_metrics_t is created at the first use, not by
    'glyph_metrics_t(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a glyph_metrics_t back gives a copy the ritual made for
    Python, in a new cute glyph_metrics_t.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'glyph_metrics_t'

  #  Qt's '~glyph_metrics_t()'. Naming it makes this a value class: Python
  #  owns every C++ glyph_metrics_t behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15glyph_metrics_tD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's glyph_metrics_t, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()
  width = Field()
  height = Field()
  xoff = Field()
  yoff = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::x' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::x
    address = self.uglySide.call('ritual_get_15glyph_metrics_t1x')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @y.GET
  def _getY(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::y' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::y
    address = self.uglySide.call('ritual_get_15glyph_metrics_t1y')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::width' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::width
    address = self.uglySide.call('ritual_get_15glyph_metrics_t5width')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @height.GET
  def _getHeight(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::height' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::height
    address = self.uglySide.call('ritual_get_15glyph_metrics_t6height')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @xoff.GET
  def _getXoff(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::xoff' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::xoff
    address = self.uglySide.call('ritual_get_15glyph_metrics_t4xoff')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @yoff.GET
  def _getYoff(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed glyph_metrics_t::yoff' in place: what it
    gives stands for the member itself, and a change made through it changes
    this glyph_metrics_t. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed glyph_metrics_t::yoff
    address = self.uglySide.call('ritual_get_15glyph_metrics_t4yoff')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @overload(QTransform)
  def transformed(self, xform: QTransform) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t glyph_metrics_t::transformed(const QTransform
    &xform) const'.

    Qt's own words: https://doc.qt.io/qt-6/glyph_metrics_t.html#transformed

    Parameters
    ----------

    xform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t glyph_metrics_t::transformed(const QTransform &xform)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK15glyph_metrics_t11transformedERK10QTransform',
        self._valueOf(xform),
    )
    return glyph_metrics_t._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool glyph_metrics_t::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/glyph_metrics_t.html#isValid
    """
    #  bool glyph_metrics_t::isValid() const
    return self.uglySide.call('ritual_ZNK15glyph_metrics_t7isValidEv')

  def leftBearing(self) -> QFixed:
    """
    Calls Qt's 'QFixed glyph_metrics_t::leftBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/glyph_metrics_t.html#leftBearing

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed glyph_metrics_t::leftBearing() const
    address = self.uglySide.call(
        'ritual_ZNK15glyph_metrics_t11leftBearingEv',
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def rightBearing(self) -> QFixed:
    """
    Calls Qt's 'QFixed glyph_metrics_t::rightBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/glyph_metrics_t.html#rightBearing

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed glyph_metrics_t::rightBearing() const
    address = self.uglySide.call(
        'ritual_ZNK15glyph_metrics_t12rightBearingEv',
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('x', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::x
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t1x', self._valueOf(value),
    )

  @y.SET
  def _setY(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('y', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::y
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t1y', self._valueOf(value),
    )

  @width.SET
  def _setWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('width', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::width
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t5width', self._valueOf(value),
    )

  @height.SET
  def _setHeight(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('height', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::height
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t6height', self._valueOf(value),
    )

  @xoff.SET
  def _setXoff(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::xoff'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('xoff', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::xoff
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t4xoff', self._valueOf(value),
    )

  @yoff.SET
  def _setYoff(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed glyph_metrics_t::yoff'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('yoff', value, QFixed)
    #  writes the data member QFixed glyph_metrics_t::yoff
    self.uglySide.call(
        'ritual_set_15glyph_metrics_t4yoff', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> glyph_metrics_t:
    """
    Gives a new glyph_metrics_t made by Qt's copy constructor: a C++
    glyph_metrics_t of its own, which Python owns, holding what this one
    holds.
    """
    return glyph_metrics_t(self)

  def __deepcopy__(self, memo: dict) -> glyph_metrics_t:
    """As '__copy__': C++ copies a glyph_metrics_t whole."""
    return glyph_metrics_t(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'glyph_metrics_t::glyph_metrics_t()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/glyph_metrics_t.html#glyph_metrics_t
    """
    #  glyph_metrics_t::glyph_metrics_t()
    self._noteCreation(glyph_metrics_t, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15glyph_metrics_tC1Ev',
    ))

  @overload(QFixed, QFixed, QFixed, QFixed, QFixed, QFixed)
  def __init__(
      self,
      _x: QFixed,
      _y: QFixed,
      _width: QFixed,
      _height: QFixed,
      _xoff: QFixed,
      _yoff: QFixed,
  ) -> None:
    """
    Notes what was given, for Qt's 'glyph_metrics_t::glyph_metrics_t(QFixed
    _x, QFixed _y, QFixed _width, QFixed _height, QFixed _xoff, QFixed
    _yoff)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/glyph_metrics_t.html#glyph_metrics_t

    Parameters
    ----------

    _x : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _y : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _width : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _height : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _xoff : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _yoff : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.
    """
    #  glyph_metrics_t::glyph_metrics_t(QFixed _x, QFixed _y, QFixed _width,
    #      QFixed _height, QFixed _xoff, QFixed _yoff)
    self._noteCreation(glyph_metrics_t, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15glyph_metrics_tC1E6QFixedS0_S0_S0_S0_S0_',
        self._valueOf(_x), self._valueOf(_y), self._valueOf(_width),
        self._valueOf(_height), self._valueOf(_xoff), self._valueOf(_yoff),
    ))

  @overload(THIS)
  def __init__(self, other: glyph_metrics_t) -> None:
    """
    Notes what was given, for Qt's 'glyph_metrics_t::glyph_metrics_t(const
    glyph_metrics_t &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/glyph_metrics_t.html#glyph_metrics_t

    Parameters
    ----------

    other : glyph_metrics_t
      Passed on as a value: Qt reads the C++ glyph_metrics_t, which stays
      Python's own.
    """
    #  glyph_metrics_t::glyph_metrics_t(const glyph_metrics_t &other)
    self._noteCreation(glyph_metrics_t, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15glyph_metrics_tC1ERKS_', self._valueOf(other),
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
