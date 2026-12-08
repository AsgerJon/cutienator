"""
QSequentialAnimationGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsequentialanimationgroup_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSequentialAnimationGroupPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QAnimationGroupPrivate, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractAnimation, QSequentialAnimationGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimation = WAIT['QAbstractAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSequentialAnimationGroupPrivate(QAnimationGroupPrivate):
  """
  The cute side of Qt's QSequentialAnimationGroupPrivate: a plain Python
  object standing in front of one C++ QSequentialAnimationGroupPrivate.

  It is built on the cute 'QAnimationGroupPrivate', as Qt's
  QSequentialAnimationGroupPrivate is built on Qt's QAnimationGroupPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSequentialAnimationGroupPrivate that has a ritual
  and that Python can call so far, 12 names in all: 'q_func',
  'animationActualTotalDuration', 'setCurrentAnimation',
  'activateCurrentAnimation', 'animationInsertedAt', 'animationRemoved',
  'atEnd', '_qt_property_currentAnimation_offset', 'restart',
  'rewindForwards', 'advanceForwards', '_q_uncontrolledAnimationFinished'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSequentialAnimationGroupPrivate that Python can read are attributes, 3 in
  all: 'currentAnimationIndex', 'actualDuration', 'lastLoop'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSequentialAnimationGroup
    *QSequentialAnimationGroupPrivate::q_func() const': takes in Python what
    'QSequentialAnimationGroup *QSequentialAnimationGroupPrivate::q_func()'
    takes.
  - Qt's 'AnimationIndex
    QSequentialAnimationGroupPrivate::indexForCurrentTime() const': gives a
    type Python has no way to take yet.

  What to expect
  --------------

  - The C++ QSequentialAnimationGroupPrivate is created at the first use, not
    by 'QSequentialAnimationGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSequentialAnimationGroupPrivate.
  - Each name of Qt's QSequentialAnimationGroupPrivate that has no cute
    function yet, 'indexForCurrentTime', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSequentialAnimationGroupPrivate, each a
  #  class in here as in C++.

  class AnimationIndex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSequentialAnimationGroupPrivate::AnimationIndex: a
    plain Python object standing in front of one C++
    QSequentialAnimationGroupPrivate::AnimationIndex.

    What exists
    -----------

    No function of Qt's QSequentialAnimationGroupPrivate::AnimationIndex yet.
    It can be made from Python, in 1 way; see '__init__'. The data members of
    Qt's QSequentialAnimationGroupPrivate::AnimationIndex that Python can
    read are attributes, 2 in all: 'index', 'timeOffset'; see the section
    'NAMESPACE'.

    What to expect
    --------------

    - The C++ QSequentialAnimationGroupPrivate::AnimationIndex is created at
      the first use, not by
      'QSequentialAnimationGroupPrivate::AnimationIndex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QSequentialAnimationGroupPrivate::AnimationIndex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSequentialAnimationGroupPrivate::AnimationIndex'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSequentialAnimationGroupPrivate::AnimationIndex, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    index = Field()
    timeOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QSequentialAnimationGroupPrivate::AnimationIndex::index'.
      """
      #  reads the data member int
      #      QSequentialAnimationGroupPrivate::AnimationIndex::index
      return self.uglySide.call(
          'ritual_get_32QSequentialAnimationGroupPrivate14AnimationIndex5in'
          'dex',
      )

    @timeOffset.GET
    def _getTimeOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset'.
      """
      #  reads the data member int
      #      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset
      return self.uglySide.call(
          'ritual_get_32QSequentialAnimationGroupPrivate14AnimationIndex10t'
          'imeOffset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSequentialAnimationGroupPrivate::AnimationIndex::index'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QSequentialAnimationGroupPrivate::AnimationIndex::index
      self.uglySide.call(
          'ritual_set_32QSequentialAnimationGroupPrivate14AnimationIndex5in'
          'dex',
          value,
      )

    @timeOffset.SET
    def _setTimeOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeOffset', value, int)
      #  writes the data member int
      #      QSequentialAnimationGroupPrivate::AnimationIndex::timeOffset
      self.uglySide.call(
          'ritual_set_32QSequentialAnimationGroupPrivate14AnimationIndex10t'
          'imeOffset',
          value,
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

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSequentialAnimationGroupPrivate::AnimationIndex::AnimationIndex()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsequentialanimationgroupprivate-animationindex.html
      """
      #  QSequentialAnimationGroupPrivate::AnimationIndex::AnimationIndex()
      self._noteCreation(
          QSequentialAnimationGroupPrivate.AnimationIndex,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN32QSequentialAnimationGroupPrivate14AnimationIndexC'
              '1Ev',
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

  @staticmethod
  def _qt_property_currentAnimation_offset() -> int:
    """
    Calls Qt's 'size_t
    QSequentialAnimationGroupPrivate::_qt_property_currentAnimation_offset(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html
    """
    #  size_t QSequentialAnimationGroupPrivate::
    #      _qt_property_currentAnimation_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN32QSequentialAnimationGroupPrivate36_qt_property_currentA'
        'nimation_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSequentialAnimationGroupPrivate'

  #  A C++ QSequentialAnimationGroupPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSequentialAnimationGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSequentialAnimationGroupPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  currentAnimationIndex = Field()
  actualDuration = Field()
  lastLoop = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentAnimationIndex.GET
  def _getCurrentAnimationIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QSequentialAnimationGroupPrivate::currentAnimationIndex'.
    """
    #  reads the data member int
    #      QSequentialAnimationGroupPrivate::currentAnimationIndex
    return self.uglySide.call(
        'ritual_get_32QSequentialAnimationGroupPrivate21currentAnimationInd'
        'ex',
    )

  @actualDuration.GET
  def _getActualDuration(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QSequentialAnimationGroupPrivate::actualDuration' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSequentialAnimationGroupPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      QSequentialAnimationGroupPrivate::actualDuration
    address = self.uglySide.call(
        'ritual_get_32QSequentialAnimationGroupPrivate14actualDuration',
    )
    return QList[int]._cuteInside(address, self)

  @lastLoop.GET
  def _getLastLoop(self) -> int:
    """
    Reads Qt's data member 'int QSequentialAnimationGroupPrivate::lastLoop'.
    """
    #  reads the data member int QSequentialAnimationGroupPrivate::lastLoop
    return self.uglySide.call(
        'ritual_get_32QSequentialAnimationGroupPrivate8lastLoop',
    )

  @overload(int)
  def animationActualTotalDuration(self, index: int) -> int:
    """
    Calls Qt's 'int
    QSequentialAnimationGroupPrivate::animationActualTotalDuration(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QSequentialAnimationGroupPrivate::animationActualTotalDuration(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK32QSequentialAnimationGroupPrivate28animationActualTotal'
        'DurationEi',
        index,
    )

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QSequentialAnimationGroupPrivate::atEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html#atEnd
    """
    #  bool QSequentialAnimationGroupPrivate::atEnd() const
    return self.uglySide.call(
        'ritual_ZNK32QSequentialAnimationGroupPrivate5atEndEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentAnimationIndex.SET
  def _setCurrentAnimationIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSequentialAnimationGroupPrivate::currentAnimationIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentAnimationIndex', value, int)
    #  writes the data member int
    #      QSequentialAnimationGroupPrivate::currentAnimationIndex
    self.uglySide.call(
        'ritual_set_32QSequentialAnimationGroupPrivate21currentAnimationInd'
        'ex',
        value,
    )

  @actualDuration.SET
  def _setActualDuration(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QSequentialAnimationGroupPrivate::actualDuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('actualDuration', value, QList[int])
    #  writes the data member QList<int>
    #      QSequentialAnimationGroupPrivate::actualDuration
    self.uglySide.call(
        'ritual_set_32QSequentialAnimationGroupPrivate14actualDuration',
        self._valueOf(value),
    )

  @lastLoop.SET
  def _setLastLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSequentialAnimationGroupPrivate::lastLoop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastLoop', value, int)
    #  writes the data member int QSequentialAnimationGroupPrivate::lastLoop
    self.uglySide.call(
        'ritual_set_32QSequentialAnimationGroupPrivate8lastLoop', value,
    )

  @overload(int)
  @overload(int, bool)
  def setCurrentAnimation(
      self,
      index: int,
      intermediate: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSequentialAnimationGroupPrivate::setCurrentAnimation(int index, bool
    intermediate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    intermediate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSequentialAnimationGroupPrivate::setCurrentAnimation(int index,
    #      bool intermediate)
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate19setCurrentAnimationEi'
        'b',
        index, intermediate,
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
    'QSequentialAnimationGroupPrivate::QSequentialAnimationGroupPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html
    """
    #  QSequentialAnimationGroupPrivate::QSequentialAnimationGroupPrivate()
    self._noteCreation(
        QSequentialAnimationGroupPrivate, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN32QSequentialAnimationGroupPrivateC1Ev',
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

  def q_func(self) -> Optional[QSequentialAnimationGroup]:
    """
    Calls Qt's 'QSequentialAnimationGroup
    *QSequentialAnimationGroupPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html#q_func

    Returns
    -------

    Optional[QSequentialAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSequentialAnimationGroup *QSequentialAnimationGroupPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate6q_funcEv',
    )
    from . import QSequentialAnimationGroup
    return QSequentialAnimationGroup._cuteAt(address)

  @overload()
  @overload(bool)
  def activateCurrentAnimation(self, intermediate: bool = False) -> None:
    """
    Calls Qt's 'void
    QSequentialAnimationGroupPrivate::activateCurrentAnimation(bool
    intermediate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    intermediate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSequentialAnimationGroupPrivate::activateCurrentAnimation(bool
    #      intermediate)
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate24activateCurrentAnimat'
        'ionEb',
        intermediate,
    )

  @overload(int)
  def animationInsertedAt(self, index: int) -> None:
    """
    Calls Qt's 'void
    QSequentialAnimationGroupPrivate::animationInsertedAt(qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QSequentialAnimationGroupPrivate::animationInsertedAt(qsizetype
    #      index)
    ritual = (
        'ritual_ZN32QSequentialAnimationGroupPrivate19animationInsertedAtEx')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSequentialAnimationGroupPrivate19animationInsert'
          'edAtEx')
    self.uglySide.call(ritual, index)

  @overload(int, QAbstractAnimation)
  @overload(int, NoneType)
  def animationRemoved(
      self,
      index: int,
      anim: Optional[QAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void
    QSequentialAnimationGroupPrivate::animationRemoved(qsizetype index,
    QAbstractAnimation *anim)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    anim : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSequentialAnimationGroupPrivate::animationRemoved(qsizetype
    #      index, QAbstractAnimation *anim)
    ritual = (
        'ritual_ZN32QSequentialAnimationGroupPrivate16animationRemovedExP18'
        'QAbstractAnimation')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSequentialAnimationGroupPrivate16animationRemove'
          'dExP18QAbstractAnimation')
    self.uglySide.call(ritual, index, self._addressOf(anim))

  def restart(self) -> None:
    """
    Calls Qt's 'void QSequentialAnimationGroupPrivate::restart()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html#restart
    """
    #  void QSequentialAnimationGroupPrivate::restart()
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate7restartEv',
    )

  @overload(AnimationIndex)
  def rewindForwards(self, newAnimationIndex: AnimationIndex) -> None:
    """
    Calls Qt's 'void QSequentialAnimationGroupPrivate::rewindForwards(const
    AnimationIndex &newAnimationIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    newAnimationIndex : AnimationIndex
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSequentialAnimationGroupPrivate::rewindForwards(const
    #      AnimationIndex &newAnimationIndex)
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate14rewindForwardsERKNS_1'
        '4AnimationIndexE',
        self._addressOf(newAnimationIndex),
    )

  @overload(AnimationIndex)
  def advanceForwards(self, newAnimationIndex: AnimationIndex) -> None:
    """
    Calls Qt's 'void QSequentialAnimationGroupPrivate::advanceForwards(const
    AnimationIndex &newAnimationIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html

    Parameters
    ----------

    newAnimationIndex : AnimationIndex
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSequentialAnimationGroupPrivate::advanceForwards(const
    #      AnimationIndex &newAnimationIndex)
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate15advanceForwardsERKNS_'
        '14AnimationIndexE',
        self._addressOf(newAnimationIndex),
    )

  def _q_uncontrolledAnimationFinished(self) -> None:
    """
    Calls Qt's 'void
    QSequentialAnimationGroupPrivate::_q_uncontrolledAnimationFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialanimationgroupprivate.html
    """
    #  void QSequentialAnimationGroupPrivate::
    #      _q_uncontrolledAnimationFinished()
    self.uglySide.call(
        'ritual_ZN32QSequentialAnimationGroupPrivate32_q_uncontrolledAnimat'
        'ionFinishedEv',
    )

  @staticmethod
  def indexForCurrentTime(*__, **_) -> Never:
    """
    Qt's 'AnimationIndex
    QSequentialAnimationGroupPrivate::indexForCurrentTime() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSequentialAnimationGroupPrivate.indexForCurrentTime' has no cute "
        "function yet. Qt's 'AnimationIndex "
        "QSequentialAnimationGroupPrivate::indexForCurrentTime() const': "
        "gives a type Python has no way to take yet.")
