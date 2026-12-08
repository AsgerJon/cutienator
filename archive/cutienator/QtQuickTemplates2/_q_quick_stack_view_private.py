"""
QQuickStackViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstackview_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStackViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from ..QtQml import QV4
from ..QtQuick import QQuickItemViewTransitionChangeListener
from . import QQuickControlPrivate, QQuickStackView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQml import QQmlEngine, QQmlV4Function
  from ..QtQuick import QQuickItem, QQuickItemViewTransitionableItem
  from ..QtQuick import QQuickTransition
  from . import QQuickStackElement, QQuickStackTransition, QQuickStackViewArg
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlEngine = WAIT['QQmlEngine']
  QQmlV4Function = WAIT['QQmlV4Function']
  QQuickItem = WAIT['QQuickItem']
  QQuickItemViewTransitionableItem = WAIT['QQuickItemViewTransitionableItem']
  QQuickStackElement = WAIT['QQuickStackElement']
  QQuickStackTransition = WAIT['QQuickStackTransition']
  QQuickStackViewArg = WAIT['QQuickStackViewArg']
  QQuickTransition = WAIT['QQuickTransition']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStackViewPrivate(QQuickControlPrivate, QQuickItemViewTransitionChangeListener):
  """
  The cute side of Qt's QQuickStackViewPrivate: a plain Python object
  standing in front of one C++ QQuickStackViewPrivate.

  It is built on the cute 'QQuickControlPrivate', as Qt's
  QQuickStackViewPrivate is built on Qt's QQuickControlPrivate, and has
  everything that class has. It is built on the cute
  'QQuickItemViewTransitionChangeListener' as well, as Qt's
  QQuickStackViewPrivate is built on Qt's
  QQuickItemViewTransitionChangeListener too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QQuickStackViewPrivate that has a ritual and that
  Python can call so far, 18 names in all: 'q_func', 'get', 'warn',
  'warnOfInterruption', 'setCurrentItem', 'parseElements', 'findElement',
  'pushElements', 'pushElement', 'popElements', 'replaceElements',
  'popToItem', 'ensureTransitioner', 'startTransition', 'completeTransition',
  'viewItemTransitionFinished', 'setBusy', 'depthChange'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickStackViewPrivate that Python can read are attributes, 8 in all:
  'busy', 'modifyingElements', 'operation', 'initialItem', 'currentItem',
  'removing', 'removed', 'transitioner'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickStackView *QQuickStackViewPrivate::q_func() const':
    takes in Python what 'QQuickStackView *QQuickStackViewPrivate::q_func()'
    takes.
  - Qt's 'QQuickStackElement *QQuickStackViewPrivate::createElement(const
    QV4::Value &value, const QQmlRefPointer<QQmlContextData> &context,
    QString *error)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.

  What to expect
  --------------

  - The C++ QQuickStackViewPrivate is created at the first use, not by
    'QQuickStackViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStackViewPrivate.
  - Each name of Qt's QQuickStackViewPrivate that has no cute function yet,
    'createElement', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQuickStackViewPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CurrentItemPolicy(CuteNum, scoped=True):
    """
    The enum 'QQuickStackViewPrivate::CurrentItemPolicy' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    DoNotPop = Kee[int](0)
    Pop = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickStackView)
  @overload(NoneType)
  def get(
      view: Optional[QQuickStackView],
  ) -> Optional[QQuickStackViewPrivate]:
    """
    Calls Qt's 'QQuickStackViewPrivate
    *QQuickStackViewPrivate::get(QQuickStackView *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackviewprivate.html#get

    Parameters
    ----------

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickStackViewPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStackViewPrivate *QQuickStackViewPrivate::get(QQuickStackView
    #      *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickStackViewPrivate3getEP15QQuickStackView',
        CuteMixin._addressOf(view),
    )
    return QQuickStackViewPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStackViewPrivate'

  #  Qt's QQuickStackViewPrivate is built on more than one class. The part of
  #  a C++ QQuickStackViewPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemViewTransitionChangeListener':
          'ritual_cast_QQuickStackViewPrivate_QQuickItemViewTransitionChangeListener',
  }

  #  A C++ QQuickStackViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickStackViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStackViewPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  busy = Field()
  modifyingElements = Field()
  operation = Field()
  initialItem = Field()
  currentItem = Field()
  removing = Field()
  removed = Field()
  transitioner = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @busy.GET
  def _getBusy(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackViewPrivate::busy'.
    """
    #  reads the data member bool QQuickStackViewPrivate::busy
    return self.uglySide.call('ritual_get_22QQuickStackViewPrivate4busy')

  @modifyingElements.GET
  def _getModifyingElements(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackViewPrivate::modifyingElements'.
    """
    #  reads the data member bool QQuickStackViewPrivate::modifyingElements
    return self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate17modifyingElements',
    )

  @operation.GET
  def _getOperation(self) -> str:
    """
    Reads Qt's data member 'QString QQuickStackViewPrivate::operation'.
    """
    #  reads the data member QString QQuickStackViewPrivate::operation
    return self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate9operation',
    )

  @initialItem.GET
  def _getInitialItem(self) -> QJSValue:
    """
    Reads Qt's data member 'QJSValue QQuickStackViewPrivate::initialItem' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStackViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QJSValue QQuickStackViewPrivate::initialItem
    address = self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate11initialItem',
    )
    from ..QtQml import QJSValue
    return QJSValue._cuteInside(address, self)

  @currentItem.GET
  def _getCurrentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickStackViewPrivate::currentItem'.
    """
    #  reads the data member QQuickItem * QQuickStackViewPrivate::currentItem
    address = self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate11currentItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @removing.GET
  def _getRemoving(self) -> QSet[QQuickStackElement]:
    """
    Reads Qt's data member 'QSet<QQuickStackElement *>
    QQuickStackViewPrivate::removing' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickStackViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuickStackElement *>
    #      QQuickStackViewPrivate::removing
    address = self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate8removing',
    )
    from . import QQuickStackElement
    return QSet[QQuickStackElement]._cuteInside(address, self)

  @removed.GET
  def _getRemoved(self) -> QList[QQuickStackElement]:
    """
    Reads Qt's data member 'QList<QQuickStackElement *>
    QQuickStackViewPrivate::removed' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickStackViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickStackElement *>
    #      QQuickStackViewPrivate::removed
    address = self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate7removed',
    )
    from . import QQuickStackElement
    return QList[QQuickStackElement]._cuteInside(address, self)

  @transitioner.GET
  def _getTransitioner(self) -> Optional[QQuickItemViewTransitioner]:
    """
    Reads Qt's data member 'QQuickItemViewTransitioner *
    QQuickStackViewPrivate::transitioner'.
    """
    #  reads the data member QQuickItemViewTransitioner *
    #      QQuickStackViewPrivate::transitioner
    address = self.uglySide.call(
        'ritual_get_22QQuickStackViewPrivate12transitioner',
    )
    from ..QtQuick import QQuickItemViewTransitioner
    return QQuickItemViewTransitioner._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def findElement(
      self,
      item: Optional[QQuickItem],
  ) -> Optional[QQuickStackElement]:
    """
    Calls Qt's 'QQuickStackElement
    *QQuickStackViewPrivate::findElement(QQuickItem *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#findElement

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickStackElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStackElement *QQuickStackViewPrivate::findElement(QQuickItem
    #      *item) const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickStackViewPrivate11findElementEP10QQuickItem',
        self._addressOf(item),
    )
    from . import QQuickStackElement
    return QQuickStackElement._cuteAt(address)

  @overload(WAIT['QV4.Value'])
  def findElement(self, value: QV4.Value) -> Optional[QQuickStackElement]:
    """
    Calls Qt's 'QQuickStackElement *QQuickStackViewPrivate::findElement(const
    QV4::Value &value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#findElement

    Parameters
    ----------

    value : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    Returns
    -------

    Optional[QQuickStackElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStackElement *QQuickStackViewPrivate::findElement(const
    #      QV4::Value &value) const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickStackViewPrivate11findElementERKN3QV45ValueE',
        self._valueOf(value),
    )
    from . import QQuickStackElement
    return QQuickStackElement._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @busy.SET
  def _setBusy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackViewPrivate::busy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('busy', value, bool)
    #  writes the data member bool QQuickStackViewPrivate::busy
    self.uglySide.call('ritual_set_22QQuickStackViewPrivate4busy', value)

  @modifyingElements.SET
  def _setModifyingElements(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackViewPrivate::modifyingElements'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('modifyingElements', value, bool)
    #  writes the data member bool QQuickStackViewPrivate::modifyingElements
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate17modifyingElements', value,
    )

  @operation.SET
  def _setOperation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickStackViewPrivate::operation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('operation', value, str)
    #  writes the data member QString QQuickStackViewPrivate::operation
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate9operation', value,
    )

  @initialItem.SET
  def _setInitialItem(self, value: QJSValue) -> None:
    """
    Writes Qt's data member 'QJSValue QQuickStackViewPrivate::initialItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QJSValue
    if not isinstance(value, QJSValue):
      raise TypeException('initialItem', value, QJSValue)
    #  writes the data member QJSValue QQuickStackViewPrivate::initialItem
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate11initialItem',
        self._valueOf(value),
    )

  @currentItem.SET
  def _setCurrentItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickStackViewPrivate::currentItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('currentItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickStackViewPrivate::currentItem
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate11currentItem',
        self._addressOf(value),
    )

  @removing.SET
  def _setRemoving(self, value: QSet[QQuickStackElement]) -> None:
    """
    Writes Qt's data member 'QSet<QQuickStackElement *>
    QQuickStackViewPrivate::removing'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickStackElement
    if isinstance(value, (list, tuple)):
      value = QSet[QQuickStackElement](value)
    if not isinstance(value, QSet[QQuickStackElement]):
      raise TypeException('removing', value, QSet[QQuickStackElement])
    #  writes the data member QSet<QQuickStackElement *>
    #      QQuickStackViewPrivate::removing
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate8removing', self._valueOf(value),
    )

  @removed.SET
  def _setRemoved(self, value: QList[QQuickStackElement]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStackElement *>
    QQuickStackViewPrivate::removed'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickStackElement
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStackElement](value)
    if not isinstance(value, QList[QQuickStackElement]):
      raise TypeException('removed', value, QList[QQuickStackElement])
    #  writes the data member QList<QQuickStackElement *>
    #      QQuickStackViewPrivate::removed
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate7removed', self._valueOf(value),
    )

  @transitioner.SET
  def _setTransitioner(self, value: QQuickItemViewTransitioner) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitioner *
    QQuickStackViewPrivate::transitioner'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItemViewTransitioner
    if not isinstance(value, (QQuickItemViewTransitioner, NoneType)):
      raise TypeException(
          'transitioner', value, QQuickItemViewTransitioner, NoneType)
    #  writes the data member QQuickItemViewTransitioner *
    #      QQuickStackViewPrivate::transitioner
    self.uglySide.call(
        'ritual_set_22QQuickStackViewPrivate12transitioner',
        self._addressOf(value),
    )

  @overload(QQuickStackElement)
  @overload(NoneType)
  def setCurrentItem(self, element: Optional[QQuickStackElement]) -> None:
    """
    Calls Qt's 'void
    QQuickStackViewPrivate::setCurrentItem(QQuickStackElement *element)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#setCurrentItem

    Parameters
    ----------

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackViewPrivate::setCurrentItem(QQuickStackElement
    #      *element)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate14setCurrentItemEP18QQuickStackEl'
        'ement',
        self._addressOf(element),
    )

  @overload(bool)
  def setBusy(self, busy: bool) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::setBusy(bool busy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#setBusy

    Parameters
    ----------

    busy : bool
      Passed on as it is.
    """
    #  void QQuickStackViewPrivate::setBusy(bool busy)
    self.uglySide.call('ritual_ZN22QQuickStackViewPrivate7setBusyEb', busy)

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
    'QQuickStackViewPrivate::QQuickStackViewPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#QQuickStackViewPrivate
    """
    #  QQuickStackViewPrivate::QQuickStackViewPrivate()
    self._noteCreation(QQuickStackViewPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN22QQuickStackViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickStackView]:
    """
    Calls Qt's 'QQuickStackView *QQuickStackViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackviewprivate.html#q_func

    Returns
    -------

    Optional[QQuickStackView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStackView *QQuickStackViewPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate6q_funcEv',
    )
    return QQuickStackView._cuteAt(address)

  @overload(str)
  def warn(self, error: str) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::warn(const QString &error)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstackviewprivate.html#warn

    Parameters
    ----------

    error : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickStackViewPrivate::warn(const QString &error)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate4warnERK7QString', error,
    )

  @overload(str)
  def warnOfInterruption(self, attemptedOperation: str) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::warnOfInterruption(const QString
    &attemptedOperation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#warnOfInterruption

    Parameters
    ----------

    attemptedOperation : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickStackViewPrivate::warnOfInterruption(const QString
    #      &attemptedOperation)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate18warnOfInterruptionERK7QString',
        attemptedOperation,
    )

  @overload(QQmlEngine, QList[QQuickStackViewArg])
  @overload(NoneType, QList[QQuickStackViewArg])
  def parseElements(
      self,
      engine: Optional[QQmlEngine],
      args: QList[QQuickStackViewArg],
  ) -> QList[QQuickStackElement]:
    """
    Calls Qt's 'QList<QQuickStackElement *>
    QQuickStackViewPrivate::parseElements(QQmlEngine *engine, const
    QList<QQuickStackViewArg> &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#parseElements

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    args : QList[QQuickStackViewArg]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QQuickStackElement]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickStackElement *>
    #      QQuickStackViewPrivate::parseElements(QQmlEngine *engine, const
    #      QList<QQuickStackViewArg> &args)
    address = self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate13parseElementsEP10QQmlEngineRK5Q'
        'ListI18QQuickStackViewArgE',
        self._addressOf(engine), self._valueOf(args),
    )
    from . import QQuickStackElement
    return QList[QQuickStackElement]._cuteOwning(address)

  @overload(int, QQmlV4Function, int)
  @overload(int, QQmlV4Function, NoneType)
  @overload(int, NoneType, int)
  @overload(int, NoneType, NoneType)
  def parseElements(
      self,
      from_: int,
      args: Optional[QQmlV4Function],
      errors: Optional[int],
  ) -> QList[QQuickStackElement]:
    """
    Calls Qt's 'QList<QQuickStackElement *>
    QQuickStackViewPrivate::parseElements(int from, QQmlV4FunctionPtr args,
    QStringList *errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#parseElements

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QList[QQuickStackElement]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickStackElement *> QQuickStackViewPrivate::parseElements(int
    #      from, QQmlV4FunctionPtr args, QStringList *errors)
    address = self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate13parseElementsEiP14QQmlV4Functio'
        'nP5QListI7QStringE',
        from_, self._addressOf(args), errors,
    )
    from . import QQuickStackElement
    return QList[QQuickStackElement]._cuteOwning(address)

  @overload(WAIT['QV4.ExecutionEngine'], QList[QQuickStackElement])
  @overload(NoneType, QList[QQuickStackElement])
  def pushElements(
      self,
      v4: Optional[QV4.ExecutionEngine],
      elements: QList[QQuickStackElement],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickStackViewPrivate::pushElements(QV4::ExecutionEngine *v4, const
    QList<QQuickStackElement *> &elements)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#pushElements

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elements : QList[QQuickStackElement]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QQuickStackViewPrivate::pushElements(QV4::ExecutionEngine *v4,
    #      const QList<QQuickStackElement *> &elements)
    return self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate12pushElementsEPN3QV415ExecutionE'
        'ngineERK5QListIP18QQuickStackElementE',
        self._addressOf(v4), self._valueOf(elements),
    )

  @overload(WAIT['QV4.ExecutionEngine'], QQuickStackElement)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, QQuickStackElement)
  @overload(NoneType, NoneType)
  def pushElement(
      self,
      v4: Optional[QV4.ExecutionEngine],
      element: Optional[QQuickStackElement],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickStackViewPrivate::pushElement(QV4::ExecutionEngine
    *v4, QQuickStackElement *element)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#pushElement

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickStackViewPrivate::pushElement(QV4::ExecutionEngine *v4,
    #      QQuickStackElement *element)
    return self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate11pushElementEPN3QV415ExecutionEn'
        'gineEP18QQuickStackElement',
        self._addressOf(v4), self._addressOf(element),
    )

  @overload(WAIT['QV4.ExecutionEngine'], QQuickStackElement)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, QQuickStackElement)
  @overload(NoneType, NoneType)
  def popElements(
      self,
      v4: Optional[QV4.ExecutionEngine],
      element: Optional[QQuickStackElement],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickStackViewPrivate::popElements(QV4::ExecutionEngine
    *v4, QQuickStackElement *element)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#popElements

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickStackViewPrivate::popElements(QV4::ExecutionEngine *v4,
    #      QQuickStackElement *element)
    return self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate11popElementsEPN3QV415ExecutionEn'
        'gineEP18QQuickStackElement',
        self._addressOf(v4), self._addressOf(element),
    )

  @overload(
      WAIT['QV4.ExecutionEngine'], QQuickStackElement,
      QList[QQuickStackElement],
  )
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, QList[QQuickStackElement])
  @overload(NoneType, QQuickStackElement, QList[QQuickStackElement])
  @overload(NoneType, NoneType, QList[QQuickStackElement])
  def replaceElements(
      self,
      v4: Optional[QV4.ExecutionEngine],
      element: Optional[QQuickStackElement],
      elements: QList[QQuickStackElement],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickStackViewPrivate::replaceElements(QV4::ExecutionEngine *v4,
    QQuickStackElement *element, const QList<QQuickStackElement *>
    &elements)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#replaceElements

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elements : QList[QQuickStackElement]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QQuickStackViewPrivate::replaceElements(QV4::ExecutionEngine *v4,
    #      QQuickStackElement *element, const QList<QQuickStackElement *>
    #      &elements)
    return self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate15replaceElementsEPN3QV415Executi'
        'onEngineEP18QQuickStackElementRK5QListIS4_E',
        self._addressOf(v4), self._addressOf(element),
        self._valueOf(elements),
    )

  @overload(
      WAIT['QV4.ExecutionEngine'], QQuickItem, QQuickStackView.Operation,
      CurrentItemPolicy,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType, QQuickStackView.Operation,
      CurrentItemPolicy,
  )
  @overload(
      NoneType, QQuickItem, QQuickStackView.Operation, CurrentItemPolicy,
  )
  @overload(NoneType, NoneType, QQuickStackView.Operation, CurrentItemPolicy)
  def popToItem(
      self,
      v4: Optional[QV4.ExecutionEngine],
      item: Optional[QQuickItem],
      operation: QQuickStackView.Operation,
      currentItemPolicy: CurrentItemPolicy,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickStackViewPrivate::popToItem(QV4::ExecutionEngine *v4, QQuickItem
    *item, QQuickStackView::Operation operation, CurrentItemPolicy
    currentItemPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#popToItem

    Parameters
    ----------

    v4 : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    operation : QQuickStackView.Operation
      Passed on as its number.

    currentItemPolicy : CurrentItemPolicy
      Passed on as its number.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickStackViewPrivate::popToItem(QV4::ExecutionEngine
    #      *v4, QQuickItem *item, QQuickStackView::Operation operation,
    #      CurrentItemPolicy currentItemPolicy)
    address = self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate9popToItemEPN3QV415ExecutionEngin'
        'eEP10QQuickItemN15QQuickStackView9OperationENS_17CurrentItemPolicy'
        'E',
        self._addressOf(v4), self._addressOf(item), operation.value,
        currentItemPolicy.value,
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def ensureTransitioner(self) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::ensureTransitioner()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#ensureTransitioner
    """
    #  void QQuickStackViewPrivate::ensureTransitioner()
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate18ensureTransitionerEv',
    )

  @overload(QQuickStackTransition, QQuickStackTransition, bool)
  def startTransition(
      self,
      first: QQuickStackTransition,
      second: QQuickStackTransition,
      immediate: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::startTransition(const
    QQuickStackTransition &first, const QQuickStackTransition &second, bool
    immediate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#startTransition

    Parameters
    ----------

    first : QQuickStackTransition
      Passed on as a value: Qt reads the C++ QQuickStackTransition, which
      stays Python's own.

    second : QQuickStackTransition
      Passed on as a value: Qt reads the C++ QQuickStackTransition, which
      stays Python's own.

    immediate : bool
      Passed on as it is.
    """
    #  void QQuickStackViewPrivate::startTransition(const
    #      QQuickStackTransition &first, const QQuickStackTransition &second,
    #      bool immediate)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate15startTransitionERK21QQuickStack'
        'TransitionS2_b',
        self._valueOf(first), self._valueOf(second), immediate,
    )

  @overload(QQuickStackElement, QQuickTransition, QQuickStackView.Status)
  @overload(QQuickStackElement, NoneType, QQuickStackView.Status)
  @overload(NoneType, QQuickTransition, QQuickStackView.Status)
  @overload(NoneType, NoneType, QQuickStackView.Status)
  def completeTransition(
      self,
      element: Optional[QQuickStackElement],
      transition: Optional[QQuickTransition],
      status: QQuickStackView.Status,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickStackViewPrivate::completeTransition(QQuickStackElement *element,
    QQuickTransition *transition, QQuickStackView::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#completeTransition

    Parameters
    ----------

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    status : QQuickStackView.Status
      Passed on as its number.
    """
    #  void QQuickStackViewPrivate::completeTransition(QQuickStackElement
    #      *element, QQuickTransition *transition, QQuickStackView::Status
    #      status)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate18completeTransitionEP18QQuickSta'
        'ckElementP16QQuickTransitionN15QQuickStackView6StatusE',
        self._addressOf(element), self._addressOf(transition), status.value,
    )

  @overload(QQuickItemViewTransitionableItem)
  @overload(NoneType)
  def viewItemTransitionFinished(
      self,
      item: Optional[QQuickItemViewTransitionableItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::viewItemTransitionFinished(
    QQuickItemViewTransitionableItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html

    Parameters
    ----------

    item : Optional[QQuickItemViewTransitionableItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStackViewPrivate::viewItemTransitionFinished(
    #      QQuickItemViewTransitionableItem *item)
    ritual = (
        'ritual_ZN22QQuickStackViewPrivate26viewItemTransitionFinishedEP32Q'
        'QuickItemViewTransitionableItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickStackViewPrivate26viewItemTransitionFinishe'
          'dEP32QQuickItemViewTransitionableItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(int, int)
  def depthChange(self, newDepth: int, oldDepth: int) -> None:
    """
    Calls Qt's 'void QQuickStackViewPrivate::depthChange(int newDepth, int
    oldDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewprivate.html#depthChange

    Parameters
    ----------

    newDepth : int
      Passed on as it is.

    oldDepth : int
      Passed on as it is.
    """
    #  void QQuickStackViewPrivate::depthChange(int newDepth, int oldDepth)
    self.uglySide.call(
        'ritual_ZN22QQuickStackViewPrivate11depthChangeEii',
        newDepth, oldDepth,
    )

  @staticmethod
  def createElement(*__, **_) -> Never:
    """
    Qt's 'QQuickStackElement *QQuickStackViewPrivate::createElement(const
    QV4::Value &value, const QQmlRefPointer<QQmlContextData> &context,
    QString *error)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQuickStackViewPrivate.createElement' has no cute function yet. "
        "Qt's 'QQuickStackElement "
        "*QQuickStackViewPrivate::createElement(const QV4::Value &value, "
        "const QQmlRefPointer<QQmlContextData> &context, QString *error)': "
        "names 'QQmlRefPointer<QQmlContextData>', which has no cute class "
        "yet.")
