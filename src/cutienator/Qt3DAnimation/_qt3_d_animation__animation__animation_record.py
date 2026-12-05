"""
Qt3DAnimation::Animation::AnimationRecord binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::AnimationRecord to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnimationRecord(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::AnimationRecord: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::AnimationRecord.

  C++ hands a Qt3DAnimation::Animation::AnimationRecord around as a copy, so
  every C++ Qt3DAnimation::Animation::AnimationRecord behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::AnimationRecord yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::AnimationRecord that Python can read are
  attributes, 4 in all: 'animatorId', 'targetChanges', 'normalizedTime',
  'finalFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::AnimationRecord::~AnimationRecord()': the
    destructor: Python removes its C++
    Qt3DAnimation::Animation::AnimationRecord by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::AnimationRecord is created at the first
    use, not by 'Qt3DAnimation::Animation::AnimationRecord(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::AnimationRecord back gives
    a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::AnimationRecord.
  """

  #  The classes Qt writes inside Qt3DAnimation::Animation::AnimationRecord,
  #  each a class in here as in C++.

  class TargetChange(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DAnimation::Animation::AnimationRecord::TargetChange: a plain Python
    object standing in front of one C++
    Qt3DAnimation::Animation::AnimationRecord::TargetChange.

    C++ hands a Qt3DAnimation::Animation::AnimationRecord::TargetChange
    around as a copy, so every C++
    Qt3DAnimation::Animation::AnimationRecord::TargetChange behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    Qt3DAnimation::Animation::AnimationRecord::TargetChange yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DAnimation::Animation::AnimationRecord::TargetChange that Python can
    read are attributes, 3 in all: 'targetId', 'propertyName', 'value'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      ~TargetChange()': the destructor: Python removes its C++
      Qt3DAnimation::Animation::AnimationRecord::TargetChange by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::AnimationRecord::TargetChange is
      created at the first use, not by
      'Qt3DAnimation::Animation::AnimationRecord::TargetChange(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DAnimation::Animation::AnimationRecord::TargetChange back gives a
      copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::AnimationRecord::TargetChange.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVariant = WAIT['QVariant']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DAnimation::Animation::AnimationRecord::TargetChange'

    #  Qt's '~Qt3DAnimation::Animation::AnimationRecord::TargetChange()'.
    #  Naming it makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::AnimationRecord::TargetChange behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetChangeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::AnimationRecord::TargetChange, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    targetId = Field()
    propertyName = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @targetId.GET
    def _getTargetId(self) -> Qt3DCore.QNodeId:
      """
      Reads Qt's data member 'Qt3DCore::QNodeId
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::targetId' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DAnimation::Animation::AnimationRecord::TargetChange. It keeps this
      object alive while it is held.
      """
      #  reads the data member Qt3DCore::QNodeId
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      targetId
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge8targetId',
      )
      return Qt3DCore.QNodeId._cuteInside(address, self)

    @propertyName.GET
    def _getPropertyName(self) -> Optional[str]:
      """
      Reads Qt's data member 'const char *
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::propertyName'.
      """
      #  reads the data member const char *
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      propertyName
      chars = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge12propertyName',
      )
      return None if not chars else ctypes.string_at(chars).decode()

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DAnimation::Animation::AnimationRecord::TargetChange. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVariant
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @targetId.SET
    def _setTargetId(self, value: Qt3DCore.QNodeId) -> None:
      """
      Writes Qt's data member 'Qt3DCore::QNodeId
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::targetId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.QNodeId):
        raise TypeException('targetId', value, Qt3DCore.QNodeId)
      #  writes the data member Qt3DCore::QNodeId
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      targetId
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge8targetId',
          self._valueOf(value),
      )

    @propertyName.SET
    def _setPropertyName(self, value: str) -> None:
      """
      Writes Qt's data member 'const char *
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::propertyName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('propertyName', value, str)
      #  writes the data member const char *
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      propertyName
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge12propertyName',
          self._bytesOf(value),
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange::value
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation15AnimationRecord12TargetCha'
          'nge5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetChange:
      """
      Gives a new Qt3DAnimation::Animation::AnimationRecord::TargetChange
      made by Qt's copy constructor: a C++
      Qt3DAnimation::Animation::AnimationRecord::TargetChange of its own,
      which Python owns, holding what this one holds.
      """
      return AnimationRecord.TargetChange(self)

    def __deepcopy__(self, memo: dict) -> TargetChange:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::AnimationRecord::TargetChange whole."""
      return AnimationRecord.TargetChange(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(WAIT['Qt3DCore.QNodeId'], str, QVariant)
    @overload(WAIT['Qt3DCore.QNodeId'], NoneType, QVariant)
    def __init__(
        self,
        id: Qt3DCore.QNodeId,
        name: Optional[str],
        v: QVariant,
    ) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::AnimationRecord::TargetChange::TargetChange(
      Qt3DCore::QNodeId id, const char *name, QVariant v)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-animationrecord-targetchange.html

      Parameters
      ----------

      id : Qt3DCore.QNodeId
        Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
        Python's own.

      name : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      v : QVariant
        Passed on as a value: Qt reads the C++ QVariant, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      TargetChange(Qt3DCore::QNodeId id, const char *name, QVariant v)
      self._noteCreation(
          AnimationRecord.TargetChange, lambda: Rituals.callFrom(
              'Qt3DAnimation',
              'ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetC'
              'hangeC1EN8Qt3DCore7QNodeIdEPKc8QVariant',
              self._valueOf(id), self._bytesOf(name), self._valueOf(v),
          ))

    @overload(THIS)
    def __init__(self, other: AnimationRecord.TargetChange) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::AnimationRecord::TargetChange::TargetChange(
      const Qt3DAnimation::Animation::AnimationRecord::TargetChange &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-animationrecord-targetchange.html

      Parameters
      ----------

      other : AnimationRecord.TargetChange
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::AnimationRecord::TargetChange, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::AnimationRecord::TargetChange::
      #      TargetChange(const
      #      Qt3DAnimation::Animation::AnimationRecord::TargetChange &other)
      self._noteCreation(
          AnimationRecord.TargetChange, lambda: Rituals.callFrom(
              'Qt3DAnimation',
              'ritual_ZN13Qt3DAnimation9Animation15AnimationRecord12TargetC'
              'hangeC1ERKS2_',
              self._valueOf(other),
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

  #  Qt's 'QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>':
  #  the list of Qt3DAnimation::Animation::AnimationRecord::TargetChange,
  #  which 'QList[TargetChange]' gives. It is made here, so that there is one
  #  as soon as there can be a
  #  Qt3DAnimation::Animation::AnimationRecord::TargetChange.
  QList.createSpecialization(
      TargetChange, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__AnimationRecord__TargetChange',
      add='ritual_list_add_Qt3DAnimation__Animation__AnimationRecord__TargetChange',
      size='ritual_list_size_Qt3DAnimation__Animation__AnimationRecord__TargetChange',
      at='ritual_list_at_Qt3DAnimation__Animation__AnimationRecord__TargetChange',
      drop='ritual_list_drop_Qt3DAnimation__Animation__AnimationRecord__TargetChange',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::AnimationRecord'

  #  Qt's '~Qt3DAnimation::Animation::AnimationRecord()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::AnimationRecord behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation15AnimationRecordD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::AnimationRecord, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  animatorId = Field()
  targetChanges = Field()
  normalizedTime = Field()
  finalFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animatorId.GET
  def _getAnimatorId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::AnimationRecord::animatorId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::AnimationRecord. It keeps this object
    alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::AnimationRecord::animatorId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation15AnimationRecord10animatorId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @targetChanges.GET
  def _getTargetChanges(self) -> QList[TargetChange]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>
    Qt3DAnimation::Animation::AnimationRecord::targetChanges' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::AnimationRecord. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<TargetChange>
    #      Qt3DAnimation::Animation::AnimationRecord::targetChanges
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation15AnimationRecord13targetChang'
        'es',
    )
    return QList[Qt3DAnimation.Animation.AnimationRecord.TargetChange]._cuteInside(address, self)

  @normalizedTime.GET
  def _getNormalizedTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::Animation::AnimationRecord::normalizedTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::Animation::AnimationRecord::normalizedTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation15AnimationRecord14normalizedT'
        'ime',
    )

  @finalFrame.GET
  def _getFinalFrame(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::AnimationRecord::finalFrame'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::AnimationRecord::finalFrame
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation15AnimationRecord10finalFrame',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animatorId.SET
  def _setAnimatorId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::Animation::AnimationRecord::animatorId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('animatorId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::Animation::AnimationRecord::animatorId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation15AnimationRecord10animatorId',
        self._valueOf(value),
    )

  @targetChanges.SET
  def _setTargetChanges(self, value: QList[TargetChange]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::AnimationRecord::TargetChange>
    Qt3DAnimation::Animation::AnimationRecord::targetChanges'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.AnimationRecord.TargetChange](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.AnimationRecord.TargetChange]):
      raise TypeException(
          'targetChanges', value, QList[Qt3DAnimation.Animation.AnimationRecord.TargetChange])
    #  writes the data member QList<TargetChange>
    #      Qt3DAnimation::Animation::AnimationRecord::targetChanges
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation15AnimationRecord13targetChang'
        'es',
        self._valueOf(value),
    )

  @normalizedTime.SET
  def _setNormalizedTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::AnimationRecord::normalizedTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('normalizedTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::Animation::AnimationRecord::normalizedTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation15AnimationRecord14normalizedT'
        'ime',
        value,
    )

  @finalFrame.SET
  def _setFinalFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::AnimationRecord::finalFrame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('finalFrame', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::AnimationRecord::finalFrame
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation15AnimationRecord10finalFrame',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnimationRecord:
    """
    Gives a new Qt3DAnimation::Animation::AnimationRecord made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::AnimationRecord of its own,
    which Python owns, holding what this one holds.
    """
    return AnimationRecord(self)

  def __deepcopy__(self, memo: dict) -> AnimationRecord:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::AnimationRecord whole."""
    return AnimationRecord(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimationRecord::AnimationRecord()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationrecord.html
    """
    #  Qt3DAnimation::Animation::AnimationRecord::AnimationRecord()
    self._noteCreation(AnimationRecord, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation15AnimationRecordC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AnimationRecord) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimationRecord::AnimationRecord(const
    Qt3DAnimation::Animation::AnimationRecord &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationrecord.html

    Parameters
    ----------

    other : AnimationRecord
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::AnimationRecord, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::AnimationRecord::AnimationRecord(const
    #      Qt3DAnimation::Animation::AnimationRecord &other)
    self._noteCreation(AnimationRecord, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation15AnimationRecordC1ERKS1_',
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
