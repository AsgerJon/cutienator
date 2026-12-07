"""
QProcess binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost, save
#  'setChildProcessModifier', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QIODevice, QIODeviceBase, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from . import QByteArray, QMetaObject, QProcessEnvironment, QProcessPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QProcessEnvironment = WAIT['QProcessEnvironment']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProcess(QIODevice):
  """
  The cute side of Qt's QProcess: a plain Python object standing in front of
  one C++ QProcess.

  It is built on the cute 'QIODevice', as Qt's QProcess is built on Qt's
  QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QProcess that has a ritual and that Python can call
  so far, 63 names in all: 'metaObject', 'tr', 'start', 'startCommand',
  'startDetached', 'open', 'program', 'setProgram', 'arguments',
  'setArguments', 'processChannelMode', 'setProcessChannelMode',
  'inputChannelMode', 'setInputChannelMode', 'readChannel', 'setReadChannel',
  'closeReadChannel', 'closeWriteChannel', 'setStandardInputFile',
  'setStandardOutputFile', 'setStandardErrorFile',
  'setStandardOutputProcess', 'setChildProcessModifier',
  'failChildProcessModifier', 'unixProcessParameters',
  'setUnixProcessParameters', 'workingDirectory', 'setWorkingDirectory',
  'setEnvironment', 'environment', 'setProcessEnvironment',
  'processEnvironment', 'error', 'state',
  'processId', 'waitForStarted', 'waitForReadyRead', 'waitForBytesWritten',
  'waitForFinished', 'readAllStandardOutput', 'readAllStandardError',
  'exitCode', 'exitStatus', 'bytesToWrite', 'isSequential', 'close',
  'execute', 'systemEnvironment', 'nullDevice', 'splitCommand', 'terminate',
  'kill', 'started', 'finished', 'errorOccurred', 'stateChanged',
  'readyReadStandardOutput', 'readyReadStandardError', 'setProcessState',
  'readData', 'writeData', 'd_func', 'setupChildProcess'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QProcess::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QProcess::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QProcess::~QProcess()': the destructor: Python never removes a C++
    QProcess.
  - Qt's 'std::function<void ()> QProcess::childProcessModifier() const':
    gives a type Python has no way to take yet.
  - Qt's 'const QProcessPrivate *QProcess::d_func() const': takes in Python
    what 'QProcessPrivate *QProcess::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 76 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QProcess is created at the first use, not by 'QProcess(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProcess.
  - Qt tells when it has removed the C++ QProcess. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's function taking a callback, 'setChildProcessModifier', is written
    by hand, on a ritual written by hand: any callable of Python, called
    in the child process; what it raises fails the start, with its text in
    'errorString'.
  - Each name of Qt's QProcess that has no cute function yet,
    'childProcessModifier', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QProcess, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class ExitStatus(CuteNum):
    """
    The enum 'QProcess::ExitStatus' of Qt, with the 2 names Qt gives in it.
    """

    NormalExit = Kee[int](0)
    CrashExit = Kee[int](1)

  class InputChannelMode(CuteNum):
    """
    The enum 'QProcess::InputChannelMode' of Qt, with the 2 names Qt gives in
    it.
    """

    ManagedInputChannel = Kee[int](0)
    ForwardedInputChannel = Kee[int](1)

  class ProcessChannel(CuteNum):
    """
    The enum 'QProcess::ProcessChannel' of Qt, with the 2 names Qt gives in
    it.
    """

    StandardOutput = Kee[int](0)
    StandardError = Kee[int](1)

  class ProcessChannelMode(CuteNum):
    """
    The enum 'QProcess::ProcessChannelMode' of Qt, with the 5 names Qt gives
    in it.
    """

    SeparateChannels = Kee[int](0)
    MergedChannels = Kee[int](1)
    ForwardedChannels = Kee[int](2)
    ForwardedOutputChannel = Kee[int](3)
    ForwardedErrorChannel = Kee[int](4)

  class ProcessError(CuteNum):
    """
    The enum 'QProcess::ProcessError' of Qt, with the 6 names Qt gives in it.
    """

    FailedToStart = Kee[int](0)
    Crashed = Kee[int](1)
    Timedout = Kee[int](2)
    ReadError = Kee[int](3)
    WriteError = Kee[int](4)
    UnknownError = Kee[int](5)

  class ProcessState(CuteNum):
    """
    The enum 'QProcess::ProcessState' of Qt, with the 3 names Qt gives in it.
    """

    NotRunning = Kee[int](0)
    Starting = Kee[int](1)
    Running = Kee[int](2)

  class UnixProcessFlag(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QProcess::UnixProcessFlag' of Qt, with the 8 names Qt
    gives in it. Qt names the type of its combinations
    'QProcess::UnixProcessFlags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    ResetSignalHandlers = 0x1
    IgnoreSigPipe = 0x2
    CloseFileDescriptors = 0x10
    UseVFork = 0x20
    CreateNewSession = 0x40
    DisconnectControllingTerminal = 0x80
    ResetIds = 0x100
    DisableCoreDumps = 0x200

  UnixProcessFlags = UnixProcessFlag

  #  The classes Qt writes inside QProcess, each a class in here as in C++.

  class UnixProcessParameters(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QProcess::UnixProcessParameters: a plain Python
    object standing in front of one C++ QProcess::UnixProcessParameters.

    C++ hands a QProcess::UnixProcessParameters around as a copy, so every
    C++ QProcess::UnixProcessParameters behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QProcess::UnixProcessParameters yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QProcess::UnixProcessParameters that Python can read are attributes, 1 in
    all: 'lowestFileDescriptorToClose'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QProcess::UnixProcessParameters::~UnixProcessParameters()': the
      destructor: Python removes its C++ QProcess::UnixProcessParameters by
      it, and has no other use for it.
    - Qt's 'reads the data member UnixProcessFlags
      QProcess::UnixProcessParameters::flags': gives the enum
      'QProcess::UnixProcessFlag', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QProcess::UnixProcessParameters is created at the first use,
      not by 'QProcess::UnixProcessParameters(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QProcess::UnixProcessParameters back gives a copy
      the ritual made for Python, in a new cute
      QProcess::UnixProcessParameters.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QProcess::UnixProcessParameters'

    #  Qt's '~QProcess::UnixProcessParameters()'. Naming it makes this a
    #  value class: Python owns every C++ QProcess::UnixProcessParameters
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QProcess21UnixProcessParametersD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QProcess::UnixProcessParameters, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    lowestFileDescriptorToClose = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lowestFileDescriptorToClose.GET
    def _getLowestFileDescriptorToClose(self) -> int:
      """
      Reads Qt's data member 'int
      QProcess::UnixProcessParameters::lowestFileDescriptorToClose'.
      """
      #  reads the data member int
      #      QProcess::UnixProcessParameters::lowestFileDescriptorToClose
      return self.uglySide.call(
          'ritual_get_8QProcess21UnixProcessParameters27lowestFileDescripto'
          'rToClose',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lowestFileDescriptorToClose.SET
    def _setLowestFileDescriptorToClose(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QProcess::UnixProcessParameters::lowestFileDescriptorToClose'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lowestFileDescriptorToClose', value, int)
      #  writes the data member int
      #      QProcess::UnixProcessParameters::lowestFileDescriptorToClose
      self.uglySide.call(
          'ritual_set_8QProcess21UnixProcessParameters27lowestFileDescripto'
          'rToClose',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UnixProcessParameters:
      """
      Gives a new QProcess::UnixProcessParameters made by Qt's copy
      constructor: a C++ QProcess::UnixProcessParameters of its own, which
      Python owns, holding what this one holds.
      """
      return QProcess.UnixProcessParameters(self)

    def __deepcopy__(self, memo: dict) -> UnixProcessParameters:
      """As '__copy__': C++ copies a QProcess::UnixProcessParameters whole."""
      return QProcess.UnixProcessParameters(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QProcess::UnixProcessParameters::UnixProcessParameters()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocess-unixprocessparameters.html
      """
      #  QProcess::UnixProcessParameters::UnixProcessParameters()
      self._noteCreation(
          QProcess.UnixProcessParameters, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN8QProcess21UnixProcessParametersC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QProcess.UnixProcessParameters) -> None:
      """
      Notes what was given, for Qt's
      'QProcess::UnixProcessParameters::UnixProcessParameters(const
      QProcess::UnixProcessParameters &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocess-unixprocessparameters.html

      Parameters
      ----------

      other : QProcess.UnixProcessParameters
        Passed on as a value: Qt reads the C++
        QProcess::UnixProcessParameters, which stays Python's own.
      """
      #  QProcess::UnixProcessParameters::UnixProcessParameters(const
      #      QProcess::UnixProcessParameters &other)
      self._noteCreation(
          QProcess.UnixProcessParameters, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN8QProcess21UnixProcessParametersC1ERKS0_',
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

  class Use_setChildProcessModifier_Instead(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QProcess::Use_setChildProcessModifier_Instead: a
    plain Python object standing in front of one C++
    QProcess::Use_setChildProcessModifier_Instead.

    C++ hands a QProcess::Use_setChildProcessModifier_Instead around as a
    copy, so every C++ QProcess::Use_setChildProcessModifier_Instead behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QProcess::Use_setChildProcessModifier_Instead yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QProcess::Use_setChildProcessModifier_Instead::
      ~Use_setChildProcessModifier_Instead()': the destructor: Python removes
      its C++ QProcess::Use_setChildProcessModifier_Instead by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QProcess::Use_setChildProcessModifier_Instead is created at the
      first use, not by 'QProcess::Use_setChildProcessModifier_Instead(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QProcess::Use_setChildProcessModifier_Instead back
      gives a copy the ritual made for Python, in a new cute
      QProcess::Use_setChildProcessModifier_Instead.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QProcess::Use_setChildProcessModifier_Instead'

    #  Qt's '~QProcess::Use_setChildProcessModifier_Instead()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QProcess::Use_setChildProcessModifier_Instead behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8QProcess35Use_setChildProcessModifier_InsteadD1Ev')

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

    def __copy__(self) -> Use_setChildProcessModifier_Instead:
      """
      Gives a new QProcess::Use_setChildProcessModifier_Instead made by Qt's
      copy constructor: a C++ QProcess::Use_setChildProcessModifier_Instead
      of its own, which Python owns, holding what this one holds.
      """
      return QProcess.Use_setChildProcessModifier_Instead(self)

    def __deepcopy__(self, memo: dict) -> Use_setChildProcessModifier_Instead:
      """As '__copy__': C++ copies a QProcess::Use_setChildProcessModifier_Instead whole."""
      return QProcess.Use_setChildProcessModifier_Instead(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QProcess::Use_setChildProcessModifier_Instead::
      Use_setChildProcessModifier_Instead()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocess-use_setchildprocessmodifier_instead.html
      """
      #  QProcess::Use_setChildProcessModifier_Instead::
      #      Use_setChildProcessModifier_Instead()
      self._noteCreation(
          QProcess.Use_setChildProcessModifier_Instead,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN8QProcess35Use_setChildProcessModifier_InsteadC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QProcess.Use_setChildProcessModifier_Instead,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QProcess::Use_setChildProcessModifier_Instead::
      Use_setChildProcessModifier_Instead(const
      QProcess::Use_setChildProcessModifier_Instead &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocess-use_setchildprocessmodifier_instead.html

      Parameters
      ----------

      other : QProcess.Use_setChildProcessModifier_Instead
        Passed on as a value: Qt reads the C++
        QProcess::Use_setChildProcessModifier_Instead, which stays Python's
        own.
      """
      #  QProcess::Use_setChildProcessModifier_Instead::
      #      Use_setChildProcessModifier_Instead(const
      #      QProcess::Use_setChildProcessModifier_Instead &other)
      self._noteCreation(
          QProcess.Use_setChildProcessModifier_Instead,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN8QProcess35Use_setChildProcessModifier_InsteadC1ERK'
              'S0_',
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

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QProcess::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProcess::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN8QProcess2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str)
  @overload(str, QStringList)
  def execute(program: str, arguments: Optional[QStringList] = None) -> int:
    """
    Calls Qt's 'int QProcess::execute(const QString &program, const
    QStringList &arguments)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#execute

    Parameters
    ----------

    program : str
      Passed on as it is: a QString is made of it for the call.

    arguments : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.
    """
    #  int QProcess::execute(const QString &program, const QStringList
    #      &arguments)
    if arguments is None:
      arguments = QStringList()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN8QProcess7executeERK7QStringRK5QListIS0_E',
        program, CuteMixin._valueOf(arguments),
    )

  @staticmethod
  def systemEnvironment() -> QStringList:
    """
    Calls Qt's 'QStringList QProcess::systemEnvironment()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#systemEnvironment

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QProcess::systemEnvironment()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QProcess17systemEnvironmentEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  def nullDevice() -> str:
    """
    Calls Qt's 'QString QProcess::nullDevice()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#nullDevice

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProcess::nullDevice()
    return Rituals.callFrom('QtCore', 'ritual_ZN8QProcess10nullDeviceEv')

  @staticmethod
  @overload(str)
  def splitCommand(command: str) -> QStringList:
    """
    Calls Qt's 'QStringList QProcess::splitCommand(QStringView command)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#splitCommand

    Parameters
    ----------

    command : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QProcess::splitCommand(QStringView command)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QProcess12splitCommandE11QStringView', command,
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProcess'
  #  The signals Qt declares in QProcess, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'started', 'finished', 'errorOccurred', 'stateChanged',
      'readyReadStandardOutput', 'readyReadStandardError',
  )

  #  A C++ QProcess Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QProcess'

  #  The functions Qt calls itself that QProcess is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setupChildProcess': (
          ('_ZN8QProcess17setupChildProcessEv',
           ('address', 'value',
            'QtCore:QProcess.Use_setChildProcessModifier_Instead'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QProcess::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QProcess::metaObject() const
    address = self.uglySide.call('ritual_ZNK8QProcess10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def program(self) -> str:
    """
    Calls Qt's 'QString QProcess::program() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#program

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProcess::program() const
    return self.uglySide.call('ritual_ZNK8QProcess7programEv')

  def arguments(self) -> QStringList:
    """
    Calls Qt's 'QStringList QProcess::arguments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#arguments

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QProcess::arguments() const
    address = self.uglySide.call('ritual_ZNK8QProcess9argumentsEv')
    return QStringList._cuteOwning(address)

  def processChannelMode(self) -> ProcessChannelMode:
    """
    Calls Qt's 'ProcessChannelMode QProcess::processChannelMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#processChannelMode

    Returns
    -------

    ProcessChannelMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ProcessChannelMode(number)' gives.
    """
    #  ProcessChannelMode QProcess::processChannelMode() const
    return QProcess.ProcessChannelMode(self.uglySide.call(
        'ritual_ZNK8QProcess18processChannelModeEv',
    ))

  def inputChannelMode(self) -> InputChannelMode:
    """
    Calls Qt's 'InputChannelMode QProcess::inputChannelMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#inputChannelMode

    Returns
    -------

    InputChannelMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'InputChannelMode(number)'
      gives.
    """
    #  InputChannelMode QProcess::inputChannelMode() const
    return QProcess.InputChannelMode(self.uglySide.call(
        'ritual_ZNK8QProcess16inputChannelModeEv',
    ))

  def readChannel(self) -> ProcessChannel:
    """
    Calls Qt's 'ProcessChannel QProcess::readChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#readChannel

    Returns
    -------

    ProcessChannel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessChannel(number)'
      gives.
    """
    #  ProcessChannel QProcess::readChannel() const
    return QProcess.ProcessChannel(self.uglySide.call(
        'ritual_ZNK8QProcess11readChannelEv',
    ))

  def unixProcessParameters(self) -> UnixProcessParameters:
    """
    Calls Qt's 'UnixProcessParameters QProcess::unixProcessParameters()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#unixProcessParameters

    Returns
    -------

    UnixProcessParameters
      A new cute QProcess::UnixProcessParameters around the copy Qt gave
      back. Python owns it.
    """
    #  UnixProcessParameters QProcess::unixProcessParameters() const
    address = self.uglySide.call(
        'ritual_ZNK8QProcess21unixProcessParametersEv',
    )
    return QProcess.UnixProcessParameters._cuteOwning(address)

  def workingDirectory(self) -> str:
    """
    Calls Qt's 'QString QProcess::workingDirectory() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#workingDirectory

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProcess::workingDirectory() const
    return self.uglySide.call('ritual_ZNK8QProcess16workingDirectoryEv')

  def environment(self) -> QStringList:
    """
    Calls Qt's 'QStringList QProcess::environment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#environment

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QProcess::environment() const
    address = self.uglySide.call('ritual_ZNK8QProcess11environmentEv')
    return QStringList._cuteOwning(address)

  def processEnvironment(self) -> QProcessEnvironment:
    """
    Calls Qt's 'QProcessEnvironment QProcess::processEnvironment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#processEnvironment

    Returns
    -------

    QProcessEnvironment
      A new cute QProcessEnvironment around the copy Qt gave back. Python
      owns it.
    """
    #  QProcessEnvironment QProcess::processEnvironment() const
    address = self.uglySide.call('ritual_ZNK8QProcess18processEnvironmentEv')
    from . import QProcessEnvironment
    return QProcessEnvironment._cuteOwning(address)

  def error(self) -> ProcessError:
    """
    Calls Qt's 'QProcess::ProcessError QProcess::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#error

    Returns
    -------

    ProcessError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessError(number)'
      gives.
    """
    #  QProcess::ProcessError QProcess::error() const
    return QProcess.ProcessError(self.uglySide.call(
        'ritual_ZNK8QProcess5errorEv',
    ))

  def state(self) -> ProcessState:
    """
    Calls Qt's 'QProcess::ProcessState QProcess::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#state

    Returns
    -------

    ProcessState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ProcessState(number)'
      gives.
    """
    #  QProcess::ProcessState QProcess::state() const
    return QProcess.ProcessState(self.uglySide.call(
        'ritual_ZNK8QProcess5stateEv',
    ))

  def processId(self) -> int:
    """
    Calls Qt's 'qint64 QProcess::processId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#processId
    """
    #  qint64 QProcess::processId() const
    return self.uglySide.call('ritual_ZNK8QProcess9processIdEv')

  def exitCode(self) -> int:
    """
    Calls Qt's 'int QProcess::exitCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#exitCode
    """
    #  int QProcess::exitCode() const
    return self.uglySide.call('ritual_ZNK8QProcess8exitCodeEv')

  def exitStatus(self) -> ExitStatus:
    """
    Calls Qt's 'QProcess::ExitStatus QProcess::exitStatus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#exitStatus

    Returns
    -------

    ExitStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ExitStatus(number)'
      gives.
    """
    #  QProcess::ExitStatus QProcess::exitStatus() const
    return QProcess.ExitStatus(self.uglySide.call(
        'ritual_ZNK8QProcess10exitStatusEv',
    ))

  def bytesToWrite(self) -> int:
    """
    Calls Qt's 'qint64 QProcess::bytesToWrite() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#bytesToWrite
    """
    #  qint64 QProcess::bytesToWrite() const
    ritual = 'ritual_ZNK8QProcess12bytesToWriteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QProcess12bytesToWriteEv'
    return self.uglySide.call(ritual)

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QProcess::isSequential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#isSequential
    """
    #  bool QProcess::isSequential() const
    ritual = 'ritual_ZNK8QProcess12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QProcess12isSequentialEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setProgram(self, program: str) -> None:
    """
    Calls Qt's 'void QProcess::setProgram(const QString &program)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setProgram

    Parameters
    ----------

    program : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QProcess::setProgram(const QString &program)
    self.uglySide.call('ritual_ZN8QProcess10setProgramERK7QString', program)

  @overload(QStringList)
  def setArguments(self, arguments: QStringList) -> None:
    """
    Calls Qt's 'void QProcess::setArguments(const QStringList &arguments)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setArguments

    Parameters
    ----------

    arguments : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QProcess::setArguments(const QStringList &arguments)
    self.uglySide.call(
        'ritual_ZN8QProcess12setArgumentsERK5QListI7QStringE',
        self._valueOf(arguments),
    )

  @overload(ProcessChannelMode)
  def setProcessChannelMode(self, mode: ProcessChannelMode) -> None:
    """
    Calls Qt's 'void QProcess::setProcessChannelMode(ProcessChannelMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setProcessChannelMode

    Parameters
    ----------

    mode : ProcessChannelMode
      Passed on as its number.
    """
    #  void QProcess::setProcessChannelMode(ProcessChannelMode mode)
    self.uglySide.call(
        'ritual_ZN8QProcess21setProcessChannelModeENS_18ProcessChannelModeE',
        mode.value,
    )

  @overload(InputChannelMode)
  def setInputChannelMode(self, mode: InputChannelMode) -> None:
    """
    Calls Qt's 'void QProcess::setInputChannelMode(InputChannelMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setInputChannelMode

    Parameters
    ----------

    mode : InputChannelMode
      Passed on as its number.
    """
    #  void QProcess::setInputChannelMode(InputChannelMode mode)
    self.uglySide.call(
        'ritual_ZN8QProcess19setInputChannelModeENS_16InputChannelModeE',
        mode.value,
    )

  @overload(ProcessChannel)
  def setReadChannel(self, channel: ProcessChannel) -> None:
    """
    Calls Qt's 'void QProcess::setReadChannel(ProcessChannel channel)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setReadChannel

    Parameters
    ----------

    channel : ProcessChannel
      Passed on as its number.
    """
    #  void QProcess::setReadChannel(ProcessChannel channel)
    self.uglySide.call(
        'ritual_ZN8QProcess14setReadChannelENS_14ProcessChannelE',
        channel.value,
    )

  @overload(str)
  def setStandardInputFile(self, fileName: str) -> None:
    """
    Calls Qt's 'void QProcess::setStandardInputFile(const QString
    &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setStandardInputFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QProcess::setStandardInputFile(const QString &fileName)
    self.uglySide.call(
        'ritual_ZN8QProcess20setStandardInputFileERK7QString', fileName,
    )

  @overload(str)
  @overload(str, QIODeviceBase.OpenMode)
  def setStandardOutputFile(
      self,
      fileName: str,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.Truncate,
  ) -> None:
    """
    Calls Qt's 'void QProcess::setStandardOutputFile(const QString &fileName,
    OpenMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setStandardOutputFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.Truncate.
    """
    #  void QProcess::setStandardOutputFile(const QString &fileName, OpenMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN8QProcess21setStandardOutputFileERK7QString6QFlagsIN13QIO'
        'DeviceBase12OpenModeFlagEE',
        fileName, mode.value,
    )

  @overload(str)
  @overload(str, QIODeviceBase.OpenMode)
  def setStandardErrorFile(
      self,
      fileName: str,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.Truncate,
  ) -> None:
    """
    Calls Qt's 'void QProcess::setStandardErrorFile(const QString &fileName,
    OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setStandardErrorFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.Truncate.
    """
    #  void QProcess::setStandardErrorFile(const QString &fileName, OpenMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN8QProcess20setStandardErrorFileERK7QString6QFlagsIN13QIOD'
        'eviceBase12OpenModeFlagEE',
        fileName, mode.value,
    )

  @overload(THIS)
  @overload(NoneType)
  def setStandardOutputProcess(
      self,
      destination: Optional[QProcess],
  ) -> None:
    """
    Calls Qt's 'void QProcess::setStandardOutputProcess(QProcess
    *destination)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setStandardOutputProcess

    Parameters
    ----------

    destination : Optional[QProcess]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QProcess::setStandardOutputProcess(QProcess *destination)
    self.uglySide.call(
        'ritual_ZN8QProcess24setStandardOutputProcessEPS_',
        self._addressOf(destination),
    )

  @overload(UnixProcessParameters)
  def setUnixProcessParameters(self, params: UnixProcessParameters) -> None:
    """
    Calls Qt's 'void QProcess::setUnixProcessParameters(const
    UnixProcessParameters &params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setUnixProcessParameters

    Parameters
    ----------

    params : UnixProcessParameters
      Passed on as a value: Qt reads the C++ QProcess::UnixProcessParameters,
      which stays Python's own.
    """
    #  void QProcess::setUnixProcessParameters(const UnixProcessParameters
    #      &params)
    self.uglySide.call(
        'ritual_ZN8QProcess24setUnixProcessParametersERKNS_21UnixProcessPar'
        'ametersE',
        self._valueOf(params),
    )

  @overload(UnixProcessFlags)
  def setUnixProcessParameters(self, flagsOnly: UnixProcessFlags) -> None:
    """
    Calls Qt's 'void QProcess::setUnixProcessParameters(UnixProcessFlags
    flagsOnly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setUnixProcessParameters

    Parameters
    ----------

    flagsOnly : UnixProcessFlags
      Passed on as its number.
    """
    #  void QProcess::setUnixProcessParameters(UnixProcessFlags flagsOnly)
    self.uglySide.call(
        'ritual_ZN8QProcess24setUnixProcessParametersE6QFlagsINS_15UnixProc'
        'essFlagEE',
        flagsOnly.value,
    )

  @overload(str)
  def setWorkingDirectory(self, dir: str) -> None:
    """
    Calls Qt's 'void QProcess::setWorkingDirectory(const QString &dir)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setWorkingDirectory

    Parameters
    ----------

    dir : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QProcess::setWorkingDirectory(const QString &dir)
    self.uglySide.call(
        'ritual_ZN8QProcess19setWorkingDirectoryERK7QString', dir,
    )

  @overload(QStringList)
  def setEnvironment(self, environment: QStringList) -> None:
    """
    Calls Qt's 'void QProcess::setEnvironment(const QStringList
    &environment)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setEnvironment

    Parameters
    ----------

    environment : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QProcess::setEnvironment(const QStringList &environment)
    self.uglySide.call(
        'ritual_ZN8QProcess14setEnvironmentERK5QListI7QStringE',
        self._valueOf(environment),
    )

  @overload(QProcessEnvironment)
  def setProcessEnvironment(self, environment: QProcessEnvironment) -> None:
    """
    Calls Qt's 'void QProcess::setProcessEnvironment(const
    QProcessEnvironment &environment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setProcessEnvironment

    Parameters
    ----------

    environment : QProcessEnvironment
      Passed on as a value: Qt reads the C++ QProcessEnvironment, which stays
      Python's own.
    """
    #  void QProcess::setProcessEnvironment(const QProcessEnvironment
    #      &environment)
    self.uglySide.call(
        'ritual_ZN8QProcess21setProcessEnvironmentERK19QProcessEnvironment',
        self._valueOf(environment),
    )

  @overload(ProcessState)
  def setProcessState(self, state: ProcessState) -> None:
    """
    Calls Qt's 'void QProcess::setProcessState(ProcessState state)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setProcessState

    Parameters
    ----------

    state : ProcessState
      Passed on as its number.
    """
    #  void QProcess::setProcessState(ProcessState state)
    self.uglySide.call(
        'ritual_ZN8QProcess15setProcessStateENS_12ProcessStateE',
        state.value,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QProcess::QProcess(QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#QProcess

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QProcess::QProcess(QObject *parent)
    self._noteCreation(QProcess, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QProcessC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(str)
  @overload(str, QStringList)
  @overload(str, QStringList, QIODeviceBase.OpenMode)
  def start(
      self,
      program: str,
      arguments: Optional[QStringList] = None,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'void QProcess::start(const QString &program, const
    QStringList &arguments, OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#start

    Parameters
    ----------

    program : str
      Passed on as it is: a QString is made of it for the call.

    arguments : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  void QProcess::start(const QString &program, const QStringList
    #      &arguments, OpenMode mode)
    if arguments is None:
      arguments = QStringList()
    self.uglySide.call(
        'ritual_ZN8QProcess5startERK7QStringRK5QListIS0_E6QFlagsIN13QIODevi'
        'ceBase12OpenModeFlagEE',
        program, self._valueOf(arguments), mode.value,
    )

  @overload()
  @overload(QIODeviceBase.OpenMode)
  def start(
      self,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'void QProcess::start(OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#start

    Parameters
    ----------

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  void QProcess::start(OpenMode mode)
    self.uglySide.call(
        'ritual_ZN8QProcess5startE6QFlagsIN13QIODeviceBase12OpenModeFlagEE',
        mode.value,
    )

  @overload(str)
  @overload(str, QIODeviceBase.OpenMode)
  def startCommand(
      self,
      command: str,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'void QProcess::startCommand(const QString &command, OpenMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#startCommand

    Parameters
    ----------

    command : str
      Passed on as it is: a QString is made of it for the call.

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  void QProcess::startCommand(const QString &command, OpenMode mode)
    self.uglySide.call(
        'ritual_ZN8QProcess12startCommandERK7QString6QFlagsIN13QIODeviceBas'
        'e12OpenModeFlagEE',
        command, mode.value,
    )

  @overload()
  def startDetached(self) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QProcess::startDetached(qint64 *pid)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#startDetached

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'pid'.
    """
    #  bool QProcess::startDetached(qint64 *pid)
    pid = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN8QProcess13startDetachedEPx', ctypes.addressof(pid),
    )
    return given, pid.value

  @staticmethod
  @overload(str)
  @overload(str, QStringList)
  @overload(str, QStringList, str)
  def startDetached(
      program: str,
      arguments: Optional[QStringList] = None,
      workingDirectory: str = '',
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QProcess::startDetached(const QString &program, const
    QStringList &arguments, const QString &workingDirectory, qint64 *pid)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#startDetached

    Parameters
    ----------

    program : str
      Passed on as it is: a QString is made of it for the call.

    arguments : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    workingDirectory : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'pid'.
    """
    #  bool QProcess::startDetached(const QString &program, const QStringList
    #      &arguments, const QString &workingDirectory, qint64 *pid)
    if arguments is None:
      arguments = QStringList()
    pid = ctypes.c_longlong()
    given = Rituals.callFrom(
        'QtCore',
        'ritual_ZN8QProcess13startDetachedERK7QStringRK5QListIS0_ES2_Px',
        program, CuteMixin._valueOf(arguments), workingDirectory,
        ctypes.addressof(pid),
    )
    return given, pid.value

  @overload(str)
  @overload(str, QStringList)
  @overload(str, QStringList, str)
  def startDetached(
      self,
      *args: object,
      **kwargs: object,
  ) -> Tuple[bool, int]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QProcess.startDetached(...)', which
    calls Qt's 'static bool QProcess::startDetached(const QString &program,
    const QStringList &arguments, const QString &workingDirectory, qint64
    *pid)'.
    """
    return QProcess.startDetached(*args, **kwargs)

  @overload()
  @overload(QIODeviceBase.OpenMode)
  def open(
      self,
      mode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> bool:
    """
    Calls Qt's 'bool QProcess::open(OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#open

    Parameters
    ----------

    mode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  bool QProcess::open(OpenMode mode)
    ritual = (
        'ritual_ZN8QProcess4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8QProcess4openE6QFlagsIN13QIODeviceBase12OpenModeFl'
          'agEE')
    return self.uglySide.call(ritual, mode.value)

  @overload(ProcessChannel)
  def closeReadChannel(self, channel: ProcessChannel) -> None:
    """
    Calls Qt's 'void QProcess::closeReadChannel(ProcessChannel channel)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#closeReadChannel

    Parameters
    ----------

    channel : ProcessChannel
      Passed on as its number.
    """
    #  void QProcess::closeReadChannel(ProcessChannel channel)
    self.uglySide.call(
        'ritual_ZN8QProcess16closeReadChannelENS_14ProcessChannelE',
        channel.value,
    )

  def closeWriteChannel(self) -> None:
    """
    Calls Qt's 'void QProcess::closeWriteChannel()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#closeWriteChannel
    """
    #  void QProcess::closeWriteChannel()
    self.uglySide.call('ritual_ZN8QProcess17closeWriteChannelEv')

  @overload(str)
  @overload(NoneType)
  @overload(str, int)
  @overload(NoneType, int)
  def failChildProcessModifier(
      self,
      description: Optional[str],
      error: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QProcess::failChildProcessModifier(const char
    *description, int error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#failChildProcessModifier

    Parameters
    ----------

    description : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    error : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QProcess::failChildProcessModifier(const char *description, int
    #      error)
    self.uglySide.call(
        'ritual_ZN8QProcess24failChildProcessModifierEPKci',
        self._bytesOf(description), error,
    )

  @overload()
  @overload(int)
  def waitForStarted(self, msecs: int = 30000) -> bool:
    """
    Calls Qt's 'bool QProcess::waitForStarted(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#waitForStarted

    Parameters
    ----------

    msecs : int
      Passed on as it is. May be left out, as in Qt: it is then 30000.
    """
    #  bool QProcess::waitForStarted(int msecs)
    return self.uglySide.call('ritual_ZN8QProcess14waitForStartedEi', msecs)

  @overload()
  @overload(int)
  def waitForReadyRead(self, msecs: int = 30000) -> bool:
    """
    Calls Qt's 'bool QProcess::waitForReadyRead(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#waitForReadyRead

    Parameters
    ----------

    msecs : int
      Passed on as it is. May be left out, as in Qt: it is then 30000.
    """
    #  bool QProcess::waitForReadyRead(int msecs)
    ritual = 'ritual_ZN8QProcess16waitForReadyReadEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess16waitForReadyReadEi'
    return self.uglySide.call(ritual, msecs)

  @overload()
  @overload(int)
  def waitForBytesWritten(self, msecs: int = 30000) -> bool:
    """
    Calls Qt's 'bool QProcess::waitForBytesWritten(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#waitForBytesWritten

    Parameters
    ----------

    msecs : int
      Passed on as it is. May be left out, as in Qt: it is then 30000.
    """
    #  bool QProcess::waitForBytesWritten(int msecs)
    ritual = 'ritual_ZN8QProcess19waitForBytesWrittenEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess19waitForBytesWrittenEi'
    return self.uglySide.call(ritual, msecs)

  @overload()
  @overload(int)
  def waitForFinished(self, msecs: int = 30000) -> bool:
    """
    Calls Qt's 'bool QProcess::waitForFinished(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#waitForFinished

    Parameters
    ----------

    msecs : int
      Passed on as it is. May be left out, as in Qt: it is then 30000.
    """
    #  bool QProcess::waitForFinished(int msecs)
    return self.uglySide.call('ritual_ZN8QProcess15waitForFinishedEi', msecs)

  def readAllStandardOutput(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QProcess::readAllStandardOutput()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#readAllStandardOutput

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QProcess::readAllStandardOutput()
    address = self.uglySide.call(
        'ritual_ZN8QProcess21readAllStandardOutputEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def readAllStandardError(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QProcess::readAllStandardError()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#readAllStandardError

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QProcess::readAllStandardError()
    address = self.uglySide.call(
        'ritual_ZN8QProcess20readAllStandardErrorEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def close(self) -> None:
    """
    Calls Qt's 'void QProcess::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#close
    """
    #  void QProcess::close()
    ritual = 'ritual_ZN8QProcess5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess5closeEv'
    self.uglySide.call(ritual)

  def terminate(self) -> None:
    """
    Calls Qt's 'void QProcess::terminate()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#terminate
    """
    #  void QProcess::terminate()
    self.uglySide.call('ritual_ZN8QProcess9terminateEv')

  def kill(self) -> None:
    """
    Calls Qt's 'void QProcess::kill()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#kill
    """
    #  void QProcess::kill()
    self.uglySide.call('ritual_ZN8QProcess4killEv')

  def started(self) -> None:
    """
    Calls Qt's 'void QProcess::started(QPrivateSignal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#started
    """
    #  void QProcess::started(QPrivateSignal a0)
    self.uglySide.call('ritual_ZN8QProcess7startedENS_14QPrivateSignalE')

  @overload(int)
  @overload(int, ExitStatus)
  def finished(
      self,
      exitCode: int,
      exitStatus: ExitStatus = ExitStatus.NormalExit,
  ) -> None:
    """
    Calls Qt's 'void QProcess::finished(int exitCode, QProcess::ExitStatus
    exitStatus)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#finished

    Parameters
    ----------

    exitCode : int
      Passed on as it is.

    exitStatus : ExitStatus
      Passed on as its number. May be left out, as in Qt: it is then
      ExitStatus.NormalExit.
    """
    #  void QProcess::finished(int exitCode, QProcess::ExitStatus exitStatus)
    self.uglySide.call(
        'ritual_ZN8QProcess8finishedEiNS_10ExitStatusE',
        exitCode, exitStatus.value,
    )

  @overload(ProcessError)
  def errorOccurred(self, error: ProcessError) -> None:
    """
    Calls Qt's 'void QProcess::errorOccurred(QProcess::ProcessError error)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#errorOccurred

    Parameters
    ----------

    error : ProcessError
      Passed on as its number.
    """
    #  void QProcess::errorOccurred(QProcess::ProcessError error)
    self.uglySide.call(
        'ritual_ZN8QProcess13errorOccurredENS_12ProcessErrorE', error.value,
    )

  @overload(ProcessState)
  def stateChanged(self, state: ProcessState) -> None:
    """
    Calls Qt's 'void QProcess::stateChanged(QProcess::ProcessState state,
    QPrivateSignal a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#stateChanged

    Parameters
    ----------

    state : ProcessState
      Passed on as its number.
    """
    #  void QProcess::stateChanged(QProcess::ProcessState state,
    #      QPrivateSignal a1)
    self.uglySide.call(
        'ritual_ZN8QProcess12stateChangedENS_12ProcessStateENS_14QPrivateSi'
        'gnalE',
        state.value,
    )

  def readyReadStandardOutput(self) -> None:
    """
    Calls Qt's 'void QProcess::readyReadStandardOutput(QPrivateSignal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#readyReadStandardOutput
    """
    #  void QProcess::readyReadStandardOutput(QPrivateSignal a0)
    self.uglySide.call(
        'ritual_ZN8QProcess23readyReadStandardOutputENS_14QPrivateSignalE',
    )

  def readyReadStandardError(self) -> None:
    """
    Calls Qt's 'void QProcess::readyReadStandardError(QPrivateSignal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#readyReadStandardError
    """
    #  void QProcess::readyReadStandardError(QPrivateSignal a0)
    self.uglySide.call(
        'ritual_ZN8QProcess22readyReadStandardErrorENS_14QPrivateSignalE',
    )

  @overload(object, int)
  def readData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QProcess::readData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.
    """
    #  qint64 QProcess::readData(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN8QProcess8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess8readDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QProcess::writeData(const char *data, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QProcess::writeData(const char *data, qint64 len)
    ritual = 'ritual_ZN8QProcess9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))

  def d_func(self) -> Optional[QProcessPrivate]:
    """
    Calls Qt's 'QProcessPrivate *QProcess::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#d_func

    Returns
    -------

    Optional[QProcessPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QProcessPrivate *QProcess::d_func()
    address = self.uglySide.call('ritual_ZN8QProcess6d_funcEv')
    from . import QProcessPrivate
    return QProcessPrivate._cuteAt(address)

  def setupChildProcess(self) -> Use_setChildProcessModifier_Instead:
    """
    Calls Qt's 'Use_setChildProcessModifier_Instead
    QProcess::setupChildProcess()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocess.html#setupChildProcess

    Returns
    -------

    Use_setChildProcessModifier_Instead
      A new cute QProcess::Use_setChildProcessModifier_Instead around the
      copy Qt gave back. Python owns it.
    """
    #  Use_setChildProcessModifier_Instead QProcess::setupChildProcess()
    ritual = 'ritual_ZN8QProcess17setupChildProcessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QProcess17setupChildProcessEv'
    address = self.uglySide.call(ritual)
    return QProcess.Use_setChildProcessModifier_Instead._cuteOwning(address)

  @staticmethod
  def childProcessModifier(*__, **_) -> Never:
    """
    Qt's 'std::function<void ()> QProcess::childProcessModifier() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QProcess.childProcessModifier' has no cute function yet. Qt's "
        "'std::function<void ()> QProcess::childProcessModifier() const': "
        "gives a type Python has no way to take yet.")

  @overload(object)
  def setChildProcessModifier(
      self,
      modifier: Optional[Callable[[], Any]],
  ) -> None:
    """
    Has a function of Python run in the child process before the program
    starts, as Qt's 'void QProcess::setChildProcessModifier(const
    std::function<void ()> &modifier)' does with a function of C++:
    'process.setChildProcessModifier(os.setsid)'; None takes it away.
    Written by hand: a ritual written by hand hands Qt a functor of C++
    that calls the function of Python. Qt has this on Linux and macOS
    only; elsewhere the call raises 'NotImplementedError', as the ritual
    is not there.

    Qt calls the function with nothing, in the child, after fork() and
    before the program is started (by exec), as Python's 'subprocess'
    calls its 'preexec_fn', and with the same care: the child is a copy
    of this process with only the thread that started it, so a thread of
    Python holding Python's lock at that moment leaves the child waiting
    for ever; and with 'UnixProcessFlag.UseVFork' the child would share
    the memory of this process, where no Python may run, so that flag
    is not to be set with a function of Python. What the function
    changes stays in the child: what it gives back is not used.

    What it raises cannot come back as itself, as it is raised in the
    other process. Its name and text are handed to Qt's
    'failChildProcessModifier', which Qt offers a modifier that fails:
    the program is not started, and this process hears of it as the
    process failing to start, 'ProcessError.FailedToStart', with
    "Child process modifier reported error: ValueError: ..." in
    'errorString'.

    Qt keeps the function's functor until another function or None is
    set or the C++ QProcess goes, and Python holds the function exactly
    as long.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocess.html#setChildProcessModifier

    Parameters
    ----------

    modifier : Optional[Callable[[], Any]]
      The function, called with nothing; or None for none, C++'s empty
      std::function.

    Raises
    ------

    TypeException
      'modifier' is neither None nor a callable. Nothing reaches C++
      then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import itertools
    from collections.abc import Callable as CallableType
    if modifier is not None and not callable(modifier):
      raise TypeException('modifier', modifier, CallableType)
    state = globals().get('__child_process_modifiers__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function of each functor Qt keeps, by its key, the two
      #  functions of C every such functor calls, and the next key.
      waiting = dict()

      def call(key: int, what: int, room: int) -> bool:
        """Runs the function under 'key', for Qt, in the child process.
        What it raises is written at 'what', at most 'room' bytes of
        UTF-8, and True given back: Qt is to report it."""
        try:
          waiting[key]()
          return False
        except BaseException as exception:
          try:
            text = '%s: %s' % (type(exception).__name__, exception)
          except BaseException:
            text = type(exception).__name__
          told = text.encode('utf-8', 'replace')[:room]
          ctypes.memmove(what, told, len(told))
          return True

      def drop(key: int) -> None:
        """Lets go of the function of a functor Qt removes."""
        waiting.pop(key, None)

      callShape = ctypes.CFUNCTYPE(
          ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t)
      dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (waiting, callShape(call), dropShape(drop),
               itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__child_process_modifiers__', state)
    waiting, call, drop, keys = state
    if modifier is None:
      #  void QProcess::setChildProcessModifier(const std::function<void
      #      ()> &modifier), with the empty std::function
      self.uglySide.call(
          'ritual_cute_process_set_child_process_modifier',
          None, None, None,
      )
      return
    key = next(keys)
    waiting[key] = modifier
    try:
      #  void QProcess::setChildProcessModifier(const std::function<void
      #      ()> &modifier)
      self.uglySide.call(
          'ritual_cute_process_set_child_process_modifier',
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key,
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise
