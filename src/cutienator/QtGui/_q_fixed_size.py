"""
QFixedSize binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfixed_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QFixedSize to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSizeF
  from . import QFixed
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFixed = WAIT['QFixed']
  QSizeF = WAIT['QSizeF']


class QFixedSize(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFixedSize: a plain Python object standing in front
  of one C++ QFixedSize.

  C++ hands a QFixedSize around as a copy, so every C++ QFixedSize behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFixedSize that has a ritual and that Python can
  call so far, 2 names in all: 'toSizeF', 'fromSizeF'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QFixedSize that
  Python can read are attributes, 2 in all: 'width', 'height'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFixedSize::~QFixedSize()': the destructor: Python removes its C++
    QFixedSize by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QFixedSize is created at the first use, not by 'QFixedSize(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFixedSize back gives a copy the ritual made for
    Python, in a new cute QFixedSize.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSizeF)
  def fromSizeF(s: QSizeF) -> QFixedSize:
    """
    Calls Qt's 'QFixedSize QFixedSize::fromSizeF(const QSizeF &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qfixedsize.html#fromSizeF

    Parameters
    ----------

    s : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QFixedSize
      A new cute QFixedSize around the copy Qt gave back. Python owns it.
    """
    #  QFixedSize QFixedSize::fromSizeF(const QSizeF &s)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QFixedSize9fromSizeFERK6QSizeF',
        CuteMixin._valueOf(s),
    )
    return QFixedSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFixedSize'

  #  Qt's '~QFixedSize()'. Naming it makes this a value class: Python owns
  #  every C++ QFixedSize behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QFixedSizeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFixedSize, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  width = Field()
  height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFixedSize::width' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFixedSize. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFixedSize::width
    address = self.uglySide.call('ritual_get_10QFixedSize5width')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @height.GET
  def _getHeight(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFixedSize::height' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFixedSize. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFixedSize::height
    address = self.uglySide.call('ritual_get_10QFixedSize6height')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  def toSizeF(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QFixedSize::toSizeF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfixedsize.html#toSizeF

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QFixedSize::toSizeF() const
    address = self.uglySide.call('ritual_ZNK10QFixedSize7toSizeFEv')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFixedSize::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('width', value, QFixed)
    #  writes the data member QFixed QFixedSize::width
    self.uglySide.call('ritual_set_10QFixedSize5width', self._valueOf(value))

  @height.SET
  def _setHeight(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFixedSize::height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('height', value, QFixed)
    #  writes the data member QFixed QFixedSize::height
    self.uglySide.call(
        'ritual_set_10QFixedSize6height', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFixedSize:
    """
    Gives a new QFixedSize made by Qt's copy constructor: a C++ QFixedSize of
    its own, which Python owns, holding what this one holds.
    """
    return QFixedSize(self)

  def __deepcopy__(self, memo: dict) -> QFixedSize:
    """As '__copy__': C++ copies a QFixedSize whole."""
    return QFixedSize(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFixedSize::QFixedSize()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedsize.html#QFixedSize
    """
    #  QFixedSize::QFixedSize()
    self._noteCreation(QFixedSize, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QFixedSizeC1Ev',
    ))

  @overload(QFixed, QFixed)
  def __init__(self, _width: QFixed, _height: QFixed) -> None:
    """
    Notes what was given, for Qt's 'QFixedSize::QFixedSize(QFixed _width,
    QFixed _height)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedsize.html#QFixedSize

    Parameters
    ----------

    _width : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _height : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.
    """
    #  QFixedSize::QFixedSize(QFixed _width, QFixed _height)
    self._noteCreation(QFixedSize, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QFixedSizeC1E6QFixedS0_',
        self._valueOf(_width), self._valueOf(_height),
    ))

  @overload(THIS)
  def __init__(self, other: QFixedSize) -> None:
    """
    Notes what was given, for Qt's 'QFixedSize::QFixedSize(const QFixedSize
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedsize.html#QFixedSize

    Parameters
    ----------

    other : QFixedSize
      Passed on as a value: Qt reads the C++ QFixedSize, which stays Python's
      own.
    """
    #  QFixedSize::QFixedSize(const QFixedSize &other)
    self._noteCreation(QFixedSize, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QFixedSizeC1ERKS_', self._valueOf(other),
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
