"""
QQmlPrivate::SingletonInstanceFunctor binding of the Qt C++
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


class SingletonInstanceFunctor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::SingletonInstanceFunctor: a plain Python
  object standing in front of one C++ QQmlPrivate::SingletonInstanceFunctor.

  C++ hands a QQmlPrivate::SingletonInstanceFunctor around as a copy, so
  every C++ QQmlPrivate::SingletonInstanceFunctor behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPrivate::SingletonInstanceFunctor that has a
  ritual and that Python can call so far, 1 name in all: '__call__'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::SingletonInstanceFunctor that Python can read are attributes,
  2 in all: 'm_object', 'm_engine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::SingletonInstanceFunctor::~SingletonInstanceFunctor()': the
    destructor: Python removes its C++ QQmlPrivate::SingletonInstanceFunctor
    by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QObject>
    QQmlPrivate::SingletonInstanceFunctor::m_object': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::SingletonInstanceFunctor is created at the first
    use, not by 'QQmlPrivate::SingletonInstanceFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::SingletonInstanceFunctor back gives a
    copy the ritual made for Python, in a new cute
    QQmlPrivate::SingletonInstanceFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::SingletonInstanceFunctor'

  #  Qt's '~QQmlPrivate::SingletonInstanceFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlPrivate::SingletonInstanceFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate24SingletonInstanceFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::SingletonInstanceFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_object = Field()
  m_engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQmlPrivate::SingletonInstanceFunctor::m_object'.
    """
    #  reads the data member QPointer<QObject>
    #      QQmlPrivate::SingletonInstanceFunctor::m_object
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24SingletonInstanceFunctor8m_object',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_engine.GET
  def _getM_engine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine *
    QQmlPrivate::SingletonInstanceFunctor::m_engine'.
    """
    #  reads the data member QQmlEngine *
    #      QQmlPrivate::SingletonInstanceFunctor::m_engine
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24SingletonInstanceFunctor8m_engine',
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine *
    QQmlPrivate::SingletonInstanceFunctor::m_engine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('m_engine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine *
    #      QQmlPrivate::SingletonInstanceFunctor::m_engine
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24SingletonInstanceFunctor8m_engine',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SingletonInstanceFunctor:
    """
    Gives a new QQmlPrivate::SingletonInstanceFunctor made by Qt's copy
    constructor: a C++ QQmlPrivate::SingletonInstanceFunctor of its own,
    which Python owns, holding what this one holds.
    """
    return SingletonInstanceFunctor(self)

  def __deepcopy__(self, memo: dict) -> SingletonInstanceFunctor:
    """As '__copy__': C++ copies a QQmlPrivate::SingletonInstanceFunctor whole."""
    return SingletonInstanceFunctor(self)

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
    Calls Qt's 'QObject
    *QQmlPrivate::SingletonInstanceFunctor::operator()(QQmlEngine *a0,
    QJSEngine *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletoninstancefunctor.html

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
    #  QObject *QQmlPrivate::SingletonInstanceFunctor::operator()(QQmlEngine
    #      *a0, QJSEngine *a1)
    address = self.uglySide.call(
        'ritual_ZN11QQmlPrivate24SingletonInstanceFunctorclEP10QQmlEngineP9'
        'QJSEngine',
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
    'QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletoninstancefunctor.html
    """
    #  QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor()
    self._noteCreation(SingletonInstanceFunctor, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24SingletonInstanceFunctorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SingletonInstanceFunctor) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor(const
    QQmlPrivate::SingletonInstanceFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-singletoninstancefunctor.html

    Parameters
    ----------

    other : SingletonInstanceFunctor
      Passed on as a value: Qt reads the C++
      QQmlPrivate::SingletonInstanceFunctor, which stays Python's own.
    """
    #  QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor(const
    #      QQmlPrivate::SingletonInstanceFunctor &other)
    self._noteCreation(SingletonInstanceFunctor, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24SingletonInstanceFunctorC1ERKS0_',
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
