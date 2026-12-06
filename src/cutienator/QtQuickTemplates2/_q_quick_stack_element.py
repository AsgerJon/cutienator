"""
QQuickStackElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstackelement_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStackElement to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QSet
from ..QtQml import QV4
from ..QtQuick import QQuickItemChangeListener
from ..QtQuick import QQuickItemViewTransitionableItem
from ..QtQuick import QQuickItemViewTransitioner
from . import QQuickStackView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QRectF
  from ..QtQml import RequiredProperties
  from ..QtQuick import QQuickItem, QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickItem = WAIT['QQuickItem']
  QQuickTransition = WAIT['QQuickTransition']
  QRectF = WAIT['QRectF']
  RequiredProperties = WAIT['RequiredProperties']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStackElement(QQuickItemViewTransitionableItem, QQuickItemChangeListener):
  """
  The cute side of Qt's QQuickStackElement: a plain Python object standing in
  front of one C++ QQuickStackElement.

  It is built on the cute 'QQuickItemViewTransitionableItem', as Qt's
  QQuickStackElement is built on Qt's QQuickItemViewTransitionableItem, and
  has everything that class has. It is built on the cute
  'QQuickItemChangeListener' as well, as Qt's QQuickStackElement is built on
  Qt's QQuickItemChangeListener too, and has everything that class has.

  C++ hands a QQuickStackElement around as a copy, so every C++
  QQuickStackElement behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStackElement that has a ritual and that Python
  can call so far, 12 names in all: 'load', 'incubate', 'initialize',
  'setIndex', 'setView', 'setStatus', 'setVisible',
  'transitionNextReposition', 'prepareTransition', 'startTransition',
  'completeTransition', 'itemDestroyed'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQuickStackElement that Python can read are attributes, 13
  in all: 'index', 'init', 'removal', 'ownItem', 'ownComponent',
  'widthValid', 'heightValid', 'component', 'view', 'originalParent',
  'status', 'properties', 'qmlCallingContext'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStackElement::~QQuickStackElement()': the destructor: Python
    removes its C++ QQuickStackElement by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickStackElement::originalParent': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 18 functions Qt declares: 5 leans on 'non-virtual thunk to
  QQuickStackElement.

  What to expect
  --------------

  - The C++ QQuickStackElement is created at the first use, not by
    'QQuickStackElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStackElement back gives a copy the ritual made
    for Python, in a new cute QQuickStackElement.
  - Each name of Qt's QQuickStackElement that has no cute function yet,
    '__init__', 'fromObject', 'fromStackViewArg', 'fromString', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStackElement'

  #  Qt's QQuickStackElement is built on more than one class. The part of a
  #  C++ QQuickStackElement that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemChangeListener':
          'ritual_cast_QQuickStackElement_QQuickItemChangeListener',
  }

  #  A C++ QQuickStackElement Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickStackElement'

  #  Qt's '~QQuickStackElement()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStackElement behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickStackElementD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStackElement, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  init = Field()
  removal = Field()
  ownItem = Field()
  ownComponent = Field()
  widthValid = Field()
  heightValid = Field()
  component = Field()
  view = Field()
  originalParent = Field()
  status = Field()
  properties = Field()
  qmlCallingContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickStackElement::index'.
    """
    #  reads the data member int QQuickStackElement::index
    return self.uglySide.call('ritual_get_18QQuickStackElement5index')

  @init.GET
  def _getInit(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::init'.
    """
    #  reads the data member bool QQuickStackElement::init
    return self.uglySide.call('ritual_get_18QQuickStackElement4init')

  @removal.GET
  def _getRemoval(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::removal'.
    """
    #  reads the data member bool QQuickStackElement::removal
    return self.uglySide.call('ritual_get_18QQuickStackElement7removal')

  @ownItem.GET
  def _getOwnItem(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::ownItem'.
    """
    #  reads the data member bool QQuickStackElement::ownItem
    return self.uglySide.call('ritual_get_18QQuickStackElement7ownItem')

  @ownComponent.GET
  def _getOwnComponent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::ownComponent'.
    """
    #  reads the data member bool QQuickStackElement::ownComponent
    return self.uglySide.call(
        'ritual_get_18QQuickStackElement12ownComponent',
    )

  @widthValid.GET
  def _getWidthValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::widthValid'.
    """
    #  reads the data member bool QQuickStackElement::widthValid
    return self.uglySide.call('ritual_get_18QQuickStackElement10widthValid')

  @heightValid.GET
  def _getHeightValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackElement::heightValid'.
    """
    #  reads the data member bool QQuickStackElement::heightValid
    return self.uglySide.call('ritual_get_18QQuickStackElement11heightValid')

  @component.GET
  def _getComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickStackElement::component'.
    """
    #  reads the data member QQmlComponent * QQuickStackElement::component
    address = self.uglySide.call('ritual_get_18QQuickStackElement9component')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @view.GET
  def _getView(self) -> Optional[QQuickStackView]:
    """
    Reads Qt's data member 'QQuickStackView * QQuickStackElement::view'.
    """
    #  reads the data member QQuickStackView * QQuickStackElement::view
    address = self.uglySide.call('ritual_get_18QQuickStackElement4view')
    return QQuickStackView._cuteAt(address)

  @originalParent.GET
  def _getOriginalParent(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickStackElement::originalParent'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickStackElement::originalParent
    address = self.uglySide.call(
        'ritual_get_18QQuickStackElement14originalParent',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @status.GET
  def _getStatus(self) -> QQuickStackView.Status:
    """
    Reads Qt's data member 'QQuickStackView::Status
    QQuickStackElement::status'.
    """
    #  reads the data member QQuickStackView::Status
    #      QQuickStackElement::status
    return QQuickStackView.Status(self.uglySide.call(
        'ritual_get_18QQuickStackElement6status',
    ))

  @properties.GET
  def _getProperties(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQuickStackElement::properties' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickStackElement. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQuickStackElement::properties
    address = self.uglySide.call(
        'ritual_get_18QQuickStackElement10properties',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @qmlCallingContext.GET
  def _getQmlCallingContext(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQuickStackElement::qmlCallingContext' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickStackElement. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQuickStackElement::qmlCallingContext
    address = self.uglySide.call(
        'ritual_get_18QQuickStackElement17qmlCallingContext',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickStackElement::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQuickStackElement::index
    self.uglySide.call('ritual_set_18QQuickStackElement5index', value)

  @init.SET
  def _setInit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::init'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('init', value, bool)
    #  writes the data member bool QQuickStackElement::init
    self.uglySide.call('ritual_set_18QQuickStackElement4init', value)

  @removal.SET
  def _setRemoval(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::removal'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('removal', value, bool)
    #  writes the data member bool QQuickStackElement::removal
    self.uglySide.call('ritual_set_18QQuickStackElement7removal', value)

  @ownItem.SET
  def _setOwnItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::ownItem'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownItem', value, bool)
    #  writes the data member bool QQuickStackElement::ownItem
    self.uglySide.call('ritual_set_18QQuickStackElement7ownItem', value)

  @ownComponent.SET
  def _setOwnComponent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::ownComponent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownComponent', value, bool)
    #  writes the data member bool QQuickStackElement::ownComponent
    self.uglySide.call(
        'ritual_set_18QQuickStackElement12ownComponent', value,
    )

  @widthValid.SET
  def _setWidthValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::widthValid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('widthValid', value, bool)
    #  writes the data member bool QQuickStackElement::widthValid
    self.uglySide.call('ritual_set_18QQuickStackElement10widthValid', value)

  @heightValid.SET
  def _setHeightValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackElement::heightValid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('heightValid', value, bool)
    #  writes the data member bool QQuickStackElement::heightValid
    self.uglySide.call('ritual_set_18QQuickStackElement11heightValid', value)

  @component.SET
  def _setComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickStackElement::component'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('component', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickStackElement::component
    self.uglySide.call(
        'ritual_set_18QQuickStackElement9component', self._addressOf(value),
    )

  @view.SET
  def _setView(self, value: QQuickStackView) -> None:
    """
    Writes Qt's data member 'QQuickStackView * QQuickStackElement::view'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickStackView, NoneType)):
      raise TypeException('view', value, QQuickStackView, NoneType)
    #  writes the data member QQuickStackView * QQuickStackElement::view
    self.uglySide.call(
        'ritual_set_18QQuickStackElement4view', self._addressOf(value),
    )

  @status.SET
  def _setStatus(self, value: QQuickStackView.Status) -> None:
    """
    Writes Qt's data member 'QQuickStackView::Status
    QQuickStackElement::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStackView.Status):
      raise TypeException('status', value, QQuickStackView.Status)
    #  writes the data member QQuickStackView::Status
    #      QQuickStackElement::status
    self.uglySide.call('ritual_set_18QQuickStackElement6status', value.value)

  @properties.SET
  def _setProperties(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQuickStackElement::properties'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('properties', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQuickStackElement::properties
    self.uglySide.call(
        'ritual_set_18QQuickStackElement10properties', self._valueOf(value),
    )

  @qmlCallingContext.SET
  def _setQmlCallingContext(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQuickStackElement::qmlCallingContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('qmlCallingContext', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQuickStackElement::qmlCallingContext
    self.uglySide.call(
        'ritual_set_18QQuickStackElement17qmlCallingContext',
        self._valueOf(value),
    )

  @overload(int)
  def setIndex(self, index: int) -> None:
    """
    Calls Qt's 'void QQuickStackElement::setIndex(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#setIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQuickStackElement::setIndex(int index)
    self.uglySide.call('ritual_ZN18QQuickStackElement8setIndexEi', index)

  @overload(QQuickStackView)
  @overload(NoneType)
  def setView(self, view: Optional[QQuickStackView]) -> None:
    """
    Calls Qt's 'void QQuickStackElement::setView(QQuickStackView *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#setView

    Parameters
    ----------

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackElement::setView(QQuickStackView *view)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement7setViewEP15QQuickStackView',
        self._addressOf(view),
    )

  @overload(QQuickStackView.Status)
  def setStatus(self, status: QQuickStackView.Status) -> None:
    """
    Calls Qt's 'void QQuickStackElement::setStatus(QQuickStackView::Status
    status)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#setStatus

    Parameters
    ----------

    status : QQuickStackView.Status
      Passed on as its number.
    """
    #  void QQuickStackElement::setStatus(QQuickStackView::Status status)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement9setStatusEN15QQuickStackView6StatusE',
        status.value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickStackElement::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickStackElement::setVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement10setVisibleEb', visible,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQuickStackElement::QQuickStackElement()': leans on 'non-virtual
      thunk to QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'QQuickStackElement::QQuickStackElement(const QQuickStackElement
      &other)': leans on 'non-virtual thunk to
      QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QQuickStackElement.__init__' has no cute function yet. Qt's "
        "'QQuickStackElement::QQuickStackElement()': leans on 'non-virtual "
        "thunk to QQuickStackElement::itemDestroyed(QQuickItem*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's "
        "'QQuickStackElement::QQuickStackElement(const QQuickStackElement "
        "&other)': leans on 'non-virtual thunk to "
        "QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  @overload(WAIT['QV4.ExecutionEngine'], QQuickStackView)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, QQuickStackView)
  @overload(NoneType, NoneType)
  def load(
      self,
      v4: Optional[QV4.ExecutionEngine],
      parent: Optional[QQuickStackView],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickStackElement::load(QV4::ExecutionEngine *v4,
    QQuickStackView *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#load

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickStackElement::load(QV4::ExecutionEngine *v4,
    #      QQuickStackView *parent)
    return self.uglySide.call(
        'ritual_ZN18QQuickStackElement4loadEPN3QV415ExecutionEngineEP15QQui'
        'ckStackView',
        self._addressOf(v4), self._addressOf(parent),
    )

  @overload(WAIT['QV4.ExecutionEngine'], QObject, RequiredProperties)
  @overload(WAIT['QV4.ExecutionEngine'], QObject, NoneType)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, RequiredProperties)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, NoneType)
  @overload(NoneType, QObject, RequiredProperties)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, RequiredProperties)
  @overload(NoneType, NoneType, NoneType)
  def incubate(
      self,
      v4: Optional[QV4.ExecutionEngine],
      object: Optional[QObject],
      requiredProperties: Optional[RequiredProperties],
  ) -> None:
    """
    Calls Qt's 'void QQuickStackElement::incubate(QV4::ExecutionEngine *v4,
    QObject *object, RequiredProperties *requiredProperties)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#incubate

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    requiredProperties : Optional[RequiredProperties]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackElement::incubate(QV4::ExecutionEngine *v4, QObject
    #      *object, RequiredProperties *requiredProperties)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement8incubateEPN3QV415ExecutionEngineEP7Q'
        'ObjectP18RequiredProperties',
        self._addressOf(v4), self._addressOf(object, 'QObject'),
        self._addressOf(requiredProperties),
    )

  @overload(WAIT['QV4.ExecutionEngine'], RequiredProperties)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, RequiredProperties)
  @overload(NoneType, NoneType)
  def initialize(
      self,
      v4: Optional[QV4.ExecutionEngine],
      requiredProperties: Optional[RequiredProperties],
  ) -> None:
    """
    Calls Qt's 'void QQuickStackElement::initialize(QV4::ExecutionEngine *v4,
    RequiredProperties *requiredProperties)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackelement.html#initialize

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    requiredProperties : Optional[RequiredProperties]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackElement::initialize(QV4::ExecutionEngine *v4,
    #      RequiredProperties *requiredProperties)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement10initializeEPN3QV415ExecutionEngineE'
        'P18RequiredProperties',
        self._addressOf(v4), self._addressOf(requiredProperties),
    )

  @overload(
      QQuickItemViewTransitioner, QQuickItemViewTransitioner.TransitionType,
      bool,
  )
  @overload(NoneType, QQuickItemViewTransitioner.TransitionType, bool)
  def transitionNextReposition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      type: QQuickItemViewTransitioner.TransitionType,
      asTarget: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickStackElement::transitionNextReposition(QQuickItemViewTransitioner
    *transitioner, QQuickItemViewTransitioner::TransitionType type, bool
    asTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackelement.html#transitionNextReposition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QQuickItemViewTransitioner.TransitionType
      Passed on as its number.

    asTarget : bool
      Passed on as it is.
    """
    #  void QQuickStackElement::transitionNextReposition(
    #      QQuickItemViewTransitioner *transitioner,
    #      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement24transitionNextRepositionEP26QQuickI'
        'temViewTransitionerNS0_14TransitionTypeEb',
        self._addressOf(transitioner), type.value, asTarget,
    )

  @overload(QQuickItemViewTransitioner, QRectF)
  @overload(NoneType, QRectF)
  def prepareTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      viewBounds: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickStackElement::prepareTransition(QQuickItemViewTransitioner
    *transitioner, const QRectF &viewBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackelement.html#prepareTransition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewBounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QQuickStackElement::prepareTransition(QQuickItemViewTransitioner
    #      *transitioner, const QRectF &viewBounds)
    return self.uglySide.call(
        'ritual_ZN18QQuickStackElement17prepareTransitionEP26QQuickItemView'
        'TransitionerRK6QRectF',
        self._addressOf(transitioner), self._valueOf(viewBounds),
    )

  @overload(QQuickItemViewTransitioner, QQuickStackView.Status)
  @overload(NoneType, QQuickStackView.Status)
  def startTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      status: QQuickStackView.Status,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickStackElement::startTransition(QQuickItemViewTransitioner
    *transitioner, QQuickStackView::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackelement.html#startTransition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    status : QQuickStackView.Status
      Passed on as its number.
    """
    #  void QQuickStackElement::startTransition(QQuickItemViewTransitioner
    #      *transitioner, QQuickStackView::Status status)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement15startTransitionEP26QQuickItemViewTr'
        'ansitionerN15QQuickStackView6StatusE',
        self._addressOf(transitioner), status.value,
    )

  @overload(QQuickTransition)
  @overload(NoneType)
  def completeTransition(
      self,
      quickTransition: Optional[QQuickTransition],
  ) -> None:
    """
    Calls Qt's 'void QQuickStackElement::completeTransition(QQuickTransition
    *quickTransition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackelement.html#completeTransition

    Parameters
    ----------

    quickTransition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackElement::completeTransition(QQuickTransition
    #      *quickTransition)
    self.uglySide.call(
        'ritual_ZN18QQuickStackElement18completeTransitionEP16QQuickTransit'
        'ion',
        self._addressOf(quickTransition),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickStackElement::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackelement.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackElement::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN18QQuickStackElement13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickStackElement13itemDestroyedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @staticmethod
  def fromObject(*__, **_) -> Never:
    """
    Qt's 'QQuickStackElement *QQuickStackElement::fromObject(QObject *object,
    QQuickStackView *view, QString *error)': leans on 'non-virtual thunk to
    QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStackElement.fromObject' has no cute function yet. Qt's "
        "'QQuickStackElement *QQuickStackElement::fromObject(QObject "
        "*object, QQuickStackView *view, QString *error)': leans on "
        "'non-virtual thunk to "
        "QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def fromStackViewArg(*__, **_) -> Never:
    """
    Qt's 'QQuickStackElement *QQuickStackElement::fromStackViewArg(QQmlEngine
    *engine, QQuickStackView *view, QQuickStackViewArg arg)': leans on
    'non-virtual thunk to QQuickStackElement::itemDestroyed(QQuickItem*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStackElement.fromStackViewArg' has no cute function yet. "
        "Qt's 'QQuickStackElement "
        "*QQuickStackElement::fromStackViewArg(QQmlEngine *engine, "
        "QQuickStackView *view, QQuickStackViewArg arg)': leans on "
        "'non-virtual thunk to "
        "QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def fromString(*__, **_) -> Never:
    """
    Qt's 'QQuickStackElement *QQuickStackElement::fromString(QQmlEngine
    *engine, const QString &str, QQuickStackView *view, QString *error)':
    leans on 'non-virtual thunk to
    QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStackElement.fromString' has no cute function yet. Qt's "
        "'QQuickStackElement *QQuickStackElement::fromString(QQmlEngine "
        "*engine, const QString &str, QQuickStackView *view, QString "
        "*error)': leans on 'non-virtual thunk to "
        "QQuickStackElement::itemDestroyed(QQuickItem*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")


#  Qt's 'QList<QQuickStackElement *>': the list of QQuickStackElement, which
#  'QList[QQuickStackElement]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickStackElement.
QList.createSpecialization(
    QQuickStackElement, 'address',
    make='ritual_list_make_QQuickStackElement_ptr',
    add='ritual_list_add_QQuickStackElement_ptr',
    size='ritual_list_size_QQuickStackElement_ptr',
    at='ritual_list_at_QQuickStackElement_ptr',
    drop='ritual_list_drop_QQuickStackElement_ptr',
)


#  Qt's 'QSet<QQuickStackElement *>': the set of QQuickStackElement, which
#  'QSet[QQuickStackElement]' gives. It is made here, so that there is one as
#  soon as there can be a QQuickStackElement.
QSet.createSpecialization(
    QQuickStackElement, 'address',
    make='ritual_qset_make_QQuickStackElement_ptr',
    add='ritual_qset_add_QQuickStackElement_ptr',
    size='ritual_qset_size_QQuickStackElement_ptr',
    at='ritual_qset_at_QQuickStackElement_ptr',
    drop='ritual_qset_drop_QQuickStackElement_ptr',
)
