"""
ScatterRenderItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatterrenderitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScatterRenderItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import AbstractRenderItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']


class ScatterRenderItem(AbstractRenderItem):
  """
  The cute side of Qt's ScatterRenderItem: a plain Python object standing in
  front of one C++ ScatterRenderItem.

  It is built on the cute 'AbstractRenderItem', as Qt's ScatterRenderItem is
  built on Qt's AbstractRenderItem, and has everything that class has.

  C++ hands a ScatterRenderItem around as a copy, so every C++
  ScatterRenderItem behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScatterRenderItem that has a ritual and that Python
  can call so far, 4 names in all: 'position', 'setPosition', 'isVisible',
  'setVisible'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's ScatterRenderItem that Python can read are attributes,
  2 in all: 'm_position', 'm_visible'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScatterRenderItem &ScatterRenderItem::operator=(const
    ScatterRenderItem &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'ScatterRenderItem::~ScatterRenderItem()': the destructor: Python
    removes its C++ ScatterRenderItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ScatterRenderItem is created at the first use, not by
    'ScatterRenderItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScatterRenderItem back gives a copy the ritual made
    for Python, in a new cute ScatterRenderItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ScatterRenderItem'

  #  Qt's '~ScatterRenderItem()'. Naming it makes this a value class: Python
  #  owns every C++ ScatterRenderItem behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17ScatterRenderItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterRenderItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_position = Field()
  m_visible = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D ScatterRenderItem::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ScatterRenderItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D ScatterRenderItem::m_position
    address = self.uglySide.call(
        'ritual_get_17ScatterRenderItem10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterRenderItem::m_visible'.
    """
    #  reads the data member bool ScatterRenderItem::m_visible
    return self.uglySide.call('ritual_get_17ScatterRenderItem9m_visible')

  def position(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D &ScatterRenderItem::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterrenderitem.html#position

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D &ScatterRenderItem::position() const
    address = self.uglySide.call('ritual_ZNK17ScatterRenderItem8positionEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool ScatterRenderItem::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterrenderitem.html#isVisible
    """
    #  bool ScatterRenderItem::isVisible() const
    return self.uglySide.call('ritual_ZNK17ScatterRenderItem9isVisibleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D ScatterRenderItem::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D ScatterRenderItem::m_position
    self.uglySide.call(
        'ritual_set_17ScatterRenderItem10m_position', self._valueOf(value),
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ScatterRenderItem::m_visible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool ScatterRenderItem::m_visible
    self.uglySide.call('ritual_set_17ScatterRenderItem9m_visible', value)

  @overload(QVector3D)
  def setPosition(self, pos: QVector3D) -> None:
    """
    Calls Qt's 'void ScatterRenderItem::setPosition(const QVector3D &pos)'.

    Qt's own words: https://doc.qt.io/qt-6/scatterrenderitem.html#setPosition

    Parameters
    ----------

    pos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void ScatterRenderItem::setPosition(const QVector3D &pos)
    self.uglySide.call(
        'ritual_ZN17ScatterRenderItem11setPositionERK9QVector3D',
        self._valueOf(pos),
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void ScatterRenderItem::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/scatterrenderitem.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void ScatterRenderItem::setVisible(bool visible)
    self.uglySide.call('ritual_ZN17ScatterRenderItem10setVisibleEb', visible)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScatterRenderItem:
    """
    Gives a new ScatterRenderItem made by Qt's copy constructor: a C++
    ScatterRenderItem of its own, which Python owns, holding what this one
    holds.
    """
    return ScatterRenderItem(self)

  def __deepcopy__(self, memo: dict) -> ScatterRenderItem:
    """As '__copy__': C++ copies a ScatterRenderItem whole."""
    return ScatterRenderItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'ScatterRenderItem::ScatterRenderItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterrenderitem.html#ScatterRenderItem
    """
    #  ScatterRenderItem::ScatterRenderItem()
    self._noteCreation(ScatterRenderItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN17ScatterRenderItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ScatterRenderItem) -> None:
    """
    Notes what was given, for Qt's
    'ScatterRenderItem::ScatterRenderItem(const ScatterRenderItem &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterrenderitem.html#ScatterRenderItem

    Parameters
    ----------

    other : ScatterRenderItem
      Passed on as a value: Qt reads the C++ ScatterRenderItem, which stays
      Python's own.
    """
    #  ScatterRenderItem::ScatterRenderItem(const ScatterRenderItem &other)
    self._noteCreation(ScatterRenderItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN17ScatterRenderItemC1ERKS_',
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


#  Qt's 'QList<ScatterRenderItem>': the list of ScatterRenderItem, which
#  'QList[ScatterRenderItem]' gives. It is made here, so that there is one as
#  soon as there can be a ScatterRenderItem. Qt has a name of its own for it.
ScatterRenderItemArray = QList.createSpecialization(
    ScatterRenderItem, 'value',
    name='ScatterRenderItemArray',
    make='ritual_list_make_ScatterRenderItem',
    add='ritual_list_add_ScatterRenderItem',
    size='ritual_list_size_ScatterRenderItem',
    at='ritual_list_at_ScatterRenderItem',
    drop='ritual_list_drop_ScatterRenderItem',
)
