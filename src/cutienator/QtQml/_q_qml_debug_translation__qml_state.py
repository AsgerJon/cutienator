"""
QQmlDebugTranslation::QmlState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDebugTranslation::QmlState to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QmlState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDebugTranslation::QmlState: a plain Python object
  standing in front of one C++ QQmlDebugTranslation::QmlState.

  C++ hands a QQmlDebugTranslation::QmlState around as a copy, so every C++
  QQmlDebugTranslation::QmlState behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlDebugTranslation::QmlState that has a ritual and
  that Python can call so far, 1 name in all: '__rlshift__'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlDebugTranslation::QmlState that Python can read are attributes, 1 in
  all: 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &stream, QmlState &qmlState)':
    an operator between other classes, written inside this one.
  - Qt's 'QQmlDebugTranslation::QmlState::~QmlState()': the destructor:
    Python removes its C++ QQmlDebugTranslation::QmlState by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QQmlDebugTranslation::QmlState is created at the first use, not
    by 'QQmlDebugTranslation::QmlState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDebugTranslation::QmlState back gives a copy the
    ritual made for Python, in a new cute QQmlDebugTranslation::QmlState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDebugTranslation::QmlState'

  #  Qt's '~QQmlDebugTranslation::QmlState()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlDebugTranslation::QmlState behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlDebugTranslation8QmlStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDebugTranslation::QmlState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDebugTranslation::QmlState::name'.
    """
    #  reads the data member QString QQmlDebugTranslation::QmlState::name
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation8QmlState4name',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDebugTranslation::QmlState::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQmlDebugTranslation::QmlState::name
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation8QmlState4name', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QmlState:
    """
    Gives a new QQmlDebugTranslation::QmlState made by Qt's copy constructor:
    a C++ QQmlDebugTranslation::QmlState of its own, which Python owns,
    holding what this one holds.
    """
    return QmlState(self)

  def __deepcopy__(self, memo: dict) -> QmlState:
    """As '__copy__': C++ copies a QQmlDebugTranslation::QmlState whole."""
    return QmlState(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const QmlState
    &qmlState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlstate.html#operator<<

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &stream, const QmlState &qmlState)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_8QmlStateE',
        CuteMixin._addressOf(stream), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::QmlState::QmlState()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlstate.html#QmlState
    """
    #  QQmlDebugTranslation::QmlState::QmlState()
    self._noteCreation(QmlState, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation8QmlStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QmlState) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::QmlState::QmlState(const
    QQmlDebugTranslation::QmlState &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlstate.html#QmlState

    Parameters
    ----------

    other : QmlState
      Passed on as a value: Qt reads the C++ QQmlDebugTranslation::QmlState,
      which stays Python's own.
    """
    #  QQmlDebugTranslation::QmlState::QmlState(const
    #      QQmlDebugTranslation::QmlState &other)
    self._noteCreation(QmlState, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation8QmlStateC1ERKS0_',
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
