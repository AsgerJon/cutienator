"""
QQuickScriptActionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickScriptActionPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDebug
  from . import QAbstractAnimationAction, QQuickScriptAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QQuickScriptActionPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickScriptActionPrivate: a plain Python object
  standing in front of one C++ QQuickScriptActionPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickScriptActionPrivate is built on Qt's QQuickAbstractAnimationPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickScriptActionPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'q_func', 'execute',
  'createAction', 'debugAction'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickScriptActionPrivate that Python
  can read are attributes, 5 in all: 'script', 'name', 'runScriptScript',
  'hasRunScriptScript', 'reversing'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickScriptAction *QQuickScriptActionPrivate::q_func()
    const': takes in Python what 'QQuickScriptAction
    *QQuickScriptActionPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickScriptActionPrivate is created at the first use, not by
    'QQuickScriptActionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickScriptActionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickScriptActionPrivate'

  #  A C++ QQuickScriptActionPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickScriptActionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickScriptActionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  script = Field()
  name = Field()
  runScriptScript = Field()
  hasRunScriptScript = Field()
  reversing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @script.GET
  def _getScript(self) -> QQmlScriptString:
    """
    Reads Qt's data member 'QQmlScriptString
    QQuickScriptActionPrivate::script' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickScriptActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlScriptString
    #      QQuickScriptActionPrivate::script
    address = self.uglySide.call(
        'ritual_get_25QQuickScriptActionPrivate6script',
    )
    from ..QtQml import QQmlScriptString
    return QQmlScriptString._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQuickScriptActionPrivate::name'.
    """
    #  reads the data member QString QQuickScriptActionPrivate::name
    return self.uglySide.call('ritual_get_25QQuickScriptActionPrivate4name')

  @runScriptScript.GET
  def _getRunScriptScript(self) -> QQmlScriptString:
    """
    Reads Qt's data member 'QQmlScriptString
    QQuickScriptActionPrivate::runScriptScript' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickScriptActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlScriptString
    #      QQuickScriptActionPrivate::runScriptScript
    address = self.uglySide.call(
        'ritual_get_25QQuickScriptActionPrivate15runScriptScript',
    )
    from ..QtQml import QQmlScriptString
    return QQmlScriptString._cuteInside(address, self)

  @hasRunScriptScript.GET
  def _getHasRunScriptScript(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickScriptActionPrivate::hasRunScriptScript'.
    """
    #  reads the data member bool
    #      QQuickScriptActionPrivate::hasRunScriptScript
    return self.uglySide.call(
        'ritual_get_25QQuickScriptActionPrivate18hasRunScriptScript',
    )

  @reversing.GET
  def _getReversing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickScriptActionPrivate::reversing'.
    """
    #  reads the data member bool QQuickScriptActionPrivate::reversing
    return self.uglySide.call(
        'ritual_get_25QQuickScriptActionPrivate9reversing',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @script.SET
  def _setScript(self, value: QQmlScriptString) -> None:
    """
    Writes Qt's data member 'QQmlScriptString
    QQuickScriptActionPrivate::script'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQml import QQmlScriptString
    if not isinstance(value, QQmlScriptString):
      raise TypeException('script', value, QQmlScriptString)
    #  writes the data member QQmlScriptString
    #      QQuickScriptActionPrivate::script
    self.uglySide.call(
        'ritual_set_25QQuickScriptActionPrivate6script',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickScriptActionPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQuickScriptActionPrivate::name
    self.uglySide.call('ritual_set_25QQuickScriptActionPrivate4name', value)

  @runScriptScript.SET
  def _setRunScriptScript(self, value: QQmlScriptString) -> None:
    """
    Writes Qt's data member 'QQmlScriptString
    QQuickScriptActionPrivate::runScriptScript'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlScriptString
    if not isinstance(value, QQmlScriptString):
      raise TypeException('runScriptScript', value, QQmlScriptString)
    #  writes the data member QQmlScriptString
    #      QQuickScriptActionPrivate::runScriptScript
    self.uglySide.call(
        'ritual_set_25QQuickScriptActionPrivate15runScriptScript',
        self._valueOf(value),
    )

  @hasRunScriptScript.SET
  def _setHasRunScriptScript(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickScriptActionPrivate::hasRunScriptScript'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasRunScriptScript', value, bool)
    #  writes the data member bool
    #      QQuickScriptActionPrivate::hasRunScriptScript
    self.uglySide.call(
        'ritual_set_25QQuickScriptActionPrivate18hasRunScriptScript', value,
    )

  @reversing.SET
  def _setReversing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickScriptActionPrivate::reversing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reversing', value, bool)
    #  writes the data member bool QQuickScriptActionPrivate::reversing
    self.uglySide.call(
        'ritual_set_25QQuickScriptActionPrivate9reversing', value,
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
    'QQuickScriptActionPrivate::QQuickScriptActionPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscriptactionprivate.html
    """
    #  QQuickScriptActionPrivate::QQuickScriptActionPrivate()
    self._noteCreation(QQuickScriptActionPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickScriptActionPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickScriptAction]:
    """
    Calls Qt's 'QQuickScriptAction *QQuickScriptActionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscriptactionprivate.html#q_func

    Returns
    -------

    Optional[QQuickScriptAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScriptAction *QQuickScriptActionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickScriptActionPrivate6q_funcEv',
    )
    from . import QQuickScriptAction
    return QQuickScriptAction._cuteAt(address)

  def execute(self) -> None:
    """
    Calls Qt's 'void QQuickScriptActionPrivate::execute()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscriptactionprivate.html#execute
    """
    #  void QQuickScriptActionPrivate::execute()
    self.uglySide.call('ritual_ZN25QQuickScriptActionPrivate7executeEv')

  def createAction(self) -> Optional[QAbstractAnimationAction]:
    """
    Calls Qt's 'QAbstractAnimationAction
    *QQuickScriptActionPrivate::createAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscriptactionprivate.html#createAction

    Returns
    -------

    Optional[QAbstractAnimationAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAnimationAction *QQuickScriptActionPrivate::createAction()
    address = self.uglySide.call(
        'ritual_ZN25QQuickScriptActionPrivate12createActionEv',
    )
    from . import QAbstractAnimationAction
    return QAbstractAnimationAction._cuteAt(address)

  @overload(QDebug, int)
  def debugAction(self, d: QDebug, indentLevel: int) -> None:
    """
    Calls Qt's 'void QQuickScriptActionPrivate::debugAction(QDebug d, int
    indentLevel) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscriptactionprivate.html#debugAction

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    indentLevel : int
      Passed on as it is.
    """
    #  void QQuickScriptActionPrivate::debugAction(QDebug d, int indentLevel)
    #      const
    self.uglySide.call(
        'ritual_ZNK25QQuickScriptActionPrivate11debugActionE6QDebugi',
        self._valueOf(d), indentLevel,
    )
