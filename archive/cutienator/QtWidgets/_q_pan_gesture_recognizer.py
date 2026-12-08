"""
QPanGestureRecognizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qstandardgestures_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPanGestureRecognizer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from . import QGestureRecognizer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QObject
  from . import QGesture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QGesture = WAIT['QGesture']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPanGestureRecognizer(QGestureRecognizer):
  """
  The cute side of Qt's QPanGestureRecognizer: a plain Python object standing
  in front of one C++ QPanGestureRecognizer.

  It is built on the cute 'QGestureRecognizer', as Qt's QPanGestureRecognizer
  is built on Qt's QGestureRecognizer, and has everything that class has.

  C++ hands a QPanGestureRecognizer around as a copy, so every C++
  QPanGestureRecognizer behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPanGestureRecognizer that has a ritual and that
  Python can call so far, 3 names in all: 'create', 'recognize', 'reset'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QPanGestureRecognizer that Python can read are attributes, 1 in all:
  'm_pointCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPanGestureRecognizer::~QPanGestureRecognizer()': the destructor:
    Python removes its C++ QPanGestureRecognizer by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPanGestureRecognizer is created at the first use, not by
    'QPanGestureRecognizer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPanGestureRecognizer back gives a copy the ritual
    made for Python, in a new cute QPanGestureRecognizer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPanGestureRecognizer'

  #  Qt's '~QPanGestureRecognizer()'. Naming it makes this a value class:
  #  Python owns every C++ QPanGestureRecognizer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPanGestureRecognizerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPanGestureRecognizer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pointCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pointCount.GET
  def _getM_pointCount(self) -> int:
    """
    Reads Qt's data member 'int QPanGestureRecognizer::m_pointCount'.
    """
    #  reads the data member const int QPanGestureRecognizer::m_pointCount
    return self.uglySide.call(
        'ritual_get_21QPanGestureRecognizer12m_pointCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPanGestureRecognizer:
    """
    Gives a new QPanGestureRecognizer made by Qt's copy constructor: a C++
    QPanGestureRecognizer of its own, which Python owns, holding what this
    one holds.
    """
    return QPanGestureRecognizer(self)

  def __deepcopy__(self, memo: dict) -> QPanGestureRecognizer:
    """As '__copy__': C++ copies a QPanGestureRecognizer whole."""
    return QPanGestureRecognizer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, pointCount: int = 2) -> None:
    """
    Notes what was given, for Qt's
    'QPanGestureRecognizer::QPanGestureRecognizer(int pointCount)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangesturerecognizer.html#QPanGestureRecognizer

    Parameters
    ----------

    pointCount : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  QPanGestureRecognizer::QPanGestureRecognizer(int pointCount)
    self._noteCreation(QPanGestureRecognizer, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QPanGestureRecognizerC1Ei', pointCount,
    ))

  @overload(THIS)
  def __init__(self, other: QPanGestureRecognizer) -> None:
    """
    Notes what was given, for Qt's
    'QPanGestureRecognizer::QPanGestureRecognizer(const QPanGestureRecognizer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangesturerecognizer.html#QPanGestureRecognizer

    Parameters
    ----------

    other : QPanGestureRecognizer
      Passed on as a value: Qt reads the C++ QPanGestureRecognizer, which
      stays Python's own.
    """
    #  QPanGestureRecognizer::QPanGestureRecognizer(const
    #      QPanGestureRecognizer &other)
    self._noteCreation(QPanGestureRecognizer, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QPanGestureRecognizerC1ERKS_',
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

  @overload(QObject)
  @overload(NoneType)
  def create(self, target: Optional[QObject]) -> Optional[QGesture]:
    """
    Calls Qt's 'QGesture *QPanGestureRecognizer::create(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qpangesturerecognizer.html#create

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGesture *QPanGestureRecognizer::create(QObject *target)
    ritual = 'ritual_ZN21QPanGestureRecognizer6createEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QPanGestureRecognizer6createEP7QObject'
    address = self.uglySide.call(ritual, self._addressOf(target, 'QObject'))
    from . import QGesture
    return QGesture._cuteAt(address)

  @overload(QGesture, QObject, QEvent)
  @overload(QGesture, QObject, NoneType)
  @overload(QGesture, NoneType, QEvent)
  @overload(QGesture, NoneType, NoneType)
  @overload(NoneType, QObject, QEvent)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, QEvent)
  @overload(NoneType, NoneType, NoneType)
  def recognize(
      self,
      state: Optional[QGesture],
      watched: Optional[QObject],
      event: Optional[QEvent],
  ) -> QGestureRecognizer.Result:
    """
    Calls Qt's 'QGestureRecognizer::Result
    QPanGestureRecognizer::recognize(QGesture *state, QObject *watched,
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangesturerecognizer.html#recognize

    Parameters
    ----------

    state : Optional[QGesture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    watched : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QGestureRecognizer.Result
      The value standing for the combination Qt gave back.
    """
    #  QGestureRecognizer::Result QPanGestureRecognizer::recognize(QGesture
    #      *state, QObject *watched, QEvent *event)
    ritual = (
        'ritual_ZN21QPanGestureRecognizer9recognizeEP8QGestureP7QObjectP6QE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QPanGestureRecognizer9recognizeEP8QGestureP7QObje'
          'ctP6QEvent')
    return QGestureRecognizer.Result(self.uglySide.call(
        ritual,
        self._addressOf(state), self._addressOf(watched, 'QObject'),
        self._addressOf(event),
    ))

  @overload(QGesture)
  @overload(NoneType)
  def reset(self, state: Optional[QGesture]) -> None:
    """
    Calls Qt's 'void QPanGestureRecognizer::reset(QGesture *state)'.

    Qt's own words: https://doc.qt.io/qt-6/qpangesturerecognizer.html#reset

    Parameters
    ----------

    state : Optional[QGesture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPanGestureRecognizer::reset(QGesture *state)
    ritual = 'ritual_ZN21QPanGestureRecognizer5resetEP8QGesture'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QPanGestureRecognizer5resetEP8QGesture'
    self.uglySide.call(ritual, self._addressOf(state))
