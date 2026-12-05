"""
QQuickAnchorLine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanchors_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnchorLine to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QQuickAnchors

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnchorLine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickAnchorLine: a plain Python object standing in
  front of one C++ QQuickAnchorLine.

  C++ hands a QQuickAnchorLine around as a copy, so every C++
  QQuickAnchorLine behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickAnchorLine yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QQuickAnchorLine that Python
  can read are attributes, 2 in all: 'item', 'anchorLine'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickAnchorLine::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickAnchorLine::~QQuickAnchorLine()': the destructor: Python
    removes its C++ QQuickAnchorLine by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickAnchorLine is created at the first use, not by
    'QQuickAnchorLine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickAnchorLine back gives a copy the ritual made
    for Python, in a new cute QQuickAnchorLine.
  """

  #  The enums Qt writes inside QQuickAnchorLine, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickAnchorLine::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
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
  __qt_class__ = 'QQuickAnchorLine'

  #  Qt's '~QQuickAnchorLine()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickAnchorLine behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQuickAnchorLineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnchorLine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  item = Field()
  anchorLine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickAnchorLine::item'.
    """
    #  reads the data member QQuickItem * QQuickAnchorLine::item
    address = self.uglySide.call('ritual_get_16QQuickAnchorLine4item')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @anchorLine.GET
  def _getAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorLine::anchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorLine::anchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_16QQuickAnchorLine10anchorLine',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.SET
  def _setItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickAnchorLine::item'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickAnchorLine::item
    self.uglySide.call(
        'ritual_set_16QQuickAnchorLine4item', self._addressOf(value),
    )

  @anchorLine.SET
  def _setAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorLine::anchorLine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('anchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorLine::anchorLine
    self.uglySide.call(
        'ritual_set_16QQuickAnchorLine10anchorLine', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickAnchorLine:
    """
    Gives a new QQuickAnchorLine made by Qt's copy constructor: a C++
    QQuickAnchorLine of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickAnchorLine(self)

  def __deepcopy__(self, memo: dict) -> QQuickAnchorLine:
    """As '__copy__': C++ copies a QQuickAnchorLine whole."""
    return QQuickAnchorLine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickAnchorLine::QQuickAnchorLine()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorline.html#QQuickAnchorLine
    """
    #  QQuickAnchorLine::QQuickAnchorLine()
    self._noteCreation(QQuickAnchorLine, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickAnchorLineC1Ev',
    ))

  @overload(QQuickItem, QQuickAnchors.Anchor)
  @overload(NoneType, QQuickAnchors.Anchor)
  def __init__(
      self,
      i: Optional[QQuickItem],
      l: QQuickAnchors.Anchor,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i, QQuickAnchors::Anchor
    l)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorline.html#QQuickAnchorLine

    Parameters
    ----------

    i : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : QQuickAnchors.Anchor
      Passed on as its number.
    """
    #  QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i,
    #      QQuickAnchors::Anchor l)
    self._noteCreation(QQuickAnchorLine, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QQuickAnchorLineC1EP10QQuickItemN13QQuickAnchors6Anchor'
        'E',
        self._addressOf(i), l.value,
    ))

  @overload(QQuickItem, int)
  @overload(NoneType, int)
  def __init__(self, i: Optional[QQuickItem], l: int) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i, uint l)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorline.html#QQuickAnchorLine

    Parameters
    ----------

    i : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : int
      Passed on as it is.
    """
    #  QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i, uint l)
    self._noteCreation(QQuickAnchorLine, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickAnchorLineC1EP10QQuickItemj',
        self._addressOf(i), l,
    ))

  @overload(THIS)
  def __init__(self, other: QQuickAnchorLine) -> None:
    """
    Notes what was given, for Qt's 'QQuickAnchorLine::QQuickAnchorLine(const
    QQuickAnchorLine &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorline.html#QQuickAnchorLine

    Parameters
    ----------

    other : QQuickAnchorLine
      Passed on as a value: Qt reads the C++ QQuickAnchorLine, which stays
      Python's own.
    """
    #  QQuickAnchorLine::QQuickAnchorLine(const QQuickAnchorLine &other)
    self._noteCreation(QQuickAnchorLine, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickAnchorLineC1ERKS_',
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
