"""
QStyleOptionGraphicsItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QStyleOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTransform = WAIT['QTransform']


class QStyleOptionGraphicsItem(QStyleOption):
  """
  The cute side of Qt's QStyleOptionGraphicsItem: a plain Python object
  standing in front of one C++ QStyleOptionGraphicsItem.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionGraphicsItem is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionGraphicsItem around as a copy, so every C++
  QStyleOptionGraphicsItem behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStyleOptionGraphicsItem that has a ritual and that
  Python can call so far, 1 name in all: 'levelOfDetailFromTransform'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QStyleOptionGraphicsItem that Python can read are attributes, 1 in all:
  'exposedRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionGraphicsItem &QStyleOptionGraphicsItem::operator=(const
    QStyleOptionGraphicsItem &a0)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QStyleOptionGraphicsItem::~QStyleOptionGraphicsItem()': the
    destructor: Python removes its C++ QStyleOptionGraphicsItem by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionGraphicsItem is created at the first use, not by
    'QStyleOptionGraphicsItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionGraphicsItem back gives a copy the ritual
    made for Python, in a new cute QStyleOptionGraphicsItem.
  """

  #  The enums Qt writes inside QStyleOptionGraphicsItem, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionGraphicsItem::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](15)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionGraphicsItem::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QTransform)
  def levelOfDetailFromTransform(worldTransform: QTransform) -> float:
    """
    Calls Qt's 'qreal
    QStyleOptionGraphicsItem::levelOfDetailFromTransform(const QTransform
    &worldTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongraphicsitem.html

    Parameters
    ----------

    worldTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  qreal QStyleOptionGraphicsItem::levelOfDetailFromTransform(const
    #      QTransform &worldTransform)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN24QStyleOptionGraphicsItem26levelOfDetailFromTransformERK'
        '10QTransform',
        CuteMixin._valueOf(worldTransform),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionGraphicsItem'

  #  What C++ makes a QStyleOptionGraphicsItem of, unasked, where a
  #  QStyleOptionGraphicsItem is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionGraphicsItem is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionGraphicsItem()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionGraphicsItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QStyleOptionGraphicsItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionGraphicsItem, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  exposedRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exposedRect.GET
  def _getExposedRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QStyleOptionGraphicsItem::exposedRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionGraphicsItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QStyleOptionGraphicsItem::exposedRect
    address = self.uglySide.call(
        'ritual_get_24QStyleOptionGraphicsItem11exposedRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exposedRect.SET
  def _setExposedRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QStyleOptionGraphicsItem::exposedRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('exposedRect', value, QRectF)
    #  writes the data member QRectF QStyleOptionGraphicsItem::exposedRect
    self.uglySide.call(
        'ritual_set_24QStyleOptionGraphicsItem11exposedRect',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionGraphicsItem:
    """
    Gives a new QStyleOptionGraphicsItem made by Qt's copy constructor: a C++
    QStyleOptionGraphicsItem of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionGraphicsItem(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionGraphicsItem:
    """As '__copy__': C++ copies a QStyleOptionGraphicsItem whole."""
    return QStyleOptionGraphicsItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongraphicsitem.html
    """
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
    self._noteCreation(QStyleOptionGraphicsItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QStyleOptionGraphicsItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionGraphicsItem) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(const
    QStyleOptionGraphicsItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongraphicsitem.html

    Parameters
    ----------

    other : QStyleOptionGraphicsItem
      Passed on as a value: Qt reads the C++ QStyleOptionGraphicsItem, which
      stays Python's own.
    """
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(const
    #      QStyleOptionGraphicsItem &other)
    self._noteCreation(QStyleOptionGraphicsItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QStyleOptionGraphicsItemC1ERKS_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int version)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiongraphicsitem.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int version)
    self._noteCreation(QStyleOptionGraphicsItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QStyleOptionGraphicsItemC1Ei', version,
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


#  Qt's 'QList<QStyleOptionGraphicsItem>': the list of
#  QStyleOptionGraphicsItem, which 'QList[QStyleOptionGraphicsItem]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QStyleOptionGraphicsItem.
QList.createSpecialization(
    QStyleOptionGraphicsItem, 'value',
    make='ritual_list_make_QStyleOptionGraphicsItem',
    add='ritual_list_add_QStyleOptionGraphicsItem',
    size='ritual_list_size_QStyleOptionGraphicsItem',
    at='ritual_list_at_QStyleOptionGraphicsItem',
    drop='ritual_list_drop_QStyleOptionGraphicsItem',
)
