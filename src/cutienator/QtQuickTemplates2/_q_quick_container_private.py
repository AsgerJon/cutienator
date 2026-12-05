"""
QQuickContainerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickcontainer_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickContainerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItemPrivate
from . import QQuickControlPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtQuick import QQuickItem
  from . import QQuickContainer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickContainer = WAIT['QQuickContainer']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickContainerPrivate(QQuickControlPrivate):
  """
  The cute side of Qt's QQuickContainerPrivate: a plain Python object
  standing in front of one C++ QQuickContainerPrivate.

  It is built on the cute 'QQuickControlPrivate', as Qt's
  QQuickContainerPrivate is built on Qt's QQuickControlPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickContainerPrivate that has a ritual and that
  Python can call so far, 28 names in all: 'q_func', 'get', 'init',
  'cleanup', 'itemAt', 'insertItem', 'moveItem', 'removeItem',
  'reorderItems', 'maybeCullItem', 'maybeCullItems',
  '_q_currentIndexChanged', 'itemChildAdded', 'itemSiblingOrderChanged',
  'itemParentChanged', 'itemDestroyed', 'contentData_append',
  'contentData_count', 'contentData_at', 'contentData_clear',
  'contentChildren_append', 'contentChildren_count', 'contentChildren_at',
  'contentChildren_clear', 'updateContentWidth', 'updateContentHeight',
  'getContentWidth', 'getContentHeight'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickContainerPrivate that
  Python can read are attributes, 9 in all: 'hasContentWidth',
  'hasContentHeight', 'contentWidth', 'contentHeight', 'contentData',
  'contentModel', 'currentIndex', 'updatingCurrent', 'changeTypes'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickContainer *QQuickContainerPrivate::q_func() const':
    takes in Python what 'QQuickContainer *QQuickContainerPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickContainerPrivate is created at the first use, not by
    'QQuickContainerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickContainerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickContainer)
  @overload(NoneType)
  def get(
      container: Optional[QQuickContainer],
  ) -> Optional[QQuickContainerPrivate]:
    """
    Calls Qt's 'QQuickContainerPrivate
    *QQuickContainerPrivate::get(QQuickContainer *container)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcontainerprivate.html#get

    Parameters
    ----------

    container : Optional[QQuickContainer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickContainerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickContainerPrivate *QQuickContainerPrivate::get(QQuickContainer
    #      *container)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate3getEP15QQuickContainer',
        CuteMixin._addressOf(container),
    )
    return QQuickContainerPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def contentData_append(
      prop: Optional[int],
      obj: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickContainerPrivate::contentData_append(QQmlListProperty<QObject>
    *prop, QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentData_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::contentData_append(
    #      QQmlListProperty<QObject> *prop, QObject *obj)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate18contentData_appendEP16QQmlListP'
        'ropertyI7QObjectEPS1_',
        prop, CuteMixin._addressOf(obj, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def contentData_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickContainerPrivate::contentData_count(QQmlListProperty<QObject>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentData_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickContainerPrivate::contentData_count(
    #      QQmlListProperty<QObject> *prop)
    return Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate17contentData_countEP16QQmlListPr'
        'opertyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def contentData_at(prop: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickContainerPrivate::contentData_at(QQmlListProperty<QObject> *prop,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentData_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject
    #      *QQuickContainerPrivate::contentData_at(QQmlListProperty<QObject>
    #      *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate14contentData_atEP16QQmlListPrope'
        'rtyI7QObjectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def contentData_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickContainerPrivate::contentData_clear(QQmlListProperty<QObject>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentData_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickContainerPrivate::contentData_clear(
    #      QQmlListProperty<QObject> *prop)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate17contentData_clearEP16QQmlListPr'
        'opertyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, QQuickItem)
  @overload(int, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def contentChildren_append(
      prop: Optional[int],
      obj: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::contentChildren_append(
    QQmlListProperty<QQuickItem> *prop, QQuickItem *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentChildren_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    obj : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::contentChildren_append(
    #      QQmlListProperty<QQuickItem> *prop, QQuickItem *obj)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate22contentChildren_appendEP16QQmlL'
        'istPropertyI10QQuickItemEPS1_',
        prop, CuteMixin._addressOf(obj),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def contentChildren_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickContainerPrivate::contentChildren_count(
    QQmlListProperty<QQuickItem> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentChildren_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickContainerPrivate::contentChildren_count(
    #      QQmlListProperty<QQuickItem> *prop)
    return Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate21contentChildren_countEP16QQmlLi'
        'stPropertyI10QQuickItemE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def contentChildren_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickContainerPrivate::contentChildren_at(QQmlListProperty<QQuickItem>
    *prop, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentChildren_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickContainerPrivate::contentChildren_at(
    #      QQmlListProperty<QQuickItem> *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate18contentChildren_atEP16QQmlListP'
        'ropertyI10QQuickItemEx',
        prop, index,
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def contentChildren_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::contentChildren_clear(
    QQmlListProperty<QQuickItem> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#contentChildren_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickContainerPrivate::contentChildren_clear(
    #      QQmlListProperty<QQuickItem> *prop)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickContainerPrivate21contentChildren_clearEP16QQmlLi'
        'stPropertyI10QQuickItemE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickContainerPrivate'

  #  A C++ QQuickContainerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickContainerPrivate'

  #  The functions Qt calls itself that QQuickContainerPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemChildAdded': (
          ('_ZN22QQuickContainerPrivate14itemChildAddedEP10QQuickItemS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemSiblingOrderChanged': (
          ('_ZN22QQuickContainerPrivate23itemSiblingOrderChangedEP10QQuickI'
           'tem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemParentChanged': (
          ('_ZN22QQuickContainerPrivate17itemParentChangedEP10QQuickItemS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickContainerPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hasContentWidth = Field()
  hasContentHeight = Field()
  contentWidth = Field()
  contentHeight = Field()
  contentData = Field()
  contentModel = Field()
  currentIndex = Field()
  updatingCurrent = Field()
  changeTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasContentWidth.GET
  def _getHasContentWidth(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickContainerPrivate::hasContentWidth'.
    """
    #  reads the data member bool QQuickContainerPrivate::hasContentWidth
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate15hasContentWidth',
    )

  @hasContentHeight.GET
  def _getHasContentHeight(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickContainerPrivate::hasContentHeight'.
    """
    #  reads the data member bool QQuickContainerPrivate::hasContentHeight
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate16hasContentHeight',
    )

  @contentWidth.GET
  def _getContentWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickContainerPrivate::contentWidth'.
    """
    #  reads the data member qreal QQuickContainerPrivate::contentWidth
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate12contentWidth',
    )

  @contentHeight.GET
  def _getContentHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickContainerPrivate::contentHeight'.
    """
    #  reads the data member qreal QQuickContainerPrivate::contentHeight
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate13contentHeight',
    )

  @contentData.GET
  def _getContentData(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QObjectList QQuickContainerPrivate::contentData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickContainerPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QObjectList QQuickContainerPrivate::contentData
    address = self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate11contentData',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @contentModel.GET
  def _getContentModel(self) -> Optional[QQmlObjectModel]:
    """
    Reads Qt's data member 'QQmlObjectModel *
    QQuickContainerPrivate::contentModel'.
    """
    #  reads the data member QQmlObjectModel *
    #      QQuickContainerPrivate::contentModel
    address = self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate12contentModel',
    )
    from ..QtQmlModels import QQmlObjectModel
    return QQmlObjectModel._cuteAt(address)

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickContainerPrivate::currentIndex'.
    """
    #  reads the data member qsizetype QQuickContainerPrivate::currentIndex
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate12currentIndex',
    )

  @updatingCurrent.GET
  def _getUpdatingCurrent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickContainerPrivate::updatingCurrent'.
    """
    #  reads the data member bool QQuickContainerPrivate::updatingCurrent
    return self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate15updatingCurrent',
    )

  @changeTypes.GET
  def _getChangeTypes(self) -> QQuickItemPrivate.ChangeTypes:
    """
    Reads Qt's data member 'QQuickItemPrivate::ChangeTypes
    QQuickContainerPrivate::changeTypes'.
    """
    #  reads the data member QQuickItemPrivate::ChangeTypes
    #      QQuickContainerPrivate::changeTypes
    return QQuickItemPrivate.ChangeTypes(self.uglySide.call(
        'ritual_get_22QQuickContainerPrivate11changeTypes',
    ))

  @overload(int)
  def itemAt(self, index: int) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickContainerPrivate::itemAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcontainerprivate.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickContainerPrivate::itemAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickContainerPrivate6itemAtEi', index,
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def getContentWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickContainerPrivate::getContentWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#getContentWidth
    """
    #  qreal QQuickContainerPrivate::getContentWidth() const
    ritual = 'ritual_ZNK22QQuickContainerPrivate15getContentWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickContainerPrivate15getContentWidthEv'
    return self.uglySide.call(ritual)

  def getContentHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickContainerPrivate::getContentHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#getContentHeight
    """
    #  qreal QQuickContainerPrivate::getContentHeight() const
    ritual = 'ritual_ZNK22QQuickContainerPrivate16getContentHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickContainerPrivate16getContentHeightEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasContentWidth.SET
  def _setHasContentWidth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickContainerPrivate::hasContentWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasContentWidth', value, bool)
    #  writes the data member bool QQuickContainerPrivate::hasContentWidth
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate15hasContentWidth', value,
    )

  @hasContentHeight.SET
  def _setHasContentHeight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickContainerPrivate::hasContentHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasContentHeight', value, bool)
    #  writes the data member bool QQuickContainerPrivate::hasContentHeight
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate16hasContentHeight', value,
    )

  @contentWidth.SET
  def _setContentWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickContainerPrivate::contentWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('contentWidth', value, int, float)
    #  writes the data member qreal QQuickContainerPrivate::contentWidth
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate12contentWidth', value,
    )

  @contentHeight.SET
  def _setContentHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickContainerPrivate::contentHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('contentHeight', value, int, float)
    #  writes the data member qreal QQuickContainerPrivate::contentHeight
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate13contentHeight', value,
    )

  @contentData.SET
  def _setContentData(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QObjectList
    QQuickContainerPrivate::contentData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('contentData', value, QList[QObject])
    #  writes the data member QObjectList QQuickContainerPrivate::contentData
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate11contentData',
        self._valueOf(value),
    )

  @contentModel.SET
  def _setContentModel(self, value: QQmlObjectModel) -> None:
    """
    Writes Qt's data member 'QQmlObjectModel *
    QQuickContainerPrivate::contentModel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQmlModels import QQmlObjectModel
    if not isinstance(value, (QQmlObjectModel, NoneType)):
      raise TypeException('contentModel', value, QQmlObjectModel, NoneType)
    #  writes the data member QQmlObjectModel *
    #      QQuickContainerPrivate::contentModel
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate12contentModel',
        self._addressOf(value),
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickContainerPrivate::currentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member qsizetype QQuickContainerPrivate::currentIndex
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate12currentIndex', value,
    )

  @updatingCurrent.SET
  def _setUpdatingCurrent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickContainerPrivate::updatingCurrent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingCurrent', value, bool)
    #  writes the data member bool QQuickContainerPrivate::updatingCurrent
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate15updatingCurrent', value,
    )

  @changeTypes.SET
  def _setChangeTypes(self, value: QQuickItemPrivate.ChangeTypes) -> None:
    """
    Writes Qt's data member 'QQuickItemPrivate::ChangeTypes
    QQuickContainerPrivate::changeTypes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickItemPrivate.ChangeTypes):
      raise TypeException(
          'changeTypes', value, QQuickItemPrivate.ChangeTypes)
    #  writes the data member QQuickItemPrivate::ChangeTypes
    #      QQuickContainerPrivate::changeTypes
    self.uglySide.call(
        'ritual_set_22QQuickContainerPrivate11changeTypes', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickContainerPrivate::QQuickContainerPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#QQuickContainerPrivate
    """
    #  QQuickContainerPrivate::QQuickContainerPrivate()
    self._noteCreation(QQuickContainerPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN22QQuickContainerPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickContainer]:
    """
    Calls Qt's 'QQuickContainer *QQuickContainerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcontainerprivate.html#q_func

    Returns
    -------

    Optional[QQuickContainer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickContainer *QQuickContainerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate6q_funcEv',
    )
    from . import QQuickContainer
    return QQuickContainer._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcontainerprivate.html#init
    """
    #  void QQuickContainerPrivate::init()
    self.uglySide.call('ritual_ZN22QQuickContainerPrivate4initEv')

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#cleanup
    """
    #  void QQuickContainerPrivate::cleanup()
    self.uglySide.call('ritual_ZN22QQuickContainerPrivate7cleanupEv')

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  def insertItem(self, index: int, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::insertItem(int index, QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#insertItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::insertItem(int index, QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate10insertItemEiP10QQuickItem',
        index, self._addressOf(item),
    )

  @overload(int, int, QQuickItem)
  @overload(int, int, NoneType)
  def moveItem(
      self,
      from_: int,
      to: int,
      item: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::moveItem(int from, int to,
    QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#moveItem

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::moveItem(int from, int to, QQuickItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate8moveItemEiiP10QQuickItem',
        from_, to, self._addressOf(item),
    )

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  def removeItem(self, index: int, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::removeItem(int index, QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#removeItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::removeItem(int index, QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate10removeItemEiP10QQuickItem',
        index, self._addressOf(item),
    )

  def reorderItems(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::reorderItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#reorderItems
    """
    #  void QQuickContainerPrivate::reorderItems()
    self.uglySide.call('ritual_ZN22QQuickContainerPrivate12reorderItemsEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def maybeCullItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::maybeCullItem(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#maybeCullItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::maybeCullItem(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate13maybeCullItemEP10QQuickItem',
        self._addressOf(item),
    )

  def maybeCullItems(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::maybeCullItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#maybeCullItems
    """
    #  void QQuickContainerPrivate::maybeCullItems()
    self.uglySide.call('ritual_ZN22QQuickContainerPrivate14maybeCullItemsEv')

  def _q_currentIndexChanged(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::_q_currentIndexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#_q_currentIndexChanged
    """
    #  void QQuickContainerPrivate::_q_currentIndexChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate22_q_currentIndexChangedEv',
    )

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def itemChildAdded(
      self,
      item: Optional[QQuickItem],
      child: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::itemChildAdded(QQuickItem *item,
    QQuickItem *child)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#itemChildAdded

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    child : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::itemChildAdded(QQuickItem *item,
    #      QQuickItem *child)
    ritual = (
        'ritual_ZN22QQuickContainerPrivate14itemChildAddedEP10QQuickItemS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickContainerPrivate14itemChildAddedEP10QQuickI'
          'temS1_')
    self.uglySide.call(ritual, self._addressOf(item), self._addressOf(child))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemSiblingOrderChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickContainerPrivate::itemSiblingOrderChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::itemSiblingOrderChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN22QQuickContainerPrivate23itemSiblingOrderChangedEP10QQui'
        'ckItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickContainerPrivate23itemSiblingOrderChangedEP'
          '10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def itemParentChanged(
      self,
      item: Optional[QQuickItem],
      parent: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::itemParentChanged(QQuickItem
    *item, QQuickItem *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#itemParentChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::itemParentChanged(QQuickItem *item,
    #      QQuickItem *parent)
    ritual = (
        'ritual_ZN22QQuickContainerPrivate17itemParentChangedEP10QQuickItem'
        'S1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickContainerPrivate17itemParentChangedEP10QQui'
          'ckItemS1_')
    self.uglySide.call(
        ritual, self._addressOf(item), self._addressOf(parent),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::itemDestroyed(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickContainerPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN22QQuickContainerPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickContainerPrivate13itemDestroyedEP10QQuickIt'
          'em')
    self.uglySide.call(ritual, self._addressOf(item))

  def updateContentWidth(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::updateContentWidth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#updateContentWidth
    """
    #  void QQuickContainerPrivate::updateContentWidth()
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate18updateContentWidthEv',
    )

  def updateContentHeight(self) -> None:
    """
    Calls Qt's 'void QQuickContainerPrivate::updateContentHeight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontainerprivate.html#updateContentHeight
    """
    #  void QQuickContainerPrivate::updateContentHeight()
    self.uglySide.call(
        'ritual_ZN22QQuickContainerPrivate19updateContentHeightEv',
    )
