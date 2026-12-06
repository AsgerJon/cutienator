"""
QQmlPrivate::SingletonFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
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

  from ..QtCore import QObject
  from . import QJSEngine, QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSEngine = WAIT['QJSEngine']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SingletonFunctor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::SingletonFunctor: a plain Python object
  standing in front of one C++ QQmlPrivate::SingletonFunctor.

  C++ hands a QQmlPrivate::SingletonFunctor around as a copy, so every C++
  QQmlPrivate::SingletonFunctor behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlPrivate::SingletonFunctor that has a ritual and
  that Python can call so far, 1 name in all: '__call__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::SingletonFunctor that Python can read are attributes, 2 in
  all: 'm_object', 'alreadyCalled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::SingletonFunctor::~SingletonFunctor()': the
    destructor: Python removes its C++ QQmlPrivate::SingletonFunctor by it,
    and has no other use for it.
  - Qt's 'writes the data member QPointer<QObject>
    QQmlPrivate::SingletonFunctor::m_object': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::SingletonFunctor is created at the first use, not by
    'QQmlPrivate::SingletonFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::SingletonFunctor back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::SingletonFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::SingletonFunctor'

  #  Qt's '~QQmlPrivate::SingletonFunctor()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::SingletonFunctor behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate16SingletonFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::SingletonFunctor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_object = Field()
  alreadyCalled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQmlPrivate::SingletonFunctor::m_object'.
    """
    #  reads the data member QPointer<QObject>
    #      QQmlPrivate::SingletonFunctor::m_object
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate16SingletonFunctor8m_object',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @alreadyCalled.GET
  def _getAlreadyCalled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlPrivate::SingletonFunctor::alreadyCalled'.
    """
    #  reads the data member bool
    #      QQmlPrivate::SingletonFunctor::alreadyCalled
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate16SingletonFunctor13alreadyCalled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alreadyCalled.SET
  def _setAlreadyCalled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlPrivate::SingletonFunctor::alreadyCalled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('alreadyCalled', value, bool)
    #  writes the data member bool
    #      QQmlPrivate::SingletonFunctor::alreadyCalled
    self.uglySide.call(
        'ritual_set_11QQmlPrivate16SingletonFunctor13alreadyCalled', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SingletonFunctor:
    """
    Gives a new QQmlPrivate::SingletonFunctor made by Qt's copy constructor:
    a C++ QQmlPrivate::SingletonFunctor of its own, which Python owns,
    holding what this one holds.
    """
    return SingletonFunctor(self)

  def __deepcopy__(self, memo: dict) -> SingletonFunctor:
    """As '__copy__': C++ copies a QQmlPrivate::SingletonFunctor whole."""
    return SingletonFunctor(self)

  @overload(QQmlEngine, QJSEngine)
  @overload(QQmlEngine, NoneType)
  @overload(NoneType, QJSEngine)
  @overload(NoneType, NoneType)
  def __call__(
      self,
      qeng: Optional[QQmlEngine],
      a1: Optional[QJSEngine],
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlPrivate::SingletonFunctor::operator()(QQmlEngine
    *a0, QJSEngine *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletonfunctor.html#operator()

    Parameters
    ----------

    qeng : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QJSEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlPrivate::SingletonFunctor::operator()(QQmlEngine *a0,
    #      QJSEngine *a1)
    address = self.uglySide.call(
        'ritual_ZN11QQmlPrivate16SingletonFunctorclEP10QQmlEngineP9QJSEngin'
        'e',
        self._addressOf(qeng), self._addressOf(a1),
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::SingletonFunctor::SingletonFunctor()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletonfunctor.html#SingletonFunctor
    """
    #  QQmlPrivate::SingletonFunctor::SingletonFunctor()
    self._noteCreation(SingletonFunctor, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate16SingletonFunctorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SingletonFunctor) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::SingletonFunctor::SingletonFunctor(const
    QQmlPrivate::SingletonFunctor &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletonfunctor.html#SingletonFunctor

    Parameters
    ----------

    other : SingletonFunctor
      Passed on as a value: Qt reads the C++ QQmlPrivate::SingletonFunctor,
      which stays Python's own.
    """
    #  QQmlPrivate::SingletonFunctor::SingletonFunctor(const
    #      QQmlPrivate::SingletonFunctor &other)
    self._noteCreation(SingletonFunctor, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate16SingletonFunctorC1ERKS0_',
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
