"""
QVkBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkBuffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QVkBuffer(QRhiBuffer):
  """
  The cute side of Qt's QVkBuffer: a plain Python object standing in front of
  one C++ QVkBuffer.

  It is built on the cute 'QRhiBuffer', as Qt's QVkBuffer is built on Qt's
  QRhiBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkBuffer that has a ritual and that Python can call
  so far, 5 names in all: 'destroy', 'create', 'nativeBuffer',
  'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QVkBuffer that Python can read are attributes, 2 in all:
  'lastActiveFrameSlot', 'generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkBuffer::~QVkBuffer()': the destructor: Python never removes a
    C++ QVkBuffer.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 leans on 'QVkBuffer.

  What to expect
  --------------

  - The C++ QVkBuffer is created at the first use, not by 'QVkBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkBuffer.
  - Each name of Qt's QVkBuffer that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The classes Qt writes inside QVkBuffer, each a class in here as in C++.

  class DynamicUpdate(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkBuffer::DynamicUpdate: a plain Python object
    standing in front of one C++ QVkBuffer::DynamicUpdate.

    C++ hands a QVkBuffer::DynamicUpdate around as a copy, so every C++
    QVkBuffer::DynamicUpdate behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QVkBuffer::DynamicUpdate yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkBuffer::DynamicUpdate that Python can read are attributes, 2 in all:
    'offset', 'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkBuffer::DynamicUpdate::~DynamicUpdate()': the destructor:
      Python removes its C++ QVkBuffer::DynamicUpdate by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QVkBuffer::DynamicUpdate is created at the first use, not by
      'QVkBuffer::DynamicUpdate(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkBuffer::DynamicUpdate back gives a copy the
      ritual made for Python, in a new cute QVkBuffer::DynamicUpdate.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkBuffer::DynamicUpdate'

    #  Qt's '~QVkBuffer::DynamicUpdate()'. Naming it makes this a value
    #  class: Python owns every C++ QVkBuffer::DynamicUpdate behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QVkBuffer13DynamicUpdateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkBuffer::DynamicUpdate, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    offset = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32 QVkBuffer::DynamicUpdate::offset'.
      """
      #  reads the data member quint32 QVkBuffer::DynamicUpdate::offset
      return self.uglySide.call(
          'ritual_get_9QVkBuffer13DynamicUpdate6offset',
      )

    @data.GET
    def _getData(self) -> QRhiBufferData:
      """
      Reads Qt's data member 'QRhiBufferData QVkBuffer::DynamicUpdate::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QVkBuffer::DynamicUpdate. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRhiBufferData QVkBuffer::DynamicUpdate::data
      address = self.uglySide.call(
          'ritual_get_9QVkBuffer13DynamicUpdate4data',
      )
      from . import QRhiBufferData
      return QRhiBufferData._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QVkBuffer::DynamicUpdate::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32 QVkBuffer::DynamicUpdate::offset
      self.uglySide.call(
          'ritual_set_9QVkBuffer13DynamicUpdate6offset', value,
      )

    @data.SET
    def _setData(self, value: QRhiBufferData) -> None:
      """
      Writes Qt's data member 'QRhiBufferData
      QVkBuffer::DynamicUpdate::data'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QRhiBufferData
      if not isinstance(value, QRhiBufferData):
        raise TypeException('data', value, QRhiBufferData)
      #  writes the data member QRhiBufferData QVkBuffer::DynamicUpdate::data
      self.uglySide.call(
          'ritual_set_9QVkBuffer13DynamicUpdate4data', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DynamicUpdate:
      """
      Gives a new QVkBuffer::DynamicUpdate made by Qt's copy constructor: a
      C++ QVkBuffer::DynamicUpdate of its own, which Python owns, holding
      what this one holds.
      """
      return QVkBuffer.DynamicUpdate(self)

    def __deepcopy__(self, memo: dict) -> DynamicUpdate:
      """As '__copy__': C++ copies a QVkBuffer::DynamicUpdate whole."""
      return QVkBuffer.DynamicUpdate(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkBuffer::DynamicUpdate::DynamicUpdate()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkbuffer-dynamicupdate.html#DynamicUpdate
      """
      #  QVkBuffer::DynamicUpdate::DynamicUpdate()
      self._noteCreation(QVkBuffer.DynamicUpdate, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QVkBuffer13DynamicUpdateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVkBuffer.DynamicUpdate) -> None:
      """
      Notes what was given, for Qt's
      'QVkBuffer::DynamicUpdate::DynamicUpdate(const QVkBuffer::DynamicUpdate
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkbuffer-dynamicupdate.html#DynamicUpdate

      Parameters
      ----------

      other : QVkBuffer.DynamicUpdate
        Passed on as a value: Qt reads the C++ QVkBuffer::DynamicUpdate,
        which stays Python's own.
      """
      #  QVkBuffer::DynamicUpdate::DynamicUpdate(const
      #      QVkBuffer::DynamicUpdate &other)
      self._noteCreation(QVkBuffer.DynamicUpdate, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QVkBuffer13DynamicUpdateC1ERKS0_',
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

  class UsageState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkBuffer::UsageState: a plain Python object
    standing in front of one C++ QVkBuffer::UsageState.

    C++ hands a QVkBuffer::UsageState around as a copy, so every C++
    QVkBuffer::UsageState behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkBuffer::UsageState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkBuffer::UsageState that Python can read are attributes, 2 in all:
    'access', 'stage'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkBuffer::UsageState::~UsageState()': the destructor: Python
      removes its C++ QVkBuffer::UsageState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QVkBuffer::UsageState is created at the first use, not by
      'QVkBuffer::UsageState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkBuffer::UsageState back gives a copy the ritual
      made for Python, in a new cute QVkBuffer::UsageState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkBuffer::UsageState'

    #  Qt's '~QVkBuffer::UsageState()'. Naming it makes this a value class:
    #  Python owns every C++ QVkBuffer::UsageState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QVkBuffer10UsageStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkBuffer::UsageState, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    access = Field()
    stage = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @access.GET
    def _getAccess(self) -> int:
      """
      Reads Qt's data member 'VkAccessFlags QVkBuffer::UsageState::access'.
      """
      #  reads the data member VkAccessFlags QVkBuffer::UsageState::access
      return self.uglySide.call('ritual_get_9QVkBuffer10UsageState6access')

    @stage.GET
    def _getStage(self) -> int:
      """
      Reads Qt's data member 'VkPipelineStageFlags
      QVkBuffer::UsageState::stage'.
      """
      #  reads the data member VkPipelineStageFlags
      #      QVkBuffer::UsageState::stage
      return self.uglySide.call('ritual_get_9QVkBuffer10UsageState5stage')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @access.SET
    def _setAccess(self, value: int) -> None:
      """
      Writes Qt's data member 'VkAccessFlags QVkBuffer::UsageState::access'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('access', value, int)
      #  writes the data member VkAccessFlags QVkBuffer::UsageState::access
      self.uglySide.call('ritual_set_9QVkBuffer10UsageState6access', value)

    @stage.SET
    def _setStage(self, value: int) -> None:
      """
      Writes Qt's data member 'VkPipelineStageFlags
      QVkBuffer::UsageState::stage'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stage', value, int)
      #  writes the data member VkPipelineStageFlags
      #      QVkBuffer::UsageState::stage
      self.uglySide.call('ritual_set_9QVkBuffer10UsageState5stage', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UsageState:
      """
      Gives a new QVkBuffer::UsageState made by Qt's copy constructor: a C++
      QVkBuffer::UsageState of its own, which Python owns, holding what this
      one holds.
      """
      return QVkBuffer.UsageState(self)

    def __deepcopy__(self, memo: dict) -> UsageState:
      """As '__copy__': C++ copies a QVkBuffer::UsageState whole."""
      return QVkBuffer.UsageState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QVkBuffer::UsageState::UsageState()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkbuffer-usagestate.html#UsageState
      """
      #  QVkBuffer::UsageState::UsageState()
      self._noteCreation(QVkBuffer.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QVkBuffer10UsageStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVkBuffer.UsageState) -> None:
      """
      Notes what was given, for Qt's 'QVkBuffer::UsageState::UsageState(const
      QVkBuffer::UsageState &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkbuffer-usagestate.html#UsageState

      Parameters
      ----------

      other : QVkBuffer.UsageState
        Passed on as a value: Qt reads the C++ QVkBuffer::UsageState, which
        stays Python's own.
      """
      #  QVkBuffer::UsageState::UsageState(const QVkBuffer::UsageState
      #      &other)
      self._noteCreation(QVkBuffer.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QVkBuffer10UsageStateC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkBuffer'

  #  A C++ QVkBuffer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkBuffer, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  lastActiveFrameSlot = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QVkBuffer::lastActiveFrameSlot'.
    """
    #  reads the data member int QVkBuffer::lastActiveFrameSlot
    return self.uglySide.call('ritual_get_9QVkBuffer19lastActiveFrameSlot')

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkBuffer::generation'.
    """
    #  reads the data member uint QVkBuffer::generation
    return self.uglySide.call('ritual_get_9QVkBuffer10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkBuffer::lastActiveFrameSlot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QVkBuffer::lastActiveFrameSlot
    self.uglySide.call('ritual_set_9QVkBuffer19lastActiveFrameSlot', value)

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkBuffer::generation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QVkBuffer::generation
    self.uglySide.call('ritual_set_9QVkBuffer10generation', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QVkBuffer::QVkBuffer(QRhiImplementation *rhi, Type type, UsageFlags
    usage, quint32 size)': leans on
    'QVkBuffer::endFullDynamicBufferUpdateForCurrentFrame()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QVkBuffer.__init__' has no cute function yet. Qt's "
        "'QVkBuffer::QVkBuffer(QRhiImplementation *rhi, Type type, "
        "UsageFlags usage, quint32 size)': leans on "
        "'QVkBuffer::endFullDynamicBufferUpdateForCurrentFrame()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVkBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkbuffer.html#destroy
    """
    #  void QVkBuffer::destroy()
    ritual = 'ritual_ZN9QVkBuffer7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QVkBuffer7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVkBuffer::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkbuffer.html#create
    """
    #  bool QVkBuffer::create()
    return self.uglySide.call('ritual_ZN9QVkBuffer6createEv')

  def nativeBuffer(self) -> QRhiBuffer.NativeBuffer:
    """
    Calls Qt's 'QRhiBuffer::NativeBuffer QVkBuffer::nativeBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkbuffer.html#nativeBuffer

    Returns
    -------

    QRhiBuffer.NativeBuffer
      A new cute QRhiBuffer::NativeBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiBuffer::NativeBuffer QVkBuffer::nativeBuffer()
    address = self.uglySide.call('ritual_ZN9QVkBuffer12nativeBufferEv')
    return QRhiBuffer.NativeBuffer._cuteOwning(address)

  def beginFullDynamicBufferUpdateForCurrentFrame(self) -> Optional[int]:
    """
    Calls Qt's 'char
    *QVkBuffer::beginFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkbuffer.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QVkBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
    return self.uglySide.call(
        'ritual_ZN9QVkBuffer43beginFullDynamicBufferUpdateForCurrentFrameEv',
    )

  def endFullDynamicBufferUpdateForCurrentFrame(self) -> None:
    """
    Calls Qt's 'void QVkBuffer::endFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkbuffer.html
    """
    #  void QVkBuffer::endFullDynamicBufferUpdateForCurrentFrame()
    self.uglySide.call(
        'ritual_ZN9QVkBuffer41endFullDynamicBufferUpdateForCurrentFrameEv',
    )
