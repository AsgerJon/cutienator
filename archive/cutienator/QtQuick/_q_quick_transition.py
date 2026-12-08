"""
QQuickTransition binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktransition_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTransition to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaObject
  from ..QtQml import QQmlProperty
  from . import QQuickStateAction, QQuickTransitionInstance
  from . import QQuickTransitionManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickStateAction = WAIT['QQuickStateAction']
  QQuickTransitionManager = WAIT['QQuickTransitionManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTransition(QObject):
  """
  The cute side of Qt's QQuickTransition: a plain Python object standing in
  front of one C++ QQuickTransition.

  It is built on the cute 'QObject', as Qt's QQuickTransition is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTransition that has a ritual and that Python
  can call so far, 19 names in all: 'metaObject', 'tr', 'd_func',
  'fromState', 'setFromState', 'toState', 'setToState', 'reversible',
  'setReversible', 'enabled', 'setEnabled', 'running', 'prepare',
  'setReversed', 'fromChanged', 'toChanged', 'reversibleChanged',
  'enabledChanged', 'runningChanged'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTransition::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickTransition::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickTransitionPrivate *QQuickTransition::d_func() const':
    takes in Python what 'QQuickTransitionPrivate
    *QQuickTransition::d_func()' takes.
  - Qt's 'QQuickTransition::~QQuickTransition()': the destructor: Python
    never removes a C++ QQuickTransition.
  - Qt's 'QQmlListProperty<QQuickAbstractAnimation>
    QQuickTransition::animations()': gives a type Python has no way to take
    yet.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickTransition is created at the first use, not by
    'QQuickTransition(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTransition.
  - Qt tells when it has removed the C++ QQuickTransition. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickTransition that has no cute function yet,
    'animations', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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
    Calls Qt's 'QString QQuickTransition::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#tr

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
    #  QString QQuickTransition::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickTransition2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTransition'
  #  The signals Qt declares in QQuickTransition, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'fromChanged', 'toChanged', 'reversibleChanged', 'enabledChanged',
      'runningChanged',
  )

  #  What C++ makes a QQuickTransition of, unasked, where a QQuickTransition
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQuickTransition is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickTransition Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTransition'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickTransition::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTransition::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickTransition10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def fromState(self) -> str:
    """
    Calls Qt's 'QString QQuickTransition::fromState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#fromState

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTransition::fromState() const
    return self.uglySide.call('ritual_ZNK16QQuickTransition9fromStateEv')

  def toState(self) -> str:
    """
    Calls Qt's 'QString QQuickTransition::toState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#toState

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTransition::toState() const
    return self.uglySide.call('ritual_ZNK16QQuickTransition7toStateEv')

  def reversible(self) -> bool:
    """
    Calls Qt's 'bool QQuickTransition::reversible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#reversible
    """
    #  bool QQuickTransition::reversible() const
    return self.uglySide.call('ritual_ZNK16QQuickTransition10reversibleEv')

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickTransition::enabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#enabled
    """
    #  bool QQuickTransition::enabled() const
    return self.uglySide.call('ritual_ZNK16QQuickTransition7enabledEv')

  def running(self) -> bool:
    """
    Calls Qt's 'bool QQuickTransition::running() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#running
    """
    #  bool QQuickTransition::running() const
    return self.uglySide.call('ritual_ZNK16QQuickTransition7runningEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setFromState(self, f: str) -> None:
    """
    Calls Qt's 'void QQuickTransition::setFromState(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#setFromState

    Parameters
    ----------

    f : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTransition::setFromState(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QQuickTransition12setFromStateERK7QString', f,
    )

  @overload(str)
  def setToState(self, t: str) -> None:
    """
    Calls Qt's 'void QQuickTransition::setToState(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#setToState

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTransition::setToState(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QQuickTransition10setToStateERK7QString', t,
    )

  @overload(bool)
  def setReversible(self, r: bool) -> None:
    """
    Calls Qt's 'void QQuickTransition::setReversible(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransition.html#setReversible

    Parameters
    ----------

    r : bool
      Passed on as it is.
    """
    #  void QQuickTransition::setReversible(bool a0)
    self.uglySide.call('ritual_ZN16QQuickTransition13setReversibleEb', r)

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickTransition::setEnabled(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickTransition::setEnabled(bool enabled)
    self.uglySide.call('ritual_ZN16QQuickTransition10setEnabledEb', enabled)

  @overload(bool)
  def setReversed(self, r: bool) -> None:
    """
    Calls Qt's 'void QQuickTransition::setReversed(bool r)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#setReversed

    Parameters
    ----------

    r : bool
      Passed on as it is.
    """
    #  void QQuickTransition::setReversed(bool r)
    self.uglySide.call('ritual_ZN16QQuickTransition11setReversedEb', r)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTransition::QQuickTransition(QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransition.html#QQuickTransition

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickTransition::QQuickTransition(QObject *parent)
    self._noteCreation(QQuickTransition, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickTransitionC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuickTransitionPrivate *QQuickTransition::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuickTransitionPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QQuickTransitionPrivate *QQuickTransition::d_func()
    return self.uglySide.call('ritual_ZN16QQuickTransition6d_funcEv')

  @overload(
      QList[QQuickStateAction], QList[QQmlProperty], QQuickTransitionManager,
      QObject,
  )
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty], QQuickTransitionManager,
      NoneType,
  )
  @overload(QList[QQuickStateAction], QList[QQmlProperty], NoneType, QObject)
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty], NoneType, NoneType,
  )
  def prepare(
      self,
      actions: QList[QQuickStateAction],
      after: QList[QQmlProperty],
      end: Optional[QQuickTransitionManager],
      defaultTarget: Optional[QObject],
  ) -> Tuple[Optional[QQuickTransitionInstance], QList[QQuickStateAction], QList[QQmlProperty]]:
    """
    Calls Qt's 'QQuickTransitionInstance
    *QQuickTransition::prepare(QQuickStateOperation::ActionList &actions,
    QList<QQmlProperty> &after, QQuickTransitionManager *end, QObject
    *defaultTarget)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#prepare

    Parameters
    ----------

    actions : QList[QQuickStateAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    after : QList[QQmlProperty]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    end : Optional[QQuickTransitionManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    defaultTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[Optional[QQuickTransitionInstance], QList[QQuickStateAction], QList[QQmlProperty]]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'actions' and 'after'.
    """
    #  QQuickTransitionInstance
    #      *QQuickTransition::prepare(QQuickStateOperation::ActionList
    #      &actions, QList<QQmlProperty> &after, QQuickTransitionManager
    #      *end, QObject *defaultTarget)
    address = self.uglySide.call(
        'ritual_ZN16QQuickTransition7prepareER5QListI17QQuickStateActionERS'
        '0_I12QQmlPropertyEP23QQuickTransitionManagerP7QObject',
        self._valueOf(actions), self._valueOf(after), self._addressOf(end),
        self._addressOf(defaultTarget, 'QObject'),
    )
    from . import QQuickTransitionInstance
    given = QQuickTransitionInstance._cuteAt(address)
    return given, actions, after

  def fromChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTransition::fromChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#fromChanged
    """
    #  void QQuickTransition::fromChanged()
    self.uglySide.call('ritual_ZN16QQuickTransition11fromChangedEv')

  def toChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTransition::toChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransition.html#toChanged
    """
    #  void QQuickTransition::toChanged()
    self.uglySide.call('ritual_ZN16QQuickTransition9toChangedEv')

  def reversibleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTransition::reversibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransition.html#reversibleChanged
    """
    #  void QQuickTransition::reversibleChanged()
    self.uglySide.call('ritual_ZN16QQuickTransition17reversibleChangedEv')

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTransition::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransition.html#enabledChanged
    """
    #  void QQuickTransition::enabledChanged()
    self.uglySide.call('ritual_ZN16QQuickTransition14enabledChangedEv')

  def runningChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTransition::runningChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransition.html#runningChanged
    """
    #  void QQuickTransition::runningChanged()
    self.uglySide.call('ritual_ZN16QQuickTransition14runningChangedEv')

  @staticmethod
  def animations(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickAbstractAnimation>
    QQuickTransition::animations()': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQuickTransition.animations' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickAbstractAnimation> "
        "QQuickTransition::animations()': gives a type Python has no way to "
        "take yet.")
