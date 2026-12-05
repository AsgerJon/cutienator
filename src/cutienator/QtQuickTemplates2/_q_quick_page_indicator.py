"""
QQuickPageIndicator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpageindicator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPageIndicator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtGui import QAccessible
from ..QtQuick import QQuickItem
from . import QQuickControl

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QTouchEvent
  from ..QtQml import QQmlComponent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponent = WAIT['QQmlComponent']
  QTouchEvent = WAIT['QTouchEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPageIndicator(QQuickControl):
  """
  The cute side of Qt's QQuickPageIndicator: a plain Python object standing
  in front of one C++ QQuickPageIndicator.

  It is built on the cute 'QQuickControl', as Qt's QQuickPageIndicator is
  built on Qt's QQuickControl, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPageIndicator that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject', 'tr', 'count',
  'setCount', 'currentIndex', 'setCurrentIndex', 'isInteractive',
  'setInteractive', 'delegate', 'setDelegate', 'countChanged',
  'currentIndexChanged', 'interactiveChanged', 'delegateChanged',
  'contentItemChange', 'touchEvent', 'accessibleRole', 'd_func'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPageIndicator::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickPageIndicator::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickPageIndicator::~QQuickPageIndicator()': the destructor:
    Python never removes a C++ QQuickPageIndicator.
  - Qt's 'const QQuickPageIndicatorPrivate *QQuickPageIndicator::d_func()
    const': takes in Python what 'QQuickPageIndicatorPrivate
    *QQuickPageIndicator::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 27 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickPageIndicator is created at the first use, not by
    'QQuickPageIndicator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPageIndicator.
  - Qt tells when it has removed the C++ QQuickPageIndicator. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickPageIndicator::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpageindicator.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickPageIndicator::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN19QQuickPageIndicator2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPageIndicator'
  #  The signals Qt declares in QQuickPageIndicator, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'countChanged', 'currentIndexChanged', 'interactiveChanged',
      'delegateChanged',
  )

  #  A C++ QQuickPageIndicator Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPageIndicator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPageIndicator::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPageIndicator::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickPageIndicator10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QQuickPageIndicator::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpageindicator.html#count
    """
    #  int QQuickPageIndicator::count() const
    return self.uglySide.call('ritual_ZNK19QQuickPageIndicator5countEv')

  def currentIndex(self) -> int:
    """
    Calls Qt's 'int QQuickPageIndicator::currentIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#currentIndex
    """
    #  int QQuickPageIndicator::currentIndex() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickPageIndicator12currentIndexEv',
    )

  def isInteractive(self) -> bool:
    """
    Calls Qt's 'bool QQuickPageIndicator::isInteractive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#isInteractive
    """
    #  bool QQuickPageIndicator::isInteractive() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickPageIndicator13isInteractiveEv',
    )

  def delegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQuickPageIndicator::delegate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpageindicator.html#delegate

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQuickPageIndicator::delegate() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickPageIndicator8delegateEv',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  def accessibleRole(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role QQuickPageIndicator::accessibleRole()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#accessibleRole

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role QQuickPageIndicator::accessibleRole() const
    ritual = 'ritual_ZNK19QQuickPageIndicator14accessibleRoleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QQuickPageIndicator14accessibleRoleEv'
    return QAccessible.Role(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setCount(self, count: int) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::setCount(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpageindicator.html#setCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QQuickPageIndicator::setCount(int count)
    self.uglySide.call('ritual_ZN19QQuickPageIndicator8setCountEi', count)

  @overload(int)
  def setCurrentIndex(self, index: int) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::setCurrentIndex(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#setCurrentIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQuickPageIndicator::setCurrentIndex(int index)
    self.uglySide.call(
        'ritual_ZN19QQuickPageIndicator15setCurrentIndexEi', index,
    )

  @overload(bool)
  def setInteractive(self, interactive: bool) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::setInteractive(bool interactive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#setInteractive

    Parameters
    ----------

    interactive : bool
      Passed on as it is.
    """
    #  void QQuickPageIndicator::setInteractive(bool interactive)
    self.uglySide.call(
        'ritual_ZN19QQuickPageIndicator14setInteractiveEb', interactive,
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setDelegate(self, delegate: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::setDelegate(QQmlComponent
    *delegate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#setDelegate

    Parameters
    ----------

    delegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPageIndicator::setDelegate(QQmlComponent *delegate)
    self.uglySide.call(
        'ritual_ZN19QQuickPageIndicator11setDelegateEP13QQmlComponent',
        self._addressOf(delegate),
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPageIndicator::QQuickPageIndicator(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#QQuickPageIndicator

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPageIndicator::QQuickPageIndicator(QQuickItem *parent)
    self._noteCreation(QQuickPageIndicator, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN19QQuickPageIndicatorC1EP10QQuickItem',
        self._addressOf(parent),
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

  def countChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::countChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#countChanged
    """
    #  void QQuickPageIndicator::countChanged()
    self.uglySide.call('ritual_ZN19QQuickPageIndicator12countChangedEv')

  def currentIndexChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::currentIndexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#currentIndexChanged
    """
    #  void QQuickPageIndicator::currentIndexChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickPageIndicator19currentIndexChangedEv',
    )

  def interactiveChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::interactiveChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#interactiveChanged
    """
    #  void QQuickPageIndicator::interactiveChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickPageIndicator18interactiveChangedEv',
    )

  def delegateChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::delegateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#delegateChanged
    """
    #  void QQuickPageIndicator::delegateChanged()
    self.uglySide.call('ritual_ZN19QQuickPageIndicator15delegateChangedEv')

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def contentItemChange(
      self,
      newItem: Optional[QQuickItem],
      oldItem: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::contentItemChange(QQuickItem
    *newItem, QQuickItem *oldItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#contentItemChange

    Parameters
    ----------

    newItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPageIndicator::contentItemChange(QQuickItem *newItem,
    #      QQuickItem *oldItem)
    ritual = (
        'ritual_ZN19QQuickPageIndicator17contentItemChangeEP10QQuickItemS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickPageIndicator17contentItemChangeEP10QQuickI'
          'temS1_')
    self.uglySide.call(
        ritual, self._addressOf(newItem), self._addressOf(oldItem),
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def touchEvent(self, event: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void QQuickPageIndicator::touchEvent(QTouchEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpageindicator.html#touchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPageIndicator::touchEvent(QTouchEvent *event)
    ritual = 'ritual_ZN19QQuickPageIndicator10touchEventEP11QTouchEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickPageIndicator10touchEventEP11QTouchEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuickPageIndicatorPrivate *QQuickPageIndicator::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpageindicator.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuickPageIndicatorPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QQuickPageIndicatorPrivate *QQuickPageIndicator::d_func()
    return self.uglySide.call('ritual_ZN19QQuickPageIndicator6d_funcEv')
