"""
QTextItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpaintengine.h, Qt 6.12.0. Changes made here are lost, save
#  '__eldritch_class__', written by hand on 2026-12-13 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QFont


class QTextItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextItem: a plain Python object standing in front of
  one C++ QTextItem.

  C++ hands a QTextItem around as a copy, so every C++ QTextItem behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextItem that has a ritual and that Python can call
  so far, 6 names in all: 'descent', 'ascent', 'width', 'renderFlags',
  'text', 'font'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextItem::~QTextItem()': the destructor: Python removes its C++
    QTextItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextItem is created at the first use, not by 'QTextItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextItem back gives a copy the ritual made for
    Python, in a new cute QTextItem.
  """

  #  The enums Qt writes inside QTextItem, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class RenderFlag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QTextItem::RenderFlag' of Qt, with the 5 names Qt gives
    in it. Qt names the type of its combinations 'QTextItem::RenderFlags'.
    """

    RightToLeft = 0x1
    Overline = 0x10
    Underline = 0x20
    StrikeOut = 0x40
    Dummy = 0xffffffff

  RenderFlags = RenderFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextItem'

  #  An eldritch class (written by hand on 2026-12-13, the ledger's P4): a
  #  program may use a QTextItem and may not make one. Qt's QPainter alone
  #  makes them, and hands them to a paint engine. Qt reads one a program
  #  made past its end, which ends the program in 'text()'. So calling the
  #  class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt's '~QTextItem()'. Naming it makes this a value class: Python owns
  #  every C++ QTextItem behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QTextItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def descent(self) -> float:
    """
    Calls Qt's 'qreal QTextItem::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#descent
    """
    #  qreal QTextItem::descent() const
    return self.uglySide.call('ritual_ZNK9QTextItem7descentEv')

  def ascent(self) -> float:
    """
    Calls Qt's 'qreal QTextItem::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#ascent
    """
    #  qreal QTextItem::ascent() const
    return self.uglySide.call('ritual_ZNK9QTextItem6ascentEv')

  def width(self) -> float:
    """
    Calls Qt's 'qreal QTextItem::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#width
    """
    #  qreal QTextItem::width() const
    return self.uglySide.call('ritual_ZNK9QTextItem5widthEv')

  def renderFlags(self) -> RenderFlags:
    """
    Calls Qt's 'RenderFlags QTextItem::renderFlags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#renderFlags

    Returns
    -------

    RenderFlags
      The value standing for the combination Qt gave back.
    """
    #  RenderFlags QTextItem::renderFlags() const
    return QTextItem.RenderFlags(self.uglySide.call(
        'ritual_ZNK9QTextItem11renderFlagsEv',
    ))

  def text(self) -> str:
    """
    Calls Qt's 'QString QTextItem::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextItem::text() const
    return self.uglySide.call('ritual_ZNK9QTextItem4textEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QTextItem::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QTextItem::font() const
    address = self.uglySide.call('ritual_ZNK9QTextItem4fontEv')
    from . import QFont
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextItem:
    """
    Gives a new QTextItem made by Qt's copy constructor: a C++ QTextItem of
    its own, which Python owns, holding what this one holds.
    """
    return QTextItem(self)

  def __deepcopy__(self, memo: dict) -> QTextItem:
    """As '__copy__': C++ copies a QTextItem whole."""
    return QTextItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextItem::QTextItem()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#QTextItem
    """
    #  QTextItem::QTextItem()
    self._noteCreation(QTextItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QTextItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextItem) -> None:
    """
    Calls Qt's 'QTextItem::QTextItem(const QTextItem &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextitem.html#QTextItem

    Parameters
    ----------

    other : QTextItem
      Passed on as a value: Qt reads the C++ QTextItem, which stays Python's
      own.
    """
    #  QTextItem::QTextItem(const QTextItem &other)
    self._noteCreation(QTextItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QTextItemC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
