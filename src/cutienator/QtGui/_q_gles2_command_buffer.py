"""
QGles2CommandBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2CommandBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QRhiCommandBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QImage, QRhiBufferData, QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QImage = WAIT['QImage']
  QRhiBufferData = WAIT['QRhiBufferData']
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2CommandBuffer(QRhiCommandBuffer):
  """
  The cute side of Qt's QGles2CommandBuffer: a plain Python object standing
  in front of one C++ QGles2CommandBuffer.

  It is built on the cute 'QRhiCommandBuffer', as Qt's QGles2CommandBuffer is
  built on Qt's QRhiCommandBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2CommandBuffer that has a ritual and that
  Python can call so far, 7 names in all: 'destroy', 'retainData',
  'retainBufferData', 'retainImage', 'resetCommands', 'resetState',
  'resetCachedState'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QGles2CommandBuffer that Python can read are
  attributes, 11 in all: 'currentPassResTrackerIndex', 'recordingPass',
  'passNeedsResourceTracking', 'lastGpuTime', 'currentTarget',
  'currentGraphicsPipeline', 'currentComputePipeline',
  'currentPipelineGeneration', 'currentGraphicsSrb', 'currentComputeSrb',
  'currentSrbGeneration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2CommandBuffer::~QGles2CommandBuffer()': the destructor:
    Python never removes a C++ QGles2CommandBuffer.

  What to expect
  --------------

  - The C++ QGles2CommandBuffer is created at the first use, not by
    'QGles2CommandBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2CommandBuffer.
  """

  #  The enums Qt writes inside QGles2CommandBuffer, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class PassType(CuteNum):
    """
    The enum 'QGles2CommandBuffer::PassType' of Qt, with the 3 names Qt gives
    in it.
    """

    NoPass = Kee[int](0)
    RenderPass = Kee[int](1)
    ComputePass = Kee[int](2)

  #  The classes Qt writes inside QGles2CommandBuffer, each a class in here
  #  as in C++.

  class Command(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGles2CommandBuffer::Command: a plain Python object
    standing in front of one C++ QGles2CommandBuffer::Command.

    C++ hands a QGles2CommandBuffer::Command around as a copy, so every C++
    QGles2CommandBuffer::Command behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QGles2CommandBuffer::Command yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QGles2CommandBuffer::Command that Python can read are attributes, 1 in
    all: 'cmd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2CommandBuffer::Command::~Command()': the destructor: Python
      removes its C++ QGles2CommandBuffer::Command by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QGles2CommandBuffer::Command is created at the first use, not
      by 'QGles2CommandBuffer::Command(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2CommandBuffer::Command back gives a copy the
      ritual made for Python, in a new cute QGles2CommandBuffer::Command.
    """

    #  The enums Qt writes inside QGles2CommandBuffer::Command, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class Cmd(CuteNum):
      """
      The enum 'QGles2CommandBuffer::Command::Cmd' of Qt, with the 32 names
      Qt gives in it.
      """

      BeginFrame = Kee[int](0)
      EndFrame = Kee[int](1)
      ResetFrame = Kee[int](2)
      Viewport = Kee[int](3)
      Scissor = Kee[int](4)
      BlendConstants = Kee[int](5)
      StencilRef = Kee[int](6)
      BindVertexBuffer = Kee[int](7)
      BindIndexBuffer = Kee[int](8)
      Draw = Kee[int](9)
      DrawIndexed = Kee[int](10)
      DrawIndirect = Kee[int](11)
      DrawIndexedIndirect = Kee[int](12)
      BindGraphicsPipeline = Kee[int](13)
      BindShaderResources = Kee[int](14)
      BindFramebuffer = Kee[int](15)
      Clear = Kee[int](16)
      BufferSubData = Kee[int](17)
      GetBufferSubData = Kee[int](18)
      CopyTex = Kee[int](19)
      ReadPixels = Kee[int](20)
      SubImage = Kee[int](21)
      CompressedImage = Kee[int](22)
      CompressedSubImage = Kee[int](23)
      BlitFromRenderbuffer = Kee[int](24)
      BlitFromTexture = Kee[int](25)
      GenMip = Kee[int](26)
      BindComputePipeline = Kee[int](27)
      Dispatch = Kee[int](28)
      BarriersForPass = Kee[int](29)
      Barrier = Kee[int](30)
      InvalidateFramebuffer = Kee[int](31)

    #  The classes Qt writes inside QGles2CommandBuffer::Command, each a
    #  class in here as in C++.

    class Args(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QGles2CommandBuffer::Command::Args: a plain
      Python object standing in front of one C++
      QGles2CommandBuffer::Command::Args.

      C++ hands a QGles2CommandBuffer::Command::Args around as a copy, so
      every C++ QGles2CommandBuffer::Command::Args behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QGles2CommandBuffer::Command::Args yet. It can be
      made from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QGles2CommandBuffer::Command::Args::~Args()': the destructor:
        Python removes its C++ QGles2CommandBuffer::Command::Args by it, and
        has no other use for it.

      What to expect
      --------------

      - The C++ QGles2CommandBuffer::Command::Args is created at the first
        use, not by 'QGles2CommandBuffer::Command::Args(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QGles2CommandBuffer::Command::Args back gives a
        copy the ritual made for Python, in a new cute
        QGles2CommandBuffer::Command::Args.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QGles2CommandBuffer::Command::Args'

      #  Qt's '~QGles2CommandBuffer::Command::Args()'. Naming it makes this a
      #  value class: Python owns every C++
      #  QGles2CommandBuffer::Command::Args behind a cute one, and removes it
      #  by this ritual.
      __delete_ritual__ = 'ritual_ZN19QGles2CommandBuffer7Command4ArgsD1Ev'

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
        Gives a new QGles2CommandBuffer::Command::Args made by Qt's copy
        constructor: a C++ QGles2CommandBuffer::Command::Args of its own,
        which Python owns, holding what this one holds.
        """
        return QGles2CommandBuffer.Command.Args(self)

      def __deepcopy__(self, memo: dict) -> Args:
        """As '__copy__': C++ copies a QGles2CommandBuffer::Command::Args whole."""
        return QGles2CommandBuffer.Command.Args(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::Command::Args::Args()', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-command-args.html#Args
        """
        #  QGles2CommandBuffer::Command::Args::Args()
        self._noteCreation(
            QGles2CommandBuffer.Command.Args, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN19QGles2CommandBuffer7Command4ArgsC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QGles2CommandBuffer.Command.Args) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::Command::Args::Args(const
        QGles2CommandBuffer::Command::Args &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-command-args.html#Args

        Parameters
        ----------

        other : QGles2CommandBuffer.Command.Args
          Passed on as a value: Qt reads the C++
          QGles2CommandBuffer::Command::Args, which stays Python's own.
        """
        #  QGles2CommandBuffer::Command::Args::Args(const
        #      QGles2CommandBuffer::Command::Args &other)
        self._noteCreation(
            QGles2CommandBuffer.Command.Args, lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer7Command4ArgsC1ERKS1_',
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
    __qt_class__ = 'QGles2CommandBuffer::Command'

    #  Qt's '~QGles2CommandBuffer::Command()'. Naming it makes this a value
    #  class: Python owns every C++ QGles2CommandBuffer::Command behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QGles2CommandBuffer7CommandD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGles2CommandBuffer::Command, each read and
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
      Reads Qt's data member 'QGles2CommandBuffer::Command::Cmd
      QGles2CommandBuffer::Command::cmd'.
      """
      #  reads the data member Cmd QGles2CommandBuffer::Command::cmd
      return QGles2CommandBuffer.Command.Cmd(self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer7Command3cmd',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cmd.SET
    def _setCmd(self, value: Cmd) -> None:
      """
      Writes Qt's data member 'QGles2CommandBuffer::Command::Cmd
      QGles2CommandBuffer::Command::cmd'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QGles2CommandBuffer.Command.Cmd):
        raise TypeException('cmd', value, QGles2CommandBuffer.Command.Cmd)
      #  writes the data member Cmd QGles2CommandBuffer::Command::cmd
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer7Command3cmd', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Command:
      """
      Gives a new QGles2CommandBuffer::Command made by Qt's copy constructor:
      a C++ QGles2CommandBuffer::Command of its own, which Python owns,
      holding what this one holds.
      """
      return QGles2CommandBuffer.Command(self)

    def __deepcopy__(self, memo: dict) -> Command:
      """As '__copy__': C++ copies a QGles2CommandBuffer::Command whole."""
      return QGles2CommandBuffer.Command(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::Command::Command()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-command.html#Command
      """
      #  QGles2CommandBuffer::Command::Command()
      self._noteCreation(
          QGles2CommandBuffer.Command, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN19QGles2CommandBuffer7CommandC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGles2CommandBuffer.Command) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::Command::Command(const
      QGles2CommandBuffer::Command &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-command.html#Command

      Parameters
      ----------

      other : QGles2CommandBuffer.Command
        Passed on as a value: Qt reads the C++ QGles2CommandBuffer::Command,
        which stays Python's own.
      """
      #  QGles2CommandBuffer::Command::Command(const
      #      QGles2CommandBuffer::Command &other)
      self._noteCreation(
          QGles2CommandBuffer.Command, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN19QGles2CommandBuffer7CommandC1ERKS0_',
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
    The cute side of Qt's QGles2CommandBuffer::ComputePassState: a plain
    Python object standing in front of one C++
    QGles2CommandBuffer::ComputePassState.

    C++ hands a QGles2CommandBuffer::ComputePassState around as a copy, so
    every C++ QGles2CommandBuffer::ComputePassState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QGles2CommandBuffer::ComputePassState that has a
    ritual and that Python can call so far, 1 name in all: 'reset'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2CommandBuffer::ComputePassState::~ComputePassState()': the
      destructor: Python removes its C++
      QGles2CommandBuffer::ComputePassState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QGles2CommandBuffer::ComputePassState is created at the first
      use, not by 'QGles2CommandBuffer::ComputePassState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2CommandBuffer::ComputePassState back gives a
      copy the ritual made for Python, in a new cute
      QGles2CommandBuffer::ComputePassState.
    """

    #  The enums Qt writes inside QGles2CommandBuffer::ComputePassState, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Access(CuteNum):
      """
      The enum 'QGles2CommandBuffer::ComputePassState::Access' of Qt, with
      the 2 names Qt gives in it.
      """

      Read = Kee[int](1)
      Write = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGles2CommandBuffer::ComputePassState'

    #  Qt's '~QGles2CommandBuffer::ComputePassState()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QGles2CommandBuffer::ComputePassState behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QGles2CommandBuffer16ComputePassStateD1Ev')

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
      Gives a new QGles2CommandBuffer::ComputePassState made by Qt's copy
      constructor: a C++ QGles2CommandBuffer::ComputePassState of its own,
      which Python owns, holding what this one holds.
      """
      return QGles2CommandBuffer.ComputePassState(self)

    def __deepcopy__(self, memo: dict) -> ComputePassState:
      """As '__copy__': C++ copies a QGles2CommandBuffer::ComputePassState whole."""
      return QGles2CommandBuffer.ComputePassState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::ComputePassState::ComputePassState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-computepassstate.html
      """
      #  QGles2CommandBuffer::ComputePassState::ComputePassState()
      self._noteCreation(
          QGles2CommandBuffer.ComputePassState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer16ComputePassStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGles2CommandBuffer.ComputePassState) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::ComputePassState::ComputePassState(const
      QGles2CommandBuffer::ComputePassState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-computepassstate.html

      Parameters
      ----------

      other : QGles2CommandBuffer.ComputePassState
        Passed on as a value: Qt reads the C++
        QGles2CommandBuffer::ComputePassState, which stays Python's own.
      """
      #  QGles2CommandBuffer::ComputePassState::ComputePassState(const
      #      QGles2CommandBuffer::ComputePassState &other)
      self._noteCreation(
          QGles2CommandBuffer.ComputePassState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer16ComputePassStateC1ERKS0_',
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
      Calls Qt's 'void QGles2CommandBuffer::ComputePassState::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-computepassstate.html#reset
      """
      #  void QGles2CommandBuffer::ComputePassState::reset()
      self.uglySide.call(
          'ritual_ZN19QGles2CommandBuffer16ComputePassState5resetEv',
      )

  class GraphicsPassState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGles2CommandBuffer::GraphicsPassState: a plain
    Python object standing in front of one C++
    QGles2CommandBuffer::GraphicsPassState.

    C++ hands a QGles2CommandBuffer::GraphicsPassState around as a copy, so
    every C++ QGles2CommandBuffer::GraphicsPassState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QGles2CommandBuffer::GraphicsPassState that has a
    ritual and that Python can call so far, 1 name in all: 'reset'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGles2CommandBuffer::GraphicsPassState that Python can read are
    attributes, 18 in all: 'valid', 'scissor', 'cullFace', 'cullMode',
    'frontFace', 'depthTest', 'depthWrite', 'depthClamp', 'depthFunc',
    'stencilTest', 'stencilReadMask', 'stencilWriteMask', 'polyOffsetFill',
    'polyOffsetFactor', 'polyOffsetUnits', 'lineWidth', 'cpCount',
    'polygonMode'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2CommandBuffer::GraphicsPassState::~GraphicsPassState()':
      the destructor: Python removes its C++
      QGles2CommandBuffer::GraphicsPassState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QGles2CommandBuffer::GraphicsPassState is created at the first
      use, not by 'QGles2CommandBuffer::GraphicsPassState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2CommandBuffer::GraphicsPassState back gives a
      copy the ritual made for Python, in a new cute
      QGles2CommandBuffer::GraphicsPassState.
    """

    #  The classes Qt writes inside QGles2CommandBuffer::GraphicsPassState,
    #  each a class in here as in C++.

    class Blend(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QGles2CommandBuffer::GraphicsPassState::Blend: a
      plain Python object standing in front of one C++
      QGles2CommandBuffer::GraphicsPassState::Blend.

      C++ hands a QGles2CommandBuffer::GraphicsPassState::Blend around as a
      copy, so every C++ QGles2CommandBuffer::GraphicsPassState::Blend behind
      a cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QGles2CommandBuffer::GraphicsPassState::Blend yet.
      It can be made from Python, in 2 ways; see '__init__'. The data members
      of Qt's QGles2CommandBuffer::GraphicsPassState::Blend that Python can
      read are attributes, 6 in all: 'srcColor', 'dstColor', 'srcAlpha',
      'dstAlpha', 'opColor', 'opAlpha'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QGles2CommandBuffer::GraphicsPassState::Blend::~Blend()': the
        destructor: Python removes its C++
        QGles2CommandBuffer::GraphicsPassState::Blend by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QGles2CommandBuffer::GraphicsPassState::Blend is created at
        the first use, not by
        'QGles2CommandBuffer::GraphicsPassState::Blend(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QGles2CommandBuffer::GraphicsPassState::Blend
        back gives a copy the ritual made for Python, in a new cute
        QGles2CommandBuffer::GraphicsPassState::Blend.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QGles2CommandBuffer::GraphicsPassState::Blend'

      #  Qt's '~QGles2CommandBuffer::GraphicsPassState::Blend()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QGles2CommandBuffer::GraphicsPassState::Blend behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QGles2CommandBuffer::GraphicsPassState::Blend, each read and written
      #  by rituals of its own. A member that is a value of a class is read
      #  in place: what reading it gives stands for the member itself, so a
      #  change made through it changes this object, as in C++. One that
      #  cannot be changed has no function writing it, and writing it is
      #  refused.
      srcColor = Field()
      dstColor = Field()
      srcAlpha = Field()
      dstAlpha = Field()
      opColor = Field()
      opAlpha = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @srcColor.GET
      def _getSrcColor(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::srcColor'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::srcColor
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8srcC'
            'olor',
        )

      @dstColor.GET
      def _getDstColor(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::dstColor'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::dstColor
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8dstC'
            'olor',
        )

      @srcAlpha.GET
      def _getSrcAlpha(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8srcA'
            'lpha',
        )

      @dstAlpha.GET
      def _getDstAlpha(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8dstA'
            'lpha',
        )

      @opColor.GET
      def _getOpColor(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::opColor'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::opColor
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend7opCo'
            'lor',
        )

      @opAlpha.GET
      def _getOpAlpha(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend7opAl'
            'pha',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @srcColor.SET
      def _setSrcColor(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::srcColor'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('srcColor', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::srcColor
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8srcC'
            'olor',
            value,
        )

      @dstColor.SET
      def _setDstColor(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::dstColor'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('dstColor', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::dstColor
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8dstC'
            'olor',
            value,
        )

      @srcAlpha.SET
      def _setSrcAlpha(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('srcAlpha', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8srcA'
            'lpha',
            value,
        )

      @dstAlpha.SET
      def _setDstAlpha(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('dstAlpha', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8dstA'
            'lpha',
            value,
        )

      @opColor.SET
      def _setOpColor(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::opColor'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('opColor', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::opColor
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend7opCo'
            'lor',
            value,
        )

      @opAlpha.SET
      def _setOpAlpha(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('opAlpha', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend7opAl'
            'pha',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Blend:
        """
        Gives a new QGles2CommandBuffer::GraphicsPassState::Blend made by
        Qt's copy constructor: a C++
        QGles2CommandBuffer::GraphicsPassState::Blend of its own, which
        Python owns, holding what this one holds.
        """
        return QGles2CommandBuffer.GraphicsPassState.Blend(self)

      def __deepcopy__(self, memo: dict) -> Blend:
        """As '__copy__': C++ copies a QGles2CommandBuffer::GraphicsPassState::Blend whole."""
        return QGles2CommandBuffer.GraphicsPassState.Blend(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::Blend::Blend()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-blend.html
        """
        #  QGles2CommandBuffer::GraphicsPassState::Blend::Blend()
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.Blend,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendC1E'
                'v',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QGles2CommandBuffer.GraphicsPassState.Blend,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::Blend::Blend(const
        QGles2CommandBuffer::GraphicsPassState::Blend &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-blend.html

        Parameters
        ----------

        other : QGles2CommandBuffer.GraphicsPassState.Blend
          Passed on as a value: Qt reads the C++
          QGles2CommandBuffer::GraphicsPassState::Blend, which stays Python's
          own.
        """
        #  QGles2CommandBuffer::GraphicsPassState::Blend::Blend(const
        #      QGles2CommandBuffer::GraphicsPassState::Blend &other)
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.Blend,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendC1E'
                'RKS1_',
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

    class ColorMask(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QGles2CommandBuffer::GraphicsPassState::ColorMask: a plain Python
      object standing in front of one C++
      QGles2CommandBuffer::GraphicsPassState::ColorMask.

      C++ hands a QGles2CommandBuffer::GraphicsPassState::ColorMask around as
      a copy, so every C++ QGles2CommandBuffer::GraphicsPassState::ColorMask
      behind a cute one is Python's own: it is removed, by the ritual named
      in '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QGles2CommandBuffer::GraphicsPassState::ColorMask
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QGles2CommandBuffer::GraphicsPassState::ColorMask that
      Python can read are attributes, 4 in all: 'r', 'g', 'b', 'a'; see the
      section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QGles2CommandBuffer::GraphicsPassState::ColorMask::~ColorMask()':
        the destructor: Python removes its C++
        QGles2CommandBuffer::GraphicsPassState::ColorMask by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QGles2CommandBuffer::GraphicsPassState::ColorMask is created
        at the first use, not by
        'QGles2CommandBuffer::GraphicsPassState::ColorMask(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QGles2CommandBuffer::GraphicsPassState::ColorMask
        back gives a copy the ritual made for Python, in a new cute
        QGles2CommandBuffer::GraphicsPassState::ColorMask.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QGles2CommandBuffer::GraphicsPassState::ColorMask'

      #  Qt's '~QGles2CommandBuffer::GraphicsPassState::ColorMask()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QGles2CommandBuffer::GraphicsPassState::ColorMask behind a cute one,
      #  and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMaskD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QGles2CommandBuffer::GraphicsPassState::ColorMask, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      r = Field()
      g = Field()
      b = Field()
      a = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @r.GET
      def _getR(self) -> bool:
        """
        Reads Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::r'.
        """
        #  reads the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::r
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'r',
        )

      @g.GET
      def _getG(self) -> bool:
        """
        Reads Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::g'.
        """
        #  reads the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::g
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'g',
        )

      @b.GET
      def _getB(self) -> bool:
        """
        Reads Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::b'.
        """
        #  reads the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::b
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'b',
        )

      @a.GET
      def _getA(self) -> bool:
        """
        Reads Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::a'.
        """
        #  reads the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::a
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'a',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @r.SET
      def _setR(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::r'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('r', value, bool)
        #  writes the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::r
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'r',
            value,
        )

      @g.SET
      def _setG(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::g'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('g', value, bool)
        #  writes the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::g
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'g',
            value,
        )

      @b.SET
      def _setB(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::b'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('b', value, bool)
        #  writes the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::b
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'b',
            value,
        )

      @a.SET
      def _setA(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QGles2CommandBuffer::GraphicsPassState::ColorMask::a'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('a', value, bool)
        #  writes the data member bool
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask::a
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1'
            'a',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> ColorMask:
        """
        Gives a new QGles2CommandBuffer::GraphicsPassState::ColorMask made by
        Qt's copy constructor: a C++
        QGles2CommandBuffer::GraphicsPassState::ColorMask of its own, which
        Python owns, holding what this one holds.
        """
        return QGles2CommandBuffer.GraphicsPassState.ColorMask(self)

      def __deepcopy__(self, memo: dict) -> ColorMask:
        """As '__copy__': C++ copies a QGles2CommandBuffer::GraphicsPassState::ColorMask whole."""
        return QGles2CommandBuffer.GraphicsPassState.ColorMask(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-colormask.html
        """
        #  QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask()
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.ColorMask,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMas'
                'kC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QGles2CommandBuffer.GraphicsPassState.ColorMask,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask(const
        QGles2CommandBuffer::GraphicsPassState::ColorMask &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-colormask.html

        Parameters
        ----------

        other : QGles2CommandBuffer.GraphicsPassState.ColorMask
          Passed on as a value: Qt reads the C++
          QGles2CommandBuffer::GraphicsPassState::ColorMask, which stays
          Python's own.
        """
        #  QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask(const
        #      QGles2CommandBuffer::GraphicsPassState::ColorMask &other)
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.ColorMask,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMas'
                'kC1ERKS1_',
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

    class StencilFace(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QGles2CommandBuffer::GraphicsPassState::StencilFace: a plain Python
      object standing in front of one C++
      QGles2CommandBuffer::GraphicsPassState::StencilFace.

      C++ hands a QGles2CommandBuffer::GraphicsPassState::StencilFace around
      as a copy, so every C++
      QGles2CommandBuffer::GraphicsPassState::StencilFace behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QGles2CommandBuffer::GraphicsPassState::StencilFace
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QGles2CommandBuffer::GraphicsPassState::StencilFace
      that Python can read are attributes, 4 in all: 'func', 'failOp',
      'zfailOp', 'zpassOp'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QGles2CommandBuffer::GraphicsPassState::StencilFace::~StencilFace(
        )': the destructor: Python removes its C++
        QGles2CommandBuffer::GraphicsPassState::StencilFace by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QGles2CommandBuffer::GraphicsPassState::StencilFace is
        created at the first use, not by
        'QGles2CommandBuffer::GraphicsPassState::StencilFace(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QGles2CommandBuffer::GraphicsPassState::StencilFace back gives a copy
        the ritual made for Python, in a new cute
        QGles2CommandBuffer::GraphicsPassState::StencilFace.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QGles2CommandBuffer::GraphicsPassState::StencilFace'

      #  Qt's '~QGles2CommandBuffer::GraphicsPassState::StencilFace()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QGles2CommandBuffer::GraphicsPassState::StencilFace behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN19QGles2CommandBuffer17GraphicsPassState11StencilFaceD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QGles2CommandBuffer::GraphicsPassState::StencilFace, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      func = Field()
      failOp = Field()
      zfailOp = Field()
      zpassOp = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @func.GET
      def _getFunc(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::func'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::func
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce4func',
        )

      @failOp.GET
      def _getFailOp(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce6failOp',
        )

      @zfailOp.GET
      def _getZfailOp(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce7zfailOp',
        )

      @zpassOp.GET
      def _getZpassOp(self) -> int:
        """
        Reads Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp'.
        """
        #  reads the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp
        return self.uglySide.call(
            'ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce7zpassOp',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @func.SET
      def _setFunc(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::func'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('func', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::func
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce4func',
            value,
        )

      @failOp.SET
      def _setFailOp(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('failOp', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce6failOp',
            value,
        )

      @zfailOp.SET
      def _setZfailOp(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('zfailOp', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce7zfailOp',
            value,
        )

      @zpassOp.SET
      def _setZpassOp(self, value: int) -> None:
        """
        Writes Qt's data member 'GLenum
        QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('zpassOp', value, int)
        #  writes the data member GLenum
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp
        self.uglySide.call(
            'ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFa'
            'ce7zpassOp',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> StencilFace:
        """
        Gives a new QGles2CommandBuffer::GraphicsPassState::StencilFace made
        by Qt's copy constructor: a C++
        QGles2CommandBuffer::GraphicsPassState::StencilFace of its own, which
        Python owns, holding what this one holds.
        """
        return QGles2CommandBuffer.GraphicsPassState.StencilFace(self)

      def __deepcopy__(self, memo: dict) -> StencilFace:
        """As '__copy__': C++ copies a QGles2CommandBuffer::GraphicsPassState::StencilFace whole."""
        return QGles2CommandBuffer.GraphicsPassState.StencilFace(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::StencilFace::StencilFace()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-stencilface.html
        """
        #  QGles2CommandBuffer::GraphicsPassState::StencilFace::StencilFace()
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.StencilFace,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState11Stencil'
                'FaceC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QGles2CommandBuffer.GraphicsPassState.StencilFace,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QGles2CommandBuffer::GraphicsPassState::StencilFace::StencilFace(
        const QGles2CommandBuffer::GraphicsPassState::StencilFace &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate-stencilface.html

        Parameters
        ----------

        other : QGles2CommandBuffer.GraphicsPassState.StencilFace
          Passed on as a value: Qt reads the C++
          QGles2CommandBuffer::GraphicsPassState::StencilFace, which stays
          Python's own.
        """
        #  QGles2CommandBuffer::GraphicsPassState::StencilFace::
        #      StencilFace(const
        #      QGles2CommandBuffer::GraphicsPassState::StencilFace &other)
        self._noteCreation(
            QGles2CommandBuffer.GraphicsPassState.StencilFace,
            lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN19QGles2CommandBuffer17GraphicsPassState11Stencil'
                'FaceC1ERKS1_',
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
    __qt_class__ = 'QGles2CommandBuffer::GraphicsPassState'

    #  Qt's '~QGles2CommandBuffer::GraphicsPassState()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QGles2CommandBuffer::GraphicsPassState behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QGles2CommandBuffer17GraphicsPassStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGles2CommandBuffer::GraphicsPassState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    valid = Field()
    scissor = Field()
    cullFace = Field()
    cullMode = Field()
    frontFace = Field()
    depthTest = Field()
    depthWrite = Field()
    depthClamp = Field()
    depthFunc = Field()
    stencilTest = Field()
    stencilReadMask = Field()
    stencilWriteMask = Field()
    polyOffsetFill = Field()
    polyOffsetFactor = Field()
    polyOffsetUnits = Field()
    lineWidth = Field()
    cpCount = Field()
    polygonMode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valid.GET
    def _getValid(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::valid'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::valid
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState5valid',
      )

    @scissor.GET
    def _getScissor(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::scissor'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::scissor
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState7scissor',
      )

    @cullFace.GET
    def _getCullFace(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::cullFace'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::cullFace
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState8cullFace',
      )

    @cullMode.GET
    def _getCullMode(self) -> int:
      """
      Reads Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::cullMode'.
      """
      #  reads the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::cullMode
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState8cullMode',
      )

    @frontFace.GET
    def _getFrontFace(self) -> int:
      """
      Reads Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::frontFace'.
      """
      #  reads the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::frontFace
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState9frontFace',
      )

    @depthTest.GET
    def _getDepthTest(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthTest'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthTest
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState9depthTest',
      )

    @depthWrite.GET
    def _getDepthWrite(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthWrite'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthWrite
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState10depthWrite',
      )

    @depthClamp.GET
    def _getDepthClamp(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthClamp'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthClamp
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState10depthClamp',
      )

    @depthFunc.GET
    def _getDepthFunc(self) -> int:
      """
      Reads Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::depthFunc'.
      """
      #  reads the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::depthFunc
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState9depthFunc',
      )

    @stencilTest.GET
    def _getStencilTest(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::stencilTest'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::stencilTest
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState11stencilTest',
      )

    @stencilReadMask.GET
    def _getStencilReadMask(self) -> int:
      """
      Reads Qt's data member 'GLuint
      QGles2CommandBuffer::GraphicsPassState::stencilReadMask'.
      """
      #  reads the data member GLuint
      #      QGles2CommandBuffer::GraphicsPassState::stencilReadMask
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState15stencilRead'
          'Mask',
      )

    @stencilWriteMask.GET
    def _getStencilWriteMask(self) -> int:
      """
      Reads Qt's data member 'GLuint
      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask'.
      """
      #  reads the data member GLuint
      #      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState16stencilWrit'
          'eMask',
      )

    @polyOffsetFill.GET
    def _getPolyOffsetFill(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill'.
      """
      #  reads the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState14polyOffsetF'
          'ill',
      )

    @polyOffsetFactor.GET
    def _getPolyOffsetFactor(self) -> float:
      """
      Reads Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor'.
      """
      #  reads the data member float
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState16polyOffsetF'
          'actor',
      )

    @polyOffsetUnits.GET
    def _getPolyOffsetUnits(self) -> float:
      """
      Reads Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits'.
      """
      #  reads the data member float
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState15polyOffsetU'
          'nits',
      )

    @lineWidth.GET
    def _getLineWidth(self) -> float:
      """
      Reads Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::lineWidth'.
      """
      #  reads the data member float
      #      QGles2CommandBuffer::GraphicsPassState::lineWidth
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState9lineWidth',
      )

    @cpCount.GET
    def _getCpCount(self) -> int:
      """
      Reads Qt's data member 'int
      QGles2CommandBuffer::GraphicsPassState::cpCount'.
      """
      #  reads the data member int
      #      QGles2CommandBuffer::GraphicsPassState::cpCount
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState7cpCount',
      )

    @polygonMode.GET
    def _getPolygonMode(self) -> int:
      """
      Reads Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::polygonMode'.
      """
      #  reads the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::polygonMode
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer17GraphicsPassState11polygonMode',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valid.SET
    def _setValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::valid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('valid', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::valid
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState5valid', value,
      )

    @scissor.SET
    def _setScissor(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::scissor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('scissor', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::scissor
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState7scissor',
          value,
      )

    @cullFace.SET
    def _setCullFace(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::cullFace'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('cullFace', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::cullFace
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState8cullFace',
          value,
      )

    @cullMode.SET
    def _setCullMode(self, value: int) -> None:
      """
      Writes Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::cullMode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cullMode', value, int)
      #  writes the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::cullMode
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState8cullMode',
          value,
      )

    @frontFace.SET
    def _setFrontFace(self, value: int) -> None:
      """
      Writes Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::frontFace'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('frontFace', value, int)
      #  writes the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::frontFace
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState9frontFace',
          value,
      )

    @depthTest.SET
    def _setDepthTest(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthTest'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('depthTest', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthTest
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState9depthTest',
          value,
      )

    @depthWrite.SET
    def _setDepthWrite(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthWrite'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('depthWrite', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthWrite
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState10depthWrite',
          value,
      )

    @depthClamp.SET
    def _setDepthClamp(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::depthClamp'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('depthClamp', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::depthClamp
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState10depthClamp',
          value,
      )

    @depthFunc.SET
    def _setDepthFunc(self, value: int) -> None:
      """
      Writes Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::depthFunc'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('depthFunc', value, int)
      #  writes the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::depthFunc
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState9depthFunc',
          value,
      )

    @stencilTest.SET
    def _setStencilTest(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::stencilTest'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('stencilTest', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::stencilTest
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState11stencilTest',
          value,
      )

    @stencilReadMask.SET
    def _setStencilReadMask(self, value: int) -> None:
      """
      Writes Qt's data member 'GLuint
      QGles2CommandBuffer::GraphicsPassState::stencilReadMask'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stencilReadMask', value, int)
      #  writes the data member GLuint
      #      QGles2CommandBuffer::GraphicsPassState::stencilReadMask
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState15stencilRead'
          'Mask',
          value,
      )

    @stencilWriteMask.SET
    def _setStencilWriteMask(self, value: int) -> None:
      """
      Writes Qt's data member 'GLuint
      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stencilWriteMask', value, int)
      #  writes the data member GLuint
      #      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState16stencilWrit'
          'eMask',
          value,
      )

    @polyOffsetFill.SET
    def _setPolyOffsetFill(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('polyOffsetFill', value, bool)
      #  writes the data member bool
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState14polyOffsetF'
          'ill',
          value,
      )

    @polyOffsetFactor.SET
    def _setPolyOffsetFactor(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('polyOffsetFactor', value, int, float)
      #  writes the data member float
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState16polyOffsetF'
          'actor',
          value,
      )

    @polyOffsetUnits.SET
    def _setPolyOffsetUnits(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('polyOffsetUnits', value, int, float)
      #  writes the data member float
      #      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState15polyOffsetU'
          'nits',
          value,
      )

    @lineWidth.SET
    def _setLineWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QGles2CommandBuffer::GraphicsPassState::lineWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lineWidth', value, int, float)
      #  writes the data member float
      #      QGles2CommandBuffer::GraphicsPassState::lineWidth
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState9lineWidth',
          value,
      )

    @cpCount.SET
    def _setCpCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QGles2CommandBuffer::GraphicsPassState::cpCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cpCount', value, int)
      #  writes the data member int
      #      QGles2CommandBuffer::GraphicsPassState::cpCount
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState7cpCount',
          value,
      )

    @polygonMode.SET
    def _setPolygonMode(self, value: int) -> None:
      """
      Writes Qt's data member 'GLenum
      QGles2CommandBuffer::GraphicsPassState::polygonMode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('polygonMode', value, int)
      #  writes the data member GLenum
      #      QGles2CommandBuffer::GraphicsPassState::polygonMode
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer17GraphicsPassState11polygonMode',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GraphicsPassState:
      """
      Gives a new QGles2CommandBuffer::GraphicsPassState made by Qt's copy
      constructor: a C++ QGles2CommandBuffer::GraphicsPassState of its own,
      which Python owns, holding what this one holds.
      """
      return QGles2CommandBuffer.GraphicsPassState(self)

    def __deepcopy__(self, memo: dict) -> GraphicsPassState:
      """As '__copy__': C++ copies a QGles2CommandBuffer::GraphicsPassState whole."""
      return QGles2CommandBuffer.GraphicsPassState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::GraphicsPassState::GraphicsPassState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate.html
      """
      #  QGles2CommandBuffer::GraphicsPassState::GraphicsPassState()
      self._noteCreation(
          QGles2CommandBuffer.GraphicsPassState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer17GraphicsPassStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGles2CommandBuffer.GraphicsPassState) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::GraphicsPassState::GraphicsPassState(const
      QGles2CommandBuffer::GraphicsPassState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate.html

      Parameters
      ----------

      other : QGles2CommandBuffer.GraphicsPassState
        Passed on as a value: Qt reads the C++
        QGles2CommandBuffer::GraphicsPassState, which stays Python's own.
      """
      #  QGles2CommandBuffer::GraphicsPassState::GraphicsPassState(const
      #      QGles2CommandBuffer::GraphicsPassState &other)
      self._noteCreation(
          QGles2CommandBuffer.GraphicsPassState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer17GraphicsPassStateC1ERKS0_',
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
      Calls Qt's 'void QGles2CommandBuffer::GraphicsPassState::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-graphicspassstate.html#reset
      """
      #  void QGles2CommandBuffer::GraphicsPassState::reset()
      self.uglySide.call(
          'ritual_ZN19QGles2CommandBuffer17GraphicsPassState5resetEv',
      )

  class TextureUnitState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGles2CommandBuffer::TextureUnitState: a plain
    Python object standing in front of one C++
    QGles2CommandBuffer::TextureUnitState.

    C++ hands a QGles2CommandBuffer::TextureUnitState around as a copy, so
    every C++ QGles2CommandBuffer::TextureUnitState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QGles2CommandBuffer::TextureUnitState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGles2CommandBuffer::TextureUnitState that Python can read are
    attributes, 3 in all: 'ps', 'psGeneration', 'texture'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2CommandBuffer::TextureUnitState::~TextureUnitState()': the
      destructor: Python removes its C++
      QGles2CommandBuffer::TextureUnitState by it, and has no other use for
      it.
    - Qt's 'writes the data member void *
      QGles2CommandBuffer::TextureUnitState::ps': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QGles2CommandBuffer::TextureUnitState is created at the first
      use, not by 'QGles2CommandBuffer::TextureUnitState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2CommandBuffer::TextureUnitState back gives a
      copy the ritual made for Python, in a new cute
      QGles2CommandBuffer::TextureUnitState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGles2CommandBuffer::TextureUnitState'

    #  Qt's '~QGles2CommandBuffer::TextureUnitState()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QGles2CommandBuffer::TextureUnitState behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QGles2CommandBuffer16TextureUnitStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGles2CommandBuffer::TextureUnitState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    ps = Field()
    psGeneration = Field()
    texture = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ps.GET
    def _getPs(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QGles2CommandBuffer::TextureUnitState::ps'.
      """
      #  reads the data member void *
      #      QGles2CommandBuffer::TextureUnitState::ps
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer16TextureUnitState2ps',
      )

    @psGeneration.GET
    def _getPsGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QGles2CommandBuffer::TextureUnitState::psGeneration'.
      """
      #  reads the data member uint
      #      QGles2CommandBuffer::TextureUnitState::psGeneration
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer16TextureUnitState12psGeneration',
      )

    @texture.GET
    def _getTexture(self) -> int:
      """
      Reads Qt's data member 'uint
      QGles2CommandBuffer::TextureUnitState::texture'.
      """
      #  reads the data member uint
      #      QGles2CommandBuffer::TextureUnitState::texture
      return self.uglySide.call(
          'ritual_get_19QGles2CommandBuffer16TextureUnitState7texture',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @psGeneration.SET
    def _setPsGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QGles2CommandBuffer::TextureUnitState::psGeneration'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('psGeneration', value, int)
      #  writes the data member uint
      #      QGles2CommandBuffer::TextureUnitState::psGeneration
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer16TextureUnitState12psGeneration',
          value,
      )

    @texture.SET
    def _setTexture(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QGles2CommandBuffer::TextureUnitState::texture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texture', value, int)
      #  writes the data member uint
      #      QGles2CommandBuffer::TextureUnitState::texture
      self.uglySide.call(
          'ritual_set_19QGles2CommandBuffer16TextureUnitState7texture',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureUnitState:
      """
      Gives a new QGles2CommandBuffer::TextureUnitState made by Qt's copy
      constructor: a C++ QGles2CommandBuffer::TextureUnitState of its own,
      which Python owns, holding what this one holds.
      """
      return QGles2CommandBuffer.TextureUnitState(self)

    def __deepcopy__(self, memo: dict) -> TextureUnitState:
      """As '__copy__': C++ copies a QGles2CommandBuffer::TextureUnitState whole."""
      return QGles2CommandBuffer.TextureUnitState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::TextureUnitState::TextureUnitState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-textureunitstate.html
      """
      #  QGles2CommandBuffer::TextureUnitState::TextureUnitState()
      self._noteCreation(
          QGles2CommandBuffer.TextureUnitState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer16TextureUnitStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGles2CommandBuffer.TextureUnitState) -> None:
      """
      Notes what was given, for Qt's
      'QGles2CommandBuffer::TextureUnitState::TextureUnitState(const
      QGles2CommandBuffer::TextureUnitState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2commandbuffer-textureunitstate.html

      Parameters
      ----------

      other : QGles2CommandBuffer.TextureUnitState
        Passed on as a value: Qt reads the C++
        QGles2CommandBuffer::TextureUnitState, which stays Python's own.
      """
      #  QGles2CommandBuffer::TextureUnitState::TextureUnitState(const
      #      QGles2CommandBuffer::TextureUnitState &other)
      self._noteCreation(
          QGles2CommandBuffer.TextureUnitState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN19QGles2CommandBuffer16TextureUnitStateC1ERKS0_',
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
  __qt_class__ = 'QGles2CommandBuffer'

  #  What C++ makes a QGles2CommandBuffer of, unasked, where a
  #  QGles2CommandBuffer is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QGles2CommandBuffer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QGles2CommandBuffer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2CommandBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2CommandBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentPassResTrackerIndex = Field()
  recordingPass = Field()
  passNeedsResourceTracking = Field()
  lastGpuTime = Field()
  currentTarget = Field()
  currentGraphicsPipeline = Field()
  currentComputePipeline = Field()
  currentPipelineGeneration = Field()
  currentGraphicsSrb = Field()
  currentComputeSrb = Field()
  currentSrbGeneration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPassResTrackerIndex.GET
  def _getCurrentPassResTrackerIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QGles2CommandBuffer::currentPassResTrackerIndex'.
    """
    #  reads the data member int
    #      QGles2CommandBuffer::currentPassResTrackerIndex
    return self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer26currentPassResTrackerIndex',
    )

  @recordingPass.GET
  def _getRecordingPass(self) -> PassType:
    """
    Reads Qt's data member 'QGles2CommandBuffer::PassType
    QGles2CommandBuffer::recordingPass'.
    """
    #  reads the data member PassType QGles2CommandBuffer::recordingPass
    return QGles2CommandBuffer.PassType(self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer13recordingPass',
    ))

  @passNeedsResourceTracking.GET
  def _getPassNeedsResourceTracking(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGles2CommandBuffer::passNeedsResourceTracking'.
    """
    #  reads the data member bool
    #      QGles2CommandBuffer::passNeedsResourceTracking
    return self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer25passNeedsResourceTracking',
    )

  @lastGpuTime.GET
  def _getLastGpuTime(self) -> float:
    """
    Reads Qt's data member 'double QGles2CommandBuffer::lastGpuTime'.
    """
    #  reads the data member double QGles2CommandBuffer::lastGpuTime
    return self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer11lastGpuTime',
    )

  @currentTarget.GET
  def _getCurrentTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Reads Qt's data member 'QRhiRenderTarget *
    QGles2CommandBuffer::currentTarget'.
    """
    #  reads the data member QRhiRenderTarget *
    #      QGles2CommandBuffer::currentTarget
    address = self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer13currentTarget',
    )
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @currentGraphicsPipeline.GET
  def _getCurrentGraphicsPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QGles2CommandBuffer::currentGraphicsPipeline'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QGles2CommandBuffer::currentGraphicsPipeline
    address = self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer23currentGraphicsPipeline',
    )
    from . import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @currentComputePipeline.GET
  def _getCurrentComputePipeline(self) -> Optional[QRhiComputePipeline]:
    """
    Reads Qt's data member 'QRhiComputePipeline *
    QGles2CommandBuffer::currentComputePipeline'.
    """
    #  reads the data member QRhiComputePipeline *
    #      QGles2CommandBuffer::currentComputePipeline
    address = self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer22currentComputePipeline',
    )
    from . import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  @currentPipelineGeneration.GET
  def _getCurrentPipelineGeneration(self) -> int:
    """
    Reads Qt's data member 'uint
    QGles2CommandBuffer::currentPipelineGeneration'.
    """
    #  reads the data member uint
    #      QGles2CommandBuffer::currentPipelineGeneration
    return self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer25currentPipelineGeneration',
    )

  @currentGraphicsSrb.GET
  def _getCurrentGraphicsSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QGles2CommandBuffer::currentGraphicsSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QGles2CommandBuffer::currentGraphicsSrb
    address = self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer18currentGraphicsSrb',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @currentComputeSrb.GET
  def _getCurrentComputeSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QGles2CommandBuffer::currentComputeSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QGles2CommandBuffer::currentComputeSrb
    address = self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer17currentComputeSrb',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @currentSrbGeneration.GET
  def _getCurrentSrbGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QGles2CommandBuffer::currentSrbGeneration'.
    """
    #  reads the data member uint QGles2CommandBuffer::currentSrbGeneration
    return self.uglySide.call(
        'ritual_get_19QGles2CommandBuffer20currentSrbGeneration',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPassResTrackerIndex.SET
  def _setCurrentPassResTrackerIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGles2CommandBuffer::currentPassResTrackerIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPassResTrackerIndex', value, int)
    #  writes the data member int
    #      QGles2CommandBuffer::currentPassResTrackerIndex
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer26currentPassResTrackerIndex',
        value,
    )

  @recordingPass.SET
  def _setRecordingPass(self, value: PassType) -> None:
    """
    Writes Qt's data member 'QGles2CommandBuffer::PassType
    QGles2CommandBuffer::recordingPass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGles2CommandBuffer.PassType):
      raise TypeException(
          'recordingPass', value, QGles2CommandBuffer.PassType)
    #  writes the data member PassType QGles2CommandBuffer::recordingPass
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer13recordingPass', value.value,
    )

  @passNeedsResourceTracking.SET
  def _setPassNeedsResourceTracking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGles2CommandBuffer::passNeedsResourceTracking'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('passNeedsResourceTracking', value, bool)
    #  writes the data member bool
    #      QGles2CommandBuffer::passNeedsResourceTracking
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer25passNeedsResourceTracking', value,
    )

  @lastGpuTime.SET
  def _setLastGpuTime(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGles2CommandBuffer::lastGpuTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastGpuTime', value, int, float)
    #  writes the data member double QGles2CommandBuffer::lastGpuTime
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer11lastGpuTime', value,
    )

  @currentTarget.SET
  def _setCurrentTarget(self, value: QRhiRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiRenderTarget *
    QGles2CommandBuffer::currentTarget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiRenderTarget
    if not isinstance(value, (QRhiRenderTarget, NoneType)):
      raise TypeException('currentTarget', value, QRhiRenderTarget, NoneType)
    #  writes the data member QRhiRenderTarget *
    #      QGles2CommandBuffer::currentTarget
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer13currentTarget',
        self._addressOf(value),
    )

  @currentGraphicsPipeline.SET
  def _setCurrentGraphicsPipeline(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QGles2CommandBuffer::currentGraphicsPipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException(
          'currentGraphicsPipeline', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QGles2CommandBuffer::currentGraphicsPipeline
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer23currentGraphicsPipeline',
        self._addressOf(value),
    )

  @currentComputePipeline.SET
  def _setCurrentComputePipeline(self, value: QRhiComputePipeline) -> None:
    """
    Writes Qt's data member 'QRhiComputePipeline *
    QGles2CommandBuffer::currentComputePipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRhiComputePipeline
    if not isinstance(value, (QRhiComputePipeline, NoneType)):
      raise TypeException(
          'currentComputePipeline', value, QRhiComputePipeline, NoneType)
    #  writes the data member QRhiComputePipeline *
    #      QGles2CommandBuffer::currentComputePipeline
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer22currentComputePipeline',
        self._addressOf(value),
    )

  @currentPipelineGeneration.SET
  def _setCurrentPipelineGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGles2CommandBuffer::currentPipelineGeneration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPipelineGeneration', value, int)
    #  writes the data member uint
    #      QGles2CommandBuffer::currentPipelineGeneration
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer25currentPipelineGeneration', value,
    )

  @currentGraphicsSrb.SET
  def _setCurrentGraphicsSrb(
      self,
      value: QRhiShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QGles2CommandBuffer::currentGraphicsSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentGraphicsSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QGles2CommandBuffer::currentGraphicsSrb
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer18currentGraphicsSrb',
        self._addressOf(value),
    )

  @currentComputeSrb.SET
  def _setCurrentComputeSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QGles2CommandBuffer::currentComputeSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'currentComputeSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QGles2CommandBuffer::currentComputeSrb
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer17currentComputeSrb',
        self._addressOf(value),
    )

  @currentSrbGeneration.SET
  def _setCurrentSrbGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGles2CommandBuffer::currentSrbGeneration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentSrbGeneration', value, int)
    #  writes the data member uint QGles2CommandBuffer::currentSrbGeneration
    self.uglySide.call(
        'ritual_set_19QGles2CommandBuffer20currentSrbGeneration', value,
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
    'QGles2CommandBuffer::QGles2CommandBuffer(QRhiImplementation *rhi)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#QGles2CommandBuffer

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGles2CommandBuffer::QGles2CommandBuffer(QRhiImplementation *rhi)
    self._noteCreation(QGles2CommandBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QGles2CommandBufferC1EP18QRhiImplementation',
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
    Calls Qt's 'void QGles2CommandBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2commandbuffer.html#destroy
    """
    #  void QGles2CommandBuffer::destroy()
    ritual = 'ritual_ZN19QGles2CommandBuffer7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QGles2CommandBuffer7destroyEv'
    self.uglySide.call(ritual)

  @overload(QByteArray)
  def retainData(self, data: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'const void *QGles2CommandBuffer::retainData(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#retainData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QGles2CommandBuffer::retainData(const QByteArray &data)
    return self.uglySide.call(
        'ritual_ZN19QGles2CommandBuffer10retainDataERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QRhiBufferData)
  def retainBufferData(self, data: QRhiBufferData) -> Optional[int]:
    """
    Calls Qt's 'const uchar *QGles2CommandBuffer::retainBufferData(const
    QRhiBufferData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#retainBufferData

    Parameters
    ----------

    data : QRhiBufferData
      Passed on as a value: Qt reads the C++ QRhiBufferData, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const uchar *', as a number; None when Qt
      gave back no address.
    """
    #  const uchar *QGles2CommandBuffer::retainBufferData(const
    #      QRhiBufferData &data)
    return self.uglySide.call(
        'ritual_ZN19QGles2CommandBuffer16retainBufferDataERK14QRhiBufferDat'
        'a',
        self._valueOf(data),
    )

  @overload(QImage)
  def retainImage(self, image: QImage) -> Optional[int]:
    """
    Calls Qt's 'const void *QGles2CommandBuffer::retainImage(const QImage
    &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#retainImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QGles2CommandBuffer::retainImage(const QImage &image)
    return self.uglySide.call(
        'ritual_ZN19QGles2CommandBuffer11retainImageERK6QImage',
        self._valueOf(image),
    )

  def resetCommands(self) -> None:
    """
    Calls Qt's 'void QGles2CommandBuffer::resetCommands()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#resetCommands
    """
    #  void QGles2CommandBuffer::resetCommands()
    self.uglySide.call('ritual_ZN19QGles2CommandBuffer13resetCommandsEv')

  def resetState(self) -> None:
    """
    Calls Qt's 'void QGles2CommandBuffer::resetState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#resetState
    """
    #  void QGles2CommandBuffer::resetState()
    self.uglySide.call('ritual_ZN19QGles2CommandBuffer10resetStateEv')

  def resetCachedState(self) -> None:
    """
    Calls Qt's 'void QGles2CommandBuffer::resetCachedState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2commandbuffer.html#resetCachedState
    """
    #  void QGles2CommandBuffer::resetCachedState()
    self.uglySide.call('ritual_ZN19QGles2CommandBuffer16resetCachedStateEv')
