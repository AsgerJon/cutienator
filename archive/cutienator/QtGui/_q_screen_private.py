"""
QScreenPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qscreen_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QScreenPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QScreenData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QScreen

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScreenPrivate(QObjectPrivate, QScreenData):
  """
  The cute side of Qt's QScreenPrivate: a plain Python object standing in
  front of one C++ QScreenPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QScreenPrivate is built
  on Qt's QObjectPrivate, and has everything that class has. It is built on
  the cute 'QScreenData' as well, as Qt's QScreenPrivate is built on Qt's
  QScreenData too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScreenPrivate that has a ritual and that Python can
  call so far, 3 names in all: 'q_func', 'updateGeometry',
  'updatePrimaryOrientation'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QScreen *QScreenPrivate::q_func() const': takes in Python
    what 'QScreen *QScreenPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QScreenPrivate is created at the first use, not by
    'QScreenPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScreenPrivate.
  """

  #  The classes Qt writes inside QScreenPrivate, each a class in here as in
  #  C++.

  class UpdateEmitter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScreenPrivate::UpdateEmitter: a plain Python
    object standing in front of one C++ QScreenPrivate::UpdateEmitter.

    What exists
    -----------

    No function of Qt's QScreenPrivate::UpdateEmitter yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QScreenPrivate::UpdateEmitter that Python can read are attributes, 1 in
    all: 'initialState'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScreenPrivate::UpdateEmitter::~UpdateEmitter()': the destructor:
      Python never removes a C++ QScreenPrivate::UpdateEmitter.
    - Qt's 'QScreenPrivate::UpdateEmitter::UpdateEmitter(UpdateEmitter
      &&a0)': takes a type Python has no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 5 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QScreenPrivate::UpdateEmitter is created at the first use, not
      by 'QScreenPrivate::UpdateEmitter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QScreenPrivate::UpdateEmitter.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QScreen = WAIT['QScreen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScreenPrivate::UpdateEmitter'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QScreenPrivate::UpdateEmitter, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    initialState = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @initialState.GET
    def _getInitialState(self) -> QScreenData:
      """
      Reads Qt's data member 'QScreenData
      QScreenPrivate::UpdateEmitter::initialState' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QScreenPrivate::UpdateEmitter. It keeps this object alive while it is
      held.
      """
      #  reads the data member QScreenData
      #      QScreenPrivate::UpdateEmitter::initialState
      address = self.uglySide.call(
          'ritual_get_14QScreenPrivate13UpdateEmitter12initialState',
      )
      from . import QScreenData
      return QScreenData._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @initialState.SET
    def _setInitialState(self, value: QScreenData) -> None:
      """
      Writes Qt's data member 'QScreenData
      QScreenPrivate::UpdateEmitter::initialState'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QScreenData
      if not isinstance(value, QScreenData):
        raise TypeException('initialState', value, QScreenData)
      #  writes the data member QScreenData
      #      QScreenPrivate::UpdateEmitter::initialState
      self.uglySide.call(
          'ritual_set_14QScreenPrivate13UpdateEmitter12initialState',
          self._valueOf(value, 'QScreenData'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QScreen)
    @overload(NoneType)
    def __init__(self, screen: Optional[QScreen]) -> None:
      """
      Notes what was given, for Qt's
      'QScreenPrivate::UpdateEmitter::UpdateEmitter(QScreen *screen)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscreenprivate-updateemitter.html#UpdateEmitter

      Parameters
      ----------

      screen : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QScreenPrivate::UpdateEmitter::UpdateEmitter(QScreen *screen)
      self._noteCreation(
          QScreenPrivate.UpdateEmitter, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN14QScreenPrivate13UpdateEmitterC1EP7QScreen',
              self._addressOf(screen),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScreenPrivate'

  #  Qt's QScreenPrivate is built on more than one class. The part of a C++
  #  QScreenPrivate that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QScreenData': 'ritual_cast_QScreenPrivate_QScreenData',
  }

  #  A C++ QScreenPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScreenPrivate'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScreenPrivate::QScreenPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscreenprivate.html#QScreenPrivate
    """
    #  QScreenPrivate::QScreenPrivate()
    self._noteCreation(QScreenPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QScreenPrivateC1Ev',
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

  def q_func(self) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QScreenPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscreenprivate.html#q_func

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QScreenPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QScreenPrivate6q_funcEv')
    from . import QScreen
    return QScreen._cuteAt(address)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QScreenPrivate::updateGeometry()'.

    Qt's own words: https://doc.qt.io/qt-6/qscreenprivate.html#updateGeometry
    """
    #  void QScreenPrivate::updateGeometry()
    self.uglySide.call('ritual_ZN14QScreenPrivate14updateGeometryEv')

  def updatePrimaryOrientation(self) -> None:
    """
    Calls Qt's 'void QScreenPrivate::updatePrimaryOrientation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenprivate.html#updatePrimaryOrientation
    """
    #  void QScreenPrivate::updatePrimaryOrientation()
    self.uglySide.call(
        'ritual_ZN14QScreenPrivate24updatePrimaryOrientationEv',
    )
