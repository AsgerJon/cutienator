"""
QDBusMenuLayoutItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMenuLayoutItem to be private: it declares the class in a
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
from ..QtCore import QList, QMap, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDBusPlatformMenu, QDBusPlatformMenuItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusPlatformMenu = WAIT['QDBusPlatformMenu']
  QDBusPlatformMenuItem = WAIT['QDBusPlatformMenuItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMenuLayoutItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMenuLayoutItem: a plain Python object standing
  in front of one C++ QDBusMenuLayoutItem.

  C++ hands a QDBusMenuLayoutItem around as a copy, so every C++
  QDBusMenuLayoutItem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusMenuLayoutItem that has a ritual and that
  Python can call so far, 1 name in all: 'populate'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QDBusMenuLayoutItem that Python can read are attributes, 3 in all: 'm_id',
  'm_properties', 'm_children'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMenuLayoutItem::~QDBusMenuLayoutItem()': the destructor:
    Python removes its C++ QDBusMenuLayoutItem by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 leans on 'QDBusPlatformMenuItem.

  What to expect
  --------------

  - The C++ QDBusMenuLayoutItem is created at the first use, not by
    'QDBusMenuLayoutItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMenuLayoutItem back gives a copy the ritual made
    for Python, in a new cute QDBusMenuLayoutItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMenuLayoutItem'

  #  Qt's '~QDBusMenuLayoutItem()'. Naming it makes this a value class:
  #  Python owns every C++ QDBusMenuLayoutItem behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QDBusMenuLayoutItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMenuLayoutItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()
  m_properties = Field()
  m_children = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int QDBusMenuLayoutItem::m_id'.
    """
    #  reads the data member int QDBusMenuLayoutItem::m_id
    return self.uglySide.call('ritual_get_19QDBusMenuLayoutItem4m_id')

  @m_properties.GET
  def _getM_properties(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QDBusMenuLayoutItem::m_properties' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusMenuLayoutItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantMap QDBusMenuLayoutItem::m_properties
    address = self.uglySide.call(
        'ritual_get_19QDBusMenuLayoutItem12m_properties',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @m_children.GET
  def _getM_children(self) -> QList[QDBusMenuLayoutItem]:
    """
    Reads Qt's data member 'QList<QDBusMenuLayoutItem>
    QDBusMenuLayoutItem::m_children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDBusMenuLayoutItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDBusMenuLayoutItem>
    #      QDBusMenuLayoutItem::m_children
    address = self.uglySide.call(
        'ritual_get_19QDBusMenuLayoutItem10m_children',
    )
    return QList[QDBusMenuLayoutItem]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusMenuLayoutItem::m_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int QDBusMenuLayoutItem::m_id
    self.uglySide.call('ritual_set_19QDBusMenuLayoutItem4m_id', value)

  @m_properties.SET
  def _setM_properties(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QDBusMenuLayoutItem::m_properties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_properties', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QDBusMenuLayoutItem::m_properties
    self.uglySide.call(
        'ritual_set_19QDBusMenuLayoutItem12m_properties',
        self._valueOf(value),
    )

  @m_children.SET
  def _setM_children(self, value: QList[QDBusMenuLayoutItem]) -> None:
    """
    Writes Qt's data member 'QList<QDBusMenuLayoutItem>
    QDBusMenuLayoutItem::m_children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QDBusMenuLayoutItem](value)
    if not isinstance(value, QList[QDBusMenuLayoutItem]):
      raise TypeException('m_children', value, QList[QDBusMenuLayoutItem])
    #  writes the data member QList<QDBusMenuLayoutItem>
    #      QDBusMenuLayoutItem::m_children
    self.uglySide.call(
        'ritual_set_19QDBusMenuLayoutItem10m_children', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMenuLayoutItem:
    """
    Gives a new QDBusMenuLayoutItem made by Qt's copy constructor: a C++
    QDBusMenuLayoutItem of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusMenuLayoutItem(self)

  def __deepcopy__(self, memo: dict) -> QDBusMenuLayoutItem:
    """As '__copy__': C++ copies a QDBusMenuLayoutItem whole."""
    return QDBusMenuLayoutItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDBusMenuLayoutItem::QDBusMenuLayoutItem()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenulayoutitem.html#QDBusMenuLayoutItem
    """
    #  QDBusMenuLayoutItem::QDBusMenuLayoutItem()
    self._noteCreation(QDBusMenuLayoutItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QDBusMenuLayoutItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMenuLayoutItem) -> None:
    """
    Notes what was given, for Qt's
    'QDBusMenuLayoutItem::QDBusMenuLayoutItem(const QDBusMenuLayoutItem
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenulayoutitem.html#QDBusMenuLayoutItem

    Parameters
    ----------

    other : QDBusMenuLayoutItem
      Passed on as a value: Qt reads the C++ QDBusMenuLayoutItem, which stays
      Python's own.
    """
    #  QDBusMenuLayoutItem::QDBusMenuLayoutItem(const QDBusMenuLayoutItem
    #      &other)
    self._noteCreation(QDBusMenuLayoutItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QDBusMenuLayoutItemC1ERKS_',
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

  @overload(QDBusPlatformMenu, int, QStringList)
  @overload(NoneType, int, QStringList)
  def populate(
      self,
      menu: Optional[QDBusPlatformMenu],
      depth: int,
      propertyNames: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QDBusMenuLayoutItem::populate(const QDBusPlatformMenu
    *menu, int depth, const QStringList &propertyNames)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenulayoutitem.html#populate

    Parameters
    ----------

    menu : Optional[QDBusPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depth : int
      Passed on as it is.

    propertyNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDBusMenuLayoutItem::populate(const QDBusPlatformMenu *menu, int
    #      depth, const QStringList &propertyNames)
    self.uglySide.call(
        'ritual_ZN19QDBusMenuLayoutItem8populateEPK17QDBusPlatformMenuiRK5Q'
        'ListI7QStringE',
        self._addressOf(menu), depth, self._valueOf(propertyNames),
    )

  @overload(QDBusPlatformMenuItem, int, QStringList)
  def populate(
      self,
      item: Optional[QDBusPlatformMenuItem],
      depth: int,
      propertyNames: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QDBusMenuLayoutItem::populate(const
    QDBusPlatformMenuItem *item, int depth, const QStringList
    &propertyNames)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenulayoutitem.html#populate

    Parameters
    ----------

    item : Optional[QDBusPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depth : int
      Passed on as it is.

    propertyNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDBusMenuLayoutItem::populate(const QDBusPlatformMenuItem *item,
    #      int depth, const QStringList &propertyNames)
    self.uglySide.call(
        'ritual_ZN19QDBusMenuLayoutItem8populateEPK21QDBusPlatformMenuItemi'
        'RK5QListI7QStringE',
        self._addressOf(item), depth, self._valueOf(propertyNames),
    )


#  Qt's 'QList<QDBusMenuLayoutItem>': the list of QDBusMenuLayoutItem, which
#  'QList[QDBusMenuLayoutItem]' gives. It is made here, so that there is one
#  as soon as there can be a QDBusMenuLayoutItem. Qt has a name of its own
#  for it.
QDBusMenuLayoutItemList = QList.createSpecialization(
    QDBusMenuLayoutItem, 'value',
    name='QDBusMenuLayoutItemList',
    make='ritual_list_make_QDBusMenuLayoutItem',
    add='ritual_list_add_QDBusMenuLayoutItem',
    size='ritual_list_size_QDBusMenuLayoutItem',
    at='ritual_list_at_QDBusMenuLayoutItem',
    drop='ritual_list_drop_QDBusMenuLayoutItem',
)
