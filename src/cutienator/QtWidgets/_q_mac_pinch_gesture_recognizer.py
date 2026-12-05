"""
QMacPinchGestureRecognizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmacgesturerecognizer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMacPinchGestureRecognizer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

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


class QMacPinchGestureRecognizer(QGestureRecognizer):
  """
  The cute side of Qt's QMacPinchGestureRecognizer: a plain Python object
  standing in front of one C++ QMacPinchGestureRecognizer.

  It is built on the cute 'QGestureRecognizer', as Qt's
  QMacPinchGestureRecognizer is built on Qt's QGestureRecognizer, and has
  everything that class has.

  C++ hands a QMacPinchGestureRecognizer around as a copy, so every C++
  QMacPinchGestureRecognizer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QMacPinchGestureRecognizer that has a ritual and
  that Python can call so far, 3 names in all: 'create', 'recognize',
  'reset'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMacPinchGestureRecognizer::~QMacPinchGestureRecognizer()': the
    destructor: Python removes its C++ QMacPinchGestureRecognizer by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QMacPinchGestureRecognizer is created at the first use, not by
    'QMacPinchGestureRecognizer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMacPinchGestureRecognizer back gives a copy the
    ritual made for Python, in a new cute QMacPinchGestureRecognizer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMacPinchGestureRecognizer'

  #  A C++ QMacPinchGestureRecognizer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMacPinchGestureRecognizer'

  #  Qt's '~QMacPinchGestureRecognizer()'. Naming it makes this a value
  #  class: Python owns every C++ QMacPinchGestureRecognizer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QMacPinchGestureRecognizerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMacPinchGestureRecognizer:
    """
    Gives a new QMacPinchGestureRecognizer made by Qt's copy constructor: a
    C++ QMacPinchGestureRecognizer of its own, which Python owns, holding
    what this one holds.
    """
    return QMacPinchGestureRecognizer(self)

  def __deepcopy__(self, memo: dict) -> QMacPinchGestureRecognizer:
    """As '__copy__': C++ copies a QMacPinchGestureRecognizer whole."""
    return QMacPinchGestureRecognizer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMacPinchGestureRecognizer::QMacPinchGestureRecognizer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmacpinchgesturerecognizer.html
    """
    #  QMacPinchGestureRecognizer::QMacPinchGestureRecognizer()
    self._noteCreation(QMacPinchGestureRecognizer, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QMacPinchGestureRecognizerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMacPinchGestureRecognizer) -> None:
    """
    Notes what was given, for Qt's
    'QMacPinchGestureRecognizer::QMacPinchGestureRecognizer(const
    QMacPinchGestureRecognizer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmacpinchgesturerecognizer.html

    Parameters
    ----------

    other : QMacPinchGestureRecognizer
      Passed on as a value: Qt reads the C++ QMacPinchGestureRecognizer,
      which stays Python's own.
    """
    #  QMacPinchGestureRecognizer::QMacPinchGestureRecognizer(const
    #      QMacPinchGestureRecognizer &other)
    self._noteCreation(QMacPinchGestureRecognizer, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QMacPinchGestureRecognizerC1ERKS_',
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
    Calls Qt's 'QGesture *QMacPinchGestureRecognizer::create(QObject
    *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmacpinchgesturerecognizer.html#create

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
    #  QGesture *QMacPinchGestureRecognizer::create(QObject *target)
    ritual = 'ritual_ZN26QMacPinchGestureRecognizer6createEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QMacPinchGestureRecognizer6createEP7QObject'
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
      gesture: Optional[QGesture],
      watched: Optional[QObject],
      event: Optional[QEvent],
  ) -> QGestureRecognizer.Result:
    """
    Calls Qt's 'QGestureRecognizer::Result
    QMacPinchGestureRecognizer::recognize(QGesture *gesture, QObject
    *watched, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmacpinchgesturerecognizer.html#recognize

    Parameters
    ----------

    gesture : Optional[QGesture]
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
    #  QGestureRecognizer::Result
    #      QMacPinchGestureRecognizer::recognize(QGesture *gesture, QObject
    #      *watched, QEvent *event)
    ritual = (
        'ritual_ZN26QMacPinchGestureRecognizer9recognizeEP8QGestureP7QObjec'
        'tP6QEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QMacPinchGestureRecognizer9recognizeEP8QGestureP7'
          'QObjectP6QEvent')
    return QGestureRecognizer.Result(self.uglySide.call(
        ritual,
        self._addressOf(gesture), self._addressOf(watched, 'QObject'),
        self._addressOf(event),
    ))

  @overload(QGesture)
  @overload(NoneType)
  def reset(self, gesture: Optional[QGesture]) -> None:
    """
    Calls Qt's 'void QMacPinchGestureRecognizer::reset(QGesture *gesture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmacpinchgesturerecognizer.html#reset

    Parameters
    ----------

    gesture : Optional[QGesture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMacPinchGestureRecognizer::reset(QGesture *gesture)
    ritual = 'ritual_ZN26QMacPinchGestureRecognizer5resetEP8QGesture'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QMacPinchGestureRecognizer5resetEP8QGesture'
    self.uglySide.call(ritual, self._addressOf(gesture))
