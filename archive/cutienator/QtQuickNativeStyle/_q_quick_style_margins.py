"""
QQuickStyleMargins binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleMargins to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from ..QtCore import QMargins, QRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMargins = WAIT['QMargins']
  QRect = WAIT['QRect']


class QQuickStyleMargins(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStyleMargins: a plain Python object standing in
  front of one C++ QQuickStyleMargins.

  C++ hands a QQuickStyleMargins around as a copy, so every C++
  QQuickStyleMargins behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStyleMargins that has a ritual and that Python
  can call so far, 6 names in all: '__eq__', '__ne__', 'left', 'right',
  'top', 'bottom'. It can be made from Python, in 4 ways; see '__init__'. The
  data members of Qt's QQuickStyleMargins that Python can read are
  attributes, 1 in all: 'm_margins'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickStyleMargins::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'void QQuickStyleMargins::operator=(const QQuickStyleMargins
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQuickStyleMargins::~QQuickStyleMargins()': the destructor: Python
    removes its C++ QQuickStyleMargins by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 16 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickStyleMargins is created at the first use, not by
    'QQuickStyleMargins(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStyleMargins back gives a copy the ritual made
    for Python, in a new cute QQuickStyleMargins.
  """

  #  The enums Qt writes inside QQuickStyleMargins, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickStyleMargins::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleMargins'

  #  What C++ makes a QQuickStyleMargins of, unasked, where a
  #  QQuickStyleMargins is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickStyleMargins is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QMargins',)

  #  Qt's '~QQuickStyleMargins()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStyleMargins behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickStyleMarginsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyleMargins, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_margins = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_margins.GET
  def _getM_margins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins QQuickStyleMargins::m_margins' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStyleMargins. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMargins QQuickStyleMargins::m_margins
    address = self.uglySide.call('ritual_get_18QQuickStyleMargins9m_margins')
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  def left(self) -> int:
    """
    Calls Qt's 'int QQuickStyleMargins::left() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#left
    """
    #  int QQuickStyleMargins::left() const
    return self.uglySide.call('ritual_ZNK18QQuickStyleMargins4leftEv')

  def right(self) -> int:
    """
    Calls Qt's 'int QQuickStyleMargins::right() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#right
    """
    #  int QQuickStyleMargins::right() const
    return self.uglySide.call('ritual_ZNK18QQuickStyleMargins5rightEv')

  def top(self) -> int:
    """
    Calls Qt's 'int QQuickStyleMargins::top() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#top
    """
    #  int QQuickStyleMargins::top() const
    return self.uglySide.call('ritual_ZNK18QQuickStyleMargins3topEv')

  def bottom(self) -> int:
    """
    Calls Qt's 'int QQuickStyleMargins::bottom() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#bottom
    """
    #  int QQuickStyleMargins::bottom() const
    return self.uglySide.call('ritual_ZNK18QQuickStyleMargins6bottomEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_margins.SET
  def _setM_margins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins QQuickStyleMargins::m_margins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('m_margins', value, QMargins)
    #  writes the data member QMargins QQuickStyleMargins::m_margins
    self.uglySide.call(
        'ritual_set_18QQuickStyleMargins9m_margins',
        self._valueOf(value, 'QMargins'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStyleMargins:
    """
    Gives a new QQuickStyleMargins made by Qt's copy constructor: a C++
    QQuickStyleMargins of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickStyleMargins(self)

  def __deepcopy__(self, memo: dict) -> QQuickStyleMargins:
    """As '__copy__': C++ copies a QQuickStyleMargins whole."""
    return QQuickStyleMargins(self)

  @overload(THIS)
  def __eq__(self, other: QQuickStyleMargins) -> bool:
    """
    Calls Qt's 'bool QQuickStyleMargins::operator==(const QQuickStyleMargins
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#operator==

    Parameters
    ----------

    other : QQuickStyleMargins
      Passed on as a value: Qt reads the C++ QQuickStyleMargins, which stays
      Python's own.
    """
    #  bool QQuickStyleMargins::operator==(const QQuickStyleMargins &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickStyleMarginseqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QQuickStyleMargins) -> bool:
    """
    Calls Qt's 'bool QQuickStyleMargins::operator!=(const QQuickStyleMargins
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstylemargins.html#operator!=

    Parameters
    ----------

    other : QQuickStyleMargins
      Passed on as a value: Qt reads the C++ QQuickStyleMargins, which stays
      Python's own.
    """
    #  bool QQuickStyleMargins::operator!=(const QQuickStyleMargins &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickStyleMarginsneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStyleMargins::QQuickStyleMargins()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstylemargins.html#QQuickStyleMargins
    """
    #  QQuickStyleMargins::QQuickStyleMargins()
    self._noteCreation(QQuickStyleMargins, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN18QQuickStyleMarginsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStyleMargins) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStyleMargins::QQuickStyleMargins(const QQuickStyleMargins
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstylemargins.html#QQuickStyleMargins

    Parameters
    ----------

    other : QQuickStyleMargins
      Passed on as a value: Qt reads the C++ QQuickStyleMargins, which stays
      Python's own.
    """
    #  QQuickStyleMargins::QQuickStyleMargins(const QQuickStyleMargins
    #      &other)
    self._noteCreation(QQuickStyleMargins, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN18QQuickStyleMarginsC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QMargins)
  def __init__(self, margins: QMargins) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStyleMargins::QQuickStyleMargins(const QMargins &margins)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstylemargins.html#QQuickStyleMargins

    Parameters
    ----------

    margins : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """
    #  QQuickStyleMargins::QQuickStyleMargins(const QMargins &margins)
    self._noteCreation(QQuickStyleMargins, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN18QQuickStyleMarginsC1ERK8QMargins',
        self._valueOf(margins, 'QMargins'),
    ))

  @overload(QRect, QRect)
  def __init__(self, outer: QRect, inner: QRect) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStyleMargins::QQuickStyleMargins(const QRect &outer, const QRect
    &inner)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstylemargins.html#QQuickStyleMargins

    Parameters
    ----------

    outer : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    inner : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  QQuickStyleMargins::QQuickStyleMargins(const QRect &outer, const QRect
    #      &inner)
    self._noteCreation(QQuickStyleMargins, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN18QQuickStyleMarginsC1ERK5QRectS2_',
        self._valueOf(outer), self._valueOf(inner),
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
