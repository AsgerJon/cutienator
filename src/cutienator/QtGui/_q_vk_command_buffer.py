"""
QVkCommandBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkCommandBuffer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiCommandBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation, QRhiNativeHandles
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVkCommandBuffer(QRhiCommandBuffer):
  """
  The cute side of Qt's QVkCommandBuffer: a plain Python object standing in
  front of one C++ QVkCommandBuffer.

  It is built on the cute 'QRhiCommandBuffer', as Qt's QVkCommandBuffer is
  built on Qt's QRhiCommandBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkCommandBuffer that has a ritual and that Python
  can call so far, 6 names in all: 'destroy', 'nativeHandles', 'resetState',
  'resetPerPassState', 'resetCommands', 'resetPools'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QVkCommandBuffer
  that Python can read are attributes, 21 in all: 'cb',
  'nativeHandlesStruct', 'recordingPass', 'passUsesSecondaryCb',
  'lastGpuTime', 'currentTarget', 'currentGraphicsPipeline',
  'currentComputePipeline', 'currentPipelineGeneration',
  'currentGraphicsSrb', 'currentComputeSrb', 'currentSrbGeneration',
  'currentDescSetSlot', 'currentIndexBuffer', 'currentIndexOffset',
  'inExternal', 'hasShadingRateSet', 'hasCustomScissorSet',
  'currentViewport', 'passResTrackers', 'currentPassResTrackerIndex'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkCommandBuffer::~QVkCommandBuffer()': the destructor: Python
    never removes a C++ QVkCommandBuffer.
  - Qt's 'writes the data member VkCommandBuffer QVkCommandBuffer::cb': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkBuffer
    QVkCommandBuffer::currentIndexBuffer': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QVkCommandBuffer is created at the first use, not by
    'QVkCommandBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkCommandBuffer.
  """

  #  The enums Qt writes inside QVkCommandBuffer, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class PassType(CuteNum):
    """
    The enum 'QVkCommandBuffer::PassType' of Qt, with the 3 names Qt gives in
    it.
    """

    NoPass = Kee[int](0)
    RenderPass = Kee[int](1)
    ComputePass = Kee[int](2)

  #  The classes Qt writes inside QVkCommandBuffer, each a class in here as
  #  in C++.

  class Command(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkCommandBuffer::Command: a plain Python object
    standing in front of one C++ QVkCommandBuffer::Command.

    C++ hands a QVkCommandBuffer::Command around as a copy, so every C++
    QVkCommandBuffer::Command behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QVkCommandBuffer::Command yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkCommandBuffer::Command that Python can read are attributes, 1 in all:
    'cmd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkCommandBuffer::Command::~Command()': the destructor: Python
      removes its C++ QVkCommandBuffer::Command by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QVkCommandBuffer::Command is created at the first use, not by
      'QVkCommandBuffer::Command(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkCommandBuffer::Command back gives a copy the
      ritual made for Python, in a new cute QVkCommandBuffer::Command.
    """

    #  The enums Qt writes inside QVkCommandBuffer::Command, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Cmd(CuteNum):
      """
      The enum 'QVkCommandBuffer::Command::Cmd' of Qt, with the 30 names Qt
      gives in it.
      """

      CopyBuffer = Kee[int](0)
      CopyBufferToImage = Kee[int](1)
      CopyImage = Kee[int](2)
      CopyImageToBuffer = Kee[int](3)
      ImageBarrier = Kee[int](4)
      BufferBarrier = Kee[int](5)
      ImageAndBufferBarrier = Kee[int](6)
      BlitImage = Kee[int](7)
      BeginRenderPass = Kee[int](8)
      EndRenderPass = Kee[int](9)
      BindPipeline = Kee[int](10)
      BindDescriptorSet = Kee[int](11)
      BindVertexBuffer = Kee[int](12)
      BindIndexBuffer = Kee[int](13)
      SetViewport = Kee[int](14)
      SetScissor = Kee[int](15)
      SetBlendConstants = Kee[int](16)
      SetStencilRef = Kee[int](17)
      Draw = Kee[int](18)
      DrawIndexed = Kee[int](19)
      DrawIndirect = Kee[int](20)
      DrawIndexedIndirect = Kee[int](21)
      DebugMarkerBegin = Kee[int](22)
      DebugMarkerEnd = Kee[int](23)
      DebugMarkerInsert = Kee[int](24)
      TransitionPassResources = Kee[int](25)
      Dispatch = Kee[int](26)
      ExecuteSecondary = Kee[int](27)
      SetShadingRate = Kee[int](28)
      MemoryBarrier = Kee[int](29)

    #  The classes Qt writes inside QVkCommandBuffer::Command, each a class
    #  in here as in C++.

    class Args(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QVkCommandBuffer::Command::Args: a plain Python
      object standing in front of one C++ QVkCommandBuffer::Command::Args.

      C++ hands a QVkCommandBuffer::Command::Args around as a copy, so every
      C++ QVkCommandBuffer::Command::Args behind a cute one is Python's own:
      it is removed, by the ritual named in '__delete_ritual__', when the
      cute object goes.

      What exists
      -----------

      No function of Qt's QVkCommandBuffer::Command::Args yet. It can be made
      from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QVkCommandBuffer::Command::Args::~Args()': the destructor:
        Python removes its C++ QVkCommandBuffer::Command::Args by it, and has
        no other use for it.

      What to expect
      --------------

      - The C++ QVkCommandBuffer::Command::Args is created at the first use,
        not by 'QVkCommandBuffer::Command::Args(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QVkCommandBuffer::Command::Args back gives a copy
        the ritual made for Python, in a new cute
        QVkCommandBuffer::Command::Args.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QVkCommandBuffer::Command::Args'

      #  Qt's '~QVkCommandBuffer::Command::Args()'. Naming it makes this a
      #  value class: Python owns every C++ QVkCommandBuffer::Command::Args
      #  behind a cute one, and removes it by this ritual.
      __delete_ritual__ = 'ritual_ZN16QVkCommandBuffer7Command4ArgsD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Args:
        """
        Gives a new QVkCommandBuffer::Command::Args made by Qt's copy
        constructor: a C++ QVkCommandBuffer::Command::Args of its own, which
        Python owns, holding what this one holds.
        """
        return QVkCommandBuffer.Command.Args(self)

      def __deepcopy__(self, memo: dict) -> Args:
        """As '__copy__': C++ copies a QVkCommandBuffer::Command::Args whole."""
        return QVkCommandBuffer.Command.Args(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QVkCommandBuffer::Command::Args::Args()', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qvkcommandbuffer-command-args.html#Args
        """
        #  QVkCommandBuffer::Command::Args::Args()
        self._noteCreation(
            QVkCommandBuffer.Command.Args, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN16QVkCommandBuffer7Command4ArgsC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QVkCommandBuffer.Command.Args) -> None:
        """
        Notes what was given, for Qt's
        'QVkCommandBuffer::Command::Args::Args(const
        QVkCommandBuffer::Command::Args &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qvkcommandbuffer-command-args.html#Args

        Parameters
        ----------

        other : QVkCommandBuffer.Command.Args
          Passed on as a value: Qt reads the C++
          QVkCommandBuffer::Command::Args, which stays Python's own.
        """
        #  QVkCommandBuffer::Command::Args::Args(const
        #      QVkCommandBuffer::Command::Args &other)
        self._noteCreation(
            QVkCommandBuffer.Command.Args, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN16QVkCommandBuffer7Command4ArgsC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkCommandBuffer::Command'

    #  Qt's '~QVkCommandBuffer::Command()'. Naming it makes this a value
    #  class: Python owns every C++ QVkCommandBuffer::Command behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QVkCommandBuffer7CommandD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkCommandBuffer::Command, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    cmd = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cmd.GET
    def _getCmd(self) -> Cmd:
      """
      Reads Qt's data member 'QVkCommandBuffer::Command::Cmd
      QVkCommandBuffer::Command::cmd'.
      """
      #  reads the data member Cmd QVkCommandBuffer::Command::cmd
      return QVkCommandBuffer.Command.Cmd(self.uglySide.call(
          'ritual_get_16QVkCommandBuffer7Command3cmd',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cmd.SET
    def _setCmd(self, value: Cmd) -> None:
      """
      Writes Qt's data member 'QVkCommandBuffer::Command::Cmd
      QVkCommandBuffer::Command::cmd'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QVkCommandBuffer.Command.Cmd):
        raise TypeException('cmd', value, QVkCommandBuffer.Command.Cmd)
      #  writes the data member Cmd QVkCommandBuffer::Command::cmd
      self.uglySide.call(
          'ritual_set_16QVkCommandBuffer7Command3cmd', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Command:
      """
      Gives a new QVkCommandBuffer::Command made by Qt's copy constructor: a
      C++ QVkCommandBuffer::Command of its own, which Python owns, holding
      what this one holds.
      """
      return QVkCommandBuffer.Command(self)

    def __deepcopy__(self, memo: dict) -> Command:
      """As '__copy__': C++ copies a QVkCommandBuffer::Command whole."""
      return QVkCommandBuffer.Command(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QVkCommandBuffer::Command::Command()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkcommandbuffer-command.html#Command
      """
      #  QVkCommandBuffer::Command::Command()
      self._noteCreation(QVkCommandBuffer.Command, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QVkCommandBuffer7CommandC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVkCommandBuffer.Command) -> None:
      """
      Notes what was given, for Qt's
      'QVkCommandBuffer::Command::Command(const QVkCommandBuffer::Command
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkcommandbuffer-command.html#Command

      Parameters
      ----------

      other : QVkCommandBuffer.Command
        Passed on as a value: Qt reads the C++ QVkCommandBuffer::Command,
        which stays Python's own.
      """
      #  QVkCommandBuffer::Command::Command(const QVkCommandBuffer::Command
      #      &other)
      self._noteCreation(QVkCommandBuffer.Command, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QVkCommandBuffer7CommandC1ERKS0_',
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

  class ComputePassState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkCommandBuffer::ComputePassState: a plain Python
    object standing in front of one C++ QVkCommandBuffer::ComputePassState.

    C++ hands a QVkCommandBuffer::ComputePassState around as a copy, so every
    C++ QVkCommandBuffer::ComputePassState behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QVkCommandBuffer::ComputePassState that has a
    ritual and that Python can call so far, 1 name in all: 'reset'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkCommandBuffer::ComputePassState::~ComputePassState()': the
      destructor: Python removes its C++ QVkCommandBuffer::ComputePassState
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QVkCommandBuffer::ComputePassState is created at the first use,
      not by 'QVkCommandBuffer::ComputePassState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkCommandBuffer::ComputePassState back gives a
      copy the ritual made for Python, in a new cute
      QVkCommandBuffer::ComputePassState.
    """

    #  The classes Qt writes inside QVkCommandBuffer::ComputePassState, each
    #  a class in here as in C++.

    class AccessFlagsAndIsNew(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew: a plain Python
      object standing in front of one C++
      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew.

      C++ hands a QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew
      around as a copy, so every C++
      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew behind a cute
      one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew that Python can
      read are attributes, 2 in all: 'accessFlags', 'isNew'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        ~AccessFlagsAndIsNew()': the destructor: Python removes its C++
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew by it, and
        has no other use for it.

      What to expect
      --------------

      - The C++ QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew is
        created at the first use, not by
        'QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew back gives a
        copy the ritual made for Python, in a new cute
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew'

      #  Qt's '~QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNewD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew, each read
      #  and written by rituals of its own. A member that is a value of a
      #  class is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      accessFlags = Field()
      isNew = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @accessFlags.GET
      def _getAccessFlags(self) -> int:
        """
        Reads Qt's data member 'VkAccessFlags
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::accessFlags'.
        """
        #  reads the data member VkAccessFlags
        #      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        #      accessFlags
        return self.uglySide.call(
            'ritual_get_16QVkCommandBuffer16ComputePassState19AccessFlagsAn'
            'dIsNew11accessFlags',
        )

      @isNew.GET
      def _getIsNew(self) -> bool:
        """
        Reads Qt's data member 'bool
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew'.
        """
        #  reads the data member bool
        #      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew
        return self.uglySide.call(
            'ritual_get_16QVkCommandBuffer16ComputePassState19AccessFlagsAn'
            'dIsNew5isNew',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @accessFlags.SET
      def _setAccessFlags(self, value: int) -> None:
        """
        Writes Qt's data member 'VkAccessFlags
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::accessFlags'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('accessFlags', value, int)
        #  writes the data member VkAccessFlags
        #      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        #      accessFlags
        self.uglySide.call(
            'ritual_set_16QVkCommandBuffer16ComputePassState19AccessFlagsAn'
            'dIsNew11accessFlags',
            value,
        )

      @isNew.SET
      def _setIsNew(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('isNew', value, bool)
        #  writes the data member bool
        #      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew
        self.uglySide.call(
            'ritual_set_16QVkCommandBuffer16ComputePassState19AccessFlagsAn'
            'dIsNew5isNew',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> AccessFlagsAndIsNew:
        """
        Gives a new QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew
        made by Qt's copy constructor: a C++
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew of its own,
        which Python owns, holding what this one holds.
        """
        return QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew(self)

      def __deepcopy__(self, memo: dict) -> AccessFlagsAndIsNew:
        """As '__copy__': C++ copies a QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew whole."""
        return QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        AccessFlagsAndIsNew()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qvkcommandbuffer-computepassstate-accessflagsandisnew.html
        """
        #  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        #      AccessFlagsAndIsNew()
        self._noteCreation(
            QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlags'
                'AndIsNewC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        AccessFlagsAndIsNew(const
        QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qvkcommandbuffer-computepassstate-accessflagsandisnew.html

        Parameters
        ----------

        other : QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew
          Passed on as a value: Qt reads the C++
          QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew, which
          stays Python's own.
        """
        #  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::
        #      AccessFlagsAndIsNew(const
        #      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew
        #      &other)
        self._noteCreation(
            QVkCommandBuffer.ComputePassState.AccessFlagsAndIsNew,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlags'
                'AndIsNewC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkCommandBuffer::ComputePassState'

    #  Qt's '~QVkCommandBuffer::ComputePassState()'. Naming it makes this a
    #  value class: Python owns every C++ QVkCommandBuffer::ComputePassState
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QVkCommandBuffer16ComputePassStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ComputePassState:
      """
      Gives a new QVkCommandBuffer::ComputePassState made by Qt's copy
      constructor: a C++ QVkCommandBuffer::ComputePassState of its own, which
      Python owns, holding what this one holds.
      """
      return QVkCommandBuffer.ComputePassState(self)

    def __deepcopy__(self, memo: dict) -> ComputePassState:
      """As '__copy__': C++ copies a QVkCommandBuffer::ComputePassState whole."""
      return QVkCommandBuffer.ComputePassState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkCommandBuffer::ComputePassState::ComputePassState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkcommandbuffer-computepassstate.html
      """
      #  QVkCommandBuffer::ComputePassState::ComputePassState()
      self._noteCreation(
          QVkCommandBuffer.ComputePassState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN16QVkCommandBuffer16ComputePassStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QVkCommandBuffer.ComputePassState) -> None:
      """
      Notes what was given, for Qt's
      'QVkCommandBuffer::ComputePassState::ComputePassState(const
      QVkCommandBuffer::ComputePassState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkcommandbuffer-computepassstate.html

      Parameters
      ----------

      other : QVkCommandBuffer.ComputePassState
        Passed on as a value: Qt reads the C++
        QVkCommandBuffer::ComputePassState, which stays Python's own.
      """
      #  QVkCommandBuffer::ComputePassState::ComputePassState(const
      #      QVkCommandBuffer::ComputePassState &other)
      self._noteCreation(
          QVkCommandBuffer.ComputePassState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN16QVkCommandBuffer16ComputePassStateC1ERKS0_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QVkCommandBuffer::ComputePassState::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkcommandbuffer-computepassstate.html#reset
      """
      #  void QVkCommandBuffer::ComputePassState::reset()
      self.uglySide.call(
          'ritual_ZN16QVkCommandBuffer16ComputePassState5resetEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkCommandBuffer'

  #  What C++ makes a QVkCommandBuffer of, unasked, where a QVkCommandBuffer
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QVkCommandBuffer is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QVkCommandBuffer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkCommandBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkCommandBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cb = Field()
  nativeHandlesStruct = Field()
  recordingPass = Field()
  passUsesSecondaryCb = Field()
  lastGpuTime = Field()
  currentTarget = Field()
  currentGraphicsPipeline = Field()
  currentComputePipeline = Field()
  currentPipelineGeneration = Field()
  currentGraphicsSrb = Field()
  currentComputeSrb = Field()
  currentSrbGeneration = Field()
  currentDescSetSlot = Field()
  currentIndexBuffer = Field()
  currentIndexOffset = Field()
  inExternal = Field()
  hasShadingRateSet = Field()
  hasCustomScissorSet = Field()
  currentViewport = Field()
  passResTrackers = Field()
  currentPassResTrackerIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cb.GET
  def _getCb(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkCommandBuffer QVkCommandBuffer::cb'.
    """
    #  reads the data member VkCommandBuffer QVkCommandBuffer::cb
    return self.uglySide.call('ritual_get_16QVkCommandBuffer2cb')

  @nativeHandlesStruct.GET
  def _getNativeHandlesStruct(self) -> QRhiVulkanCommandBufferNativeHandles:
    """
    Reads Qt's data member 'QRhiVulkanCommandBufferNativeHandles
    QVkCommandBuffer::nativeHandlesStruct' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QVkCommandBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiVulkanCommandBufferNativeHandles
    #      QVkCommandBuffer::nativeHandlesStruct
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer19nativeHandlesStruct',
    )
    from . import QRhiVulkanCommandBufferNativeHandles
    return QRhiVulkanCommandBufferNativeHandles._cuteInside(address, self)

  @recordingPass.GET
  def _getRecordingPass(self) -> PassType:
    """
    Reads Qt's data member 'QVkCommandBuffer::PassType
    QVkCommandBuffer::recordingPass'.
    """
    #  reads the data member PassType QVkCommandBuffer::recordingPass
    return QVkCommandBuffer.PassType(self.uglySide.call(
        'ritual_get_16QVkCommandBuffer13recordingPass',
    ))

  @passUsesSecondaryCb.GET
  def _getPassUsesSecondaryCb(self) -> bool:
    """
    Reads Qt's data member 'bool QVkCommandBuffer::passUsesSecondaryCb'.
    """
    #  reads the data member bool QVkCommandBuffer::passUsesSecondaryCb
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer19passUsesSecondaryCb',
    )

  @lastGpuTime.GET
  def _getLastGpuTime(self) -> float:
    """
    Reads Qt's data member 'double QVkCommandBuffer::lastGpuTime'.
    """
    #  reads the data member double QVkCommandBuffer::lastGpuTime
    return self.uglySide.call('ritual_get_16QVkCommandBuffer11lastGpuTime')

  @currentTarget.GET
  def _getCurrentTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Reads Qt's data member 'QRhiRenderTarget *
    QVkCommandBuffer::currentTarget'.
    """
    #  reads the data member QRhiRenderTarget *
    #      QVkCommandBuffer::currentTarget
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer13currentTarget',
    )
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @currentGraphicsPipeline.GET
  def _getCurrentGraphicsPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QVkCommandBuffer::currentGraphicsPipeline'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QVkCommandBuffer::currentGraphicsPipeline
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer23currentGraphicsPipeline',
    )
    from . import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @currentComputePipeline.GET
  def _getCurrentComputePipeline(self) -> Optional[QRhiComputePipeline]:
    """
    Reads Qt's data member 'QRhiComputePipeline *
    QVkCommandBuffer::currentComputePipeline'.
    """
    #  reads the data member QRhiComputePipeline *
    #      QVkCommandBuffer::currentComputePipeline
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer22currentComputePipeline',
    )
    from . import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  @currentPipelineGeneration.GET
  def _getCurrentPipelineGeneration(self) -> int:
    """
    Reads Qt's data member 'uint
    QVkCommandBuffer::currentPipelineGeneration'.
    """
    #  reads the data member uint QVkCommandBuffer::currentPipelineGeneration
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer25currentPipelineGeneration',
    )

  @currentGraphicsSrb.GET
  def _getCurrentGraphicsSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QVkCommandBuffer::currentGraphicsSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QVkCommandBuffer::currentGraphicsSrb
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer18currentGraphicsSrb',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @currentComputeSrb.GET
  def _getCurrentComputeSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QVkCommandBuffer::currentComputeSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QVkCommandBuffer::currentComputeSrb
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer17currentComputeSrb',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @currentSrbGeneration.GET
  def _getCurrentSrbGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkCommandBuffer::currentSrbGeneration'.
    """
    #  reads the data member uint QVkCommandBuffer::currentSrbGeneration
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer20currentSrbGeneration',
    )

  @currentDescSetSlot.GET
  def _getCurrentDescSetSlot(self) -> int:
    """
    Reads Qt's data member 'int QVkCommandBuffer::currentDescSetSlot'.
    """
    #  reads the data member int QVkCommandBuffer::currentDescSetSlot
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer18currentDescSetSlot',
    )

  @currentIndexBuffer.GET
  def _getCurrentIndexBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkBuffer QVkCommandBuffer::currentIndexBuffer'.
    """
    #  reads the data member VkBuffer QVkCommandBuffer::currentIndexBuffer
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer18currentIndexBuffer',
    )

  @currentIndexOffset.GET
  def _getCurrentIndexOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QVkCommandBuffer::currentIndexOffset'.
    """
    #  reads the data member quint32 QVkCommandBuffer::currentIndexOffset
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer18currentIndexOffset',
    )

  @inExternal.GET
  def _getInExternal(self) -> bool:
    """
    Reads Qt's data member 'bool QVkCommandBuffer::inExternal'.
    """
    #  reads the data member bool QVkCommandBuffer::inExternal
    return self.uglySide.call('ritual_get_16QVkCommandBuffer10inExternal')

  @hasShadingRateSet.GET
  def _getHasShadingRateSet(self) -> bool:
    """
    Reads Qt's data member 'bool QVkCommandBuffer::hasShadingRateSet'.
    """
    #  reads the data member bool QVkCommandBuffer::hasShadingRateSet
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer17hasShadingRateSet',
    )

  @hasCustomScissorSet.GET
  def _getHasCustomScissorSet(self) -> bool:
    """
    Reads Qt's data member 'bool QVkCommandBuffer::hasCustomScissorSet'.
    """
    #  reads the data member bool QVkCommandBuffer::hasCustomScissorSet
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer19hasCustomScissorSet',
    )

  @currentViewport.GET
  def _getCurrentViewport(self) -> QRhiViewport:
    """
    Reads Qt's data member 'QRhiViewport QVkCommandBuffer::currentViewport'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QVkCommandBuffer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRhiViewport QVkCommandBuffer::currentViewport
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer15currentViewport',
    )
    from . import QRhiViewport
    return QRhiViewport._cuteInside(address, self)

  @passResTrackers.GET
  def _getPassResTrackers(self) -> QList[QRhiPassResourceTracker]:
    """
    Reads Qt's data member 'QVector<QRhiPassResourceTracker>
    QVkCommandBuffer::passResTrackers' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QVkCommandBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QRhiPassResourceTracker>
    #      QVkCommandBuffer::passResTrackers
    address = self.uglySide.call(
        'ritual_get_16QVkCommandBuffer15passResTrackers',
    )
    from . import QRhiPassResourceTracker
    return QList[QRhiPassResourceTracker]._cuteInside(address, self)

  @currentPassResTrackerIndex.GET
  def _getCurrentPassResTrackerIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QVkCommandBuffer::currentPassResTrackerIndex'.
    """
    #  reads the data member int QVkCommandBuffer::currentPassResTrackerIndex
    return self.uglySide.call(
        'ritual_get_16QVkCommandBuffer26currentPassResTrackerIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nativeHandlesStruct.SET
  def _setNativeHandlesStruct(
      self,
      value: QRhiVulkanCommandBufferNativeHandles,
  ) -> None:
    """
    Writes Qt's data member 'QRhiVulkanCommandBufferNativeHandles
    QVkCommandBuffer::nativeHandlesStruct'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiVulkanCommandBufferNativeHandles
    if not isinstance(value, QRhiVulkanCommandBufferNativeHandles):
      raise TypeException(
          'nativeHandlesStruct', value, QRhiVulkanCommandBufferNativeHandles)
    #  writes the data member QRhiVulkanCommandBufferNativeHandles
    #      QVkCommandBuffer::nativeHandlesStruct
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer19nativeHandlesStruct',
        self._valueOf(value),
    )

  @recordingPass.SET
  def _setRecordingPass(self, value: PassType) -> None:
    """
    Writes Qt's data member 'QVkCommandBuffer::PassType
    QVkCommandBuffer::recordingPass'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVkCommandBuffer.PassType):
      raise TypeException('recordingPass', value, QVkCommandBuffer.PassType)
    #  writes the data member PassType QVkCommandBuffer::recordingPass
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer13recordingPass', value.value,
    )

  @passUsesSecondaryCb.SET
  def _setPassUsesSecondaryCb(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkCommandBuffer::passUsesSecondaryCb'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('passUsesSecondaryCb', value, bool)
    #  writes the data member bool QVkCommandBuffer::passUsesSecondaryCb
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer19passUsesSecondaryCb', value,
    )

  @lastGpuTime.SET
  def _setLastGpuTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double QVkCommandBuffer::lastGpuTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastGpuTime', value, int, float)
    #  writes the data member double QVkCommandBuffer::lastGpuTime
    self.uglySide.call('ritual_set_16QVkCommandBuffer11lastGpuTime', value)

  @currentTarget.SET
  def _setCurrentTarget(self, value: QRhiRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiRenderTarget *
    QVkCommandBuffer::currentTarget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiRenderTarget
    if not isinstance(value, (QRhiRenderTarget, NoneType)):
      raise TypeException('currentTarget', value, QRhiRenderTarget, NoneType)
    #  writes the data member QRhiRenderTarget *
    #      QVkCommandBuffer::currentTarget
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer13currentTarget',
        self._addressOf(value),
    )

  @currentGraphicsPipeline.SET
  def _setCurrentGraphicsPipeline(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QVkCommandBuffer::currentGraphicsPipeline'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException(
          'currentGraphicsPipeline', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QVkCommandBuffer::currentGraphicsPipeline
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer23currentGraphicsPipeline',
        self._addressOf(value),
    )

  @currentComputePipeline.SET
  def _setCurrentComputePipeline(self, value: QRhiComputePipeline) -> None:
    """
    Writes Qt's data member 'QRhiComputePipeline *
    QVkCommandBuffer::currentComputePipeline'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiComputePipeline
    if not isinstance(value, (QRhiComputePipeline, NoneType)):
      raise TypeException(
          'currentComputePipeline', value, QRhiComputePipeline, NoneType)
    #  writes the data member QRhiComputePipeline *
    #      QVkCommandBuffer::currentComputePipeline
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer22currentComputePipeline',
        self._addressOf(value),
    )

  @currentPipelineGeneration.SET
  def _setCurrentPipelineGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QVkCommandBuffer::currentPipelineGeneration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPipelineGeneration', value, int)
    #  writes the data member uint
    #      QVkCommandBuffer::currentPipelineGeneration
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer25currentPipelineGeneration', value,
    )

  @currentGraphicsSrb.SET
  def _setCurrentGraphicsSrb(
      self,
      value: QRhiShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QVkCommandBuffer::currentGraphicsSrb'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentGraphicsSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QVkCommandBuffer::currentGraphicsSrb
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer18currentGraphicsSrb',
        self._addressOf(value),
    )

  @currentComputeSrb.SET
  def _setCurrentComputeSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QVkCommandBuffer::currentComputeSrb'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentComputeSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QVkCommandBuffer::currentComputeSrb
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer17currentComputeSrb',
        self._addressOf(value),
    )

  @currentSrbGeneration.SET
  def _setCurrentSrbGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkCommandBuffer::currentSrbGeneration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentSrbGeneration', value, int)
    #  writes the data member uint QVkCommandBuffer::currentSrbGeneration
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer20currentSrbGeneration', value,
    )

  @currentDescSetSlot.SET
  def _setCurrentDescSetSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkCommandBuffer::currentDescSetSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentDescSetSlot', value, int)
    #  writes the data member int QVkCommandBuffer::currentDescSetSlot
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer18currentDescSetSlot', value,
    )

  @currentIndexOffset.SET
  def _setCurrentIndexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QVkCommandBuffer::currentIndexOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndexOffset', value, int)
    #  writes the data member quint32 QVkCommandBuffer::currentIndexOffset
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer18currentIndexOffset', value,
    )

  @inExternal.SET
  def _setInExternal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkCommandBuffer::inExternal'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inExternal', value, bool)
    #  writes the data member bool QVkCommandBuffer::inExternal
    self.uglySide.call('ritual_set_16QVkCommandBuffer10inExternal', value)

  @hasShadingRateSet.SET
  def _setHasShadingRateSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkCommandBuffer::hasShadingRateSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasShadingRateSet', value, bool)
    #  writes the data member bool QVkCommandBuffer::hasShadingRateSet
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer17hasShadingRateSet', value,
    )

  @hasCustomScissorSet.SET
  def _setHasCustomScissorSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkCommandBuffer::hasCustomScissorSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasCustomScissorSet', value, bool)
    #  writes the data member bool QVkCommandBuffer::hasCustomScissorSet
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer19hasCustomScissorSet', value,
    )

  @currentViewport.SET
  def _setCurrentViewport(self, value: QRhiViewport) -> None:
    """
    Writes Qt's data member 'QRhiViewport QVkCommandBuffer::currentViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiViewport
    if not isinstance(value, QRhiViewport):
      raise TypeException('currentViewport', value, QRhiViewport)
    #  writes the data member QRhiViewport QVkCommandBuffer::currentViewport
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer15currentViewport',
        self._valueOf(value),
    )

  @passResTrackers.SET
  def _setPassResTrackers(
      self,
      value: QList[QRhiPassResourceTracker],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QRhiPassResourceTracker>
    QVkCommandBuffer::passResTrackers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiPassResourceTracker
    if isinstance(value, (list, tuple)):
      value = QList[QRhiPassResourceTracker](value)
    if not isinstance(value, QList[QRhiPassResourceTracker]):
      raise TypeException(
          'passResTrackers', value, QList[QRhiPassResourceTracker])
    #  writes the data member QVector<QRhiPassResourceTracker>
    #      QVkCommandBuffer::passResTrackers
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer15passResTrackers',
        self._valueOf(value),
    )

  @currentPassResTrackerIndex.SET
  def _setCurrentPassResTrackerIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVkCommandBuffer::currentPassResTrackerIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPassResTrackerIndex', value, int)
    #  writes the data member int
    #      QVkCommandBuffer::currentPassResTrackerIndex
    self.uglySide.call(
        'ritual_set_16QVkCommandBuffer26currentPassResTrackerIndex', value,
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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkcommandbuffer.html#QVkCommandBuffer

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QVkCommandBuffer::QVkCommandBuffer(QRhiImplementation *rhi)
    self._noteCreation(QVkCommandBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QVkCommandBufferC1EP18QRhiImplementation',
        self._addressOf(rhi),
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVkCommandBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkcommandbuffer.html#destroy
    """
    #  void QVkCommandBuffer::destroy()
    ritual = 'ritual_ZN16QVkCommandBuffer7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QVkCommandBuffer7destroyEv'
    self.uglySide.call(ritual)

  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles *QVkCommandBuffer::nativeHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkcommandbuffer.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QVkCommandBuffer::nativeHandles()
    address = self.uglySide.call(
        'ritual_ZN16QVkCommandBuffer13nativeHandlesEv',
    )
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  def resetState(self) -> None:
    """
    Calls Qt's 'void QVkCommandBuffer::resetState()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkcommandbuffer.html#resetState
    """
    #  void QVkCommandBuffer::resetState()
    self.uglySide.call('ritual_ZN16QVkCommandBuffer10resetStateEv')

  def resetPerPassState(self) -> None:
    """
    Calls Qt's 'void QVkCommandBuffer::resetPerPassState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkcommandbuffer.html#resetPerPassState
    """
    #  void QVkCommandBuffer::resetPerPassState()
    self.uglySide.call('ritual_ZN16QVkCommandBuffer17resetPerPassStateEv')

  def resetCommands(self) -> None:
    """
    Calls Qt's 'void QVkCommandBuffer::resetCommands()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkcommandbuffer.html#resetCommands
    """
    #  void QVkCommandBuffer::resetCommands()
    self.uglySide.call('ritual_ZN16QVkCommandBuffer13resetCommandsEv')

  def resetPools(self) -> None:
    """
    Calls Qt's 'void QVkCommandBuffer::resetPools()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkcommandbuffer.html#resetPools
    """
    #  void QVkCommandBuffer::resetPools()
    self.uglySide.call('ritual_ZN16QVkCommandBuffer10resetPoolsEv')
