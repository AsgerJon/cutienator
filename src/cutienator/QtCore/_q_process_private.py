"""
QProcessPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QProcessPrivate to be private: it declares the class in a header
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
from . import QIODevicePrivate, QProcess, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QProcessEnvironmentPrivate

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProcessPrivate(QIODevicePrivate):
  """
  The cute side of Qt's QProcessPrivate: a plain Python object standing in
  front of one C++ QProcessPrivate.

  It is built on the cute 'QIODevicePrivate', as Qt's QProcessPrivate is
  built on Qt's QIODevicePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QProcessPrivate that has a ritual and that Python
  can call so far, 5 names in all: 'q_func', 'commitChannels', 'setError',
  'setErrorAndEmit', 'environmentPrivate'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QProcessPrivate that Python
  can read are attributes, 18 in all: 'stdinChannel', 'stdoutChannel',
  'stderrChannel', 'program', 'arguments', 'workingDirectory', 'environment',
  'stateNotifier', 'pid', 'forkfd', 'exitCode', 'processState', 'exitStatus',
  'processError', 'processChannelMode', 'inputChannelMode',
  'emittedReadyRead', 'emittedBytesWritten'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QProcess *QProcessPrivate::q_func() const': takes in Python
    what 'QProcess *QProcessPrivate::q_func()' takes.
  - Qt's 'QProcessPrivate::~QProcessPrivate()': the destructor: Python never
    removes a C++ QProcessPrivate.

  What has no ritual
  ------------------

  29 of the 37 functions Qt declares: 15 cannot be called and cannot be
  called through the meta-object and cannot be copied; 13 leans on
  'QProcessPrivate; 1 Qt's library has no name for it, and its code in Qt's
  source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QProcessPrivate is created at the first use, not by
    'QProcessPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProcessPrivate.
  - Each name of Qt's QProcessPrivate that has no cute function yet,
    '_q_canReadStandardError', '_q_canReadStandardOutput', '_q_canWrite',
    '_q_processDied', '_q_startupNotification', 'bytesAvailableInChannel',
    'cleanup', 'closeChannel', 'closeChannels', 'closeWriteChannel',
    'destroyPipe', 'killProcess', 'openChannel', 'openChannels',
    'openChannelsForDetached', 'processFinished', 'processStarted',
    'readFromChannel', 'start', 'startDetached', 'startProcess',
    'terminateProcess', 'tryReadFromChannel', 'waitForBytesWritten',
    'waitForDeadChild', 'waitForFinished', 'waitForReadyRead',
    'waitForStarted', 'writeToStdin', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QProcessPrivate, each a class in here as in
  #  C++.

  class Channel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QProcessPrivate::Channel: a plain Python object
    standing in front of one C++ QProcessPrivate::Channel.

    C++ hands a QProcessPrivate::Channel around as a copy, so every C++
    QProcessPrivate::Channel behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QProcessPrivate::Channel that has a ritual and
    that Python can call so far, 3 names in all: 'clear', 'pipeTo',
    'pipeFrom'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QProcessPrivate::Channel that Python can read are
    attributes, 6 in all: 'file', 'process', 'notifier', 'type', 'closed',
    'append'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Channel &QProcessPrivate::Channel::operator=(const QString
      &fileName)': assignment: Python binds a name and has no operator for
      it.
    - Qt's 'QProcessPrivate::Channel::~Channel()': the destructor: Python
      removes its C++ QProcessPrivate::Channel by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QProcessPrivate::Channel is created at the first use, not by
      'QProcessPrivate::Channel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QProcessPrivate::Channel back gives a copy the
      ritual made for Python, in a new cute QProcessPrivate::Channel.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QProcessPrivate = WAIT['QProcessPrivate']

    #  The enums Qt writes inside QProcessPrivate::Channel, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class ProcessChannelType(CuteNum):
      """
      The enum 'QProcessPrivate::Channel::ProcessChannelType' of Qt, with the
      4 names Qt gives in it.
      """

      Normal = Kee[int](0)
      PipeSource = Kee[int](1)
      PipeSink = Kee[int](2)
      Redirect = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QProcessPrivate::Channel'

    #  Qt's '~QProcessPrivate::Channel()'. Naming it makes this a value
    #  class: Python owns every C++ QProcessPrivate::Channel behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QProcessPrivate7ChannelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QProcessPrivate::Channel, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    file = Field()
    process = Field()
    notifier = Field()
    type = Field()
    closed = Field()
    append = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @file.GET
    def _getFile(self) -> str:
      """
      Reads Qt's data member 'QString QProcessPrivate::Channel::file'.
      """
      #  reads the data member QString QProcessPrivate::Channel::file
      return self.uglySide.call('ritual_get_15QProcessPrivate7Channel4file')

    @process.GET
    def _getProcess(self) -> Optional[QProcessPrivate]:
      """
      Reads Qt's data member 'QProcessPrivate *
      QProcessPrivate::Channel::process'.
      """
      #  reads the data member QProcessPrivate *
      #      QProcessPrivate::Channel::process
      address = self.uglySide.call(
          'ritual_get_15QProcessPrivate7Channel7process',
      )
      return QProcessPrivate._cuteAt(address)

    @notifier.GET
    def _getNotifier(self) -> Optional[QSocketNotifier]:
      """
      Reads Qt's data member 'QSocketNotifier *
      QProcessPrivate::Channel::notifier'.
      """
      #  reads the data member QSocketNotifier *
      #      QProcessPrivate::Channel::notifier
      address = self.uglySide.call(
          'ritual_get_15QProcessPrivate7Channel8notifier',
      )
      from . import QSocketNotifier
      return QSocketNotifier._cuteAt(address)

    @type.GET
    def _getType(self) -> ProcessChannelType:
      """
      Reads Qt's data member 'QProcessPrivate::Channel::ProcessChannelType
      QProcessPrivate::Channel::type'.
      """
      #  reads the data member ProcessChannelType
      #      QProcessPrivate::Channel::type
      return QProcessPrivate.Channel.ProcessChannelType(self.uglySide.call(
          'ritual_get_15QProcessPrivate7Channel4type',
      ))

    @closed.GET
    def _getClosed(self) -> bool:
      """
      Reads Qt's data member 'bool QProcessPrivate::Channel::closed'.
      """
      #  reads the data member bool QProcessPrivate::Channel::closed
      return self.uglySide.call(
          'ritual_get_15QProcessPrivate7Channel6closed',
      )

    @append.GET
    def _getAppend(self) -> bool:
      """
      Reads Qt's data member 'bool QProcessPrivate::Channel::append'.
      """
      #  reads the data member bool QProcessPrivate::Channel::append
      return self.uglySide.call(
          'ritual_get_15QProcessPrivate7Channel6append',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @file.SET
    def _setFile(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QProcessPrivate::Channel::file'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('file', value, str)
      #  writes the data member QString QProcessPrivate::Channel::file
      self.uglySide.call('ritual_set_15QProcessPrivate7Channel4file', value)

    @process.SET
    def _setProcess(self, value: QProcessPrivate) -> None:
      """
      Writes Qt's data member 'QProcessPrivate *
      QProcessPrivate::Channel::process'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, (QProcessPrivate, NoneType)):
        raise TypeException('process', value, QProcessPrivate, NoneType)
      #  writes the data member QProcessPrivate *
      #      QProcessPrivate::Channel::process
      self.uglySide.call(
          'ritual_set_15QProcessPrivate7Channel7process',
          self._addressOf(value),
      )

    @notifier.SET
    def _setNotifier(self, value: QSocketNotifier) -> None:
      """
      Writes Qt's data member 'QSocketNotifier *
      QProcessPrivate::Channel::notifier'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QSocketNotifier
      if not isinstance(value, (QSocketNotifier, NoneType)):
        raise TypeException('notifier', value, QSocketNotifier, NoneType)
      #  writes the data member QSocketNotifier *
      #      QProcessPrivate::Channel::notifier
      self.uglySide.call(
          'ritual_set_15QProcessPrivate7Channel8notifier',
          self._addressOf(value),
      )

    @type.SET
    def _setType(self, value: ProcessChannelType) -> None:
      """
      Writes Qt's data member 'QProcessPrivate::Channel::ProcessChannelType
      QProcessPrivate::Channel::type'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QProcessPrivate.Channel.ProcessChannelType):
        raise TypeException(
            'type', value, QProcessPrivate.Channel.ProcessChannelType)
      #  writes the data member ProcessChannelType
      #      QProcessPrivate::Channel::type
      self.uglySide.call(
          'ritual_set_15QProcessPrivate7Channel4type', value.value,
      )

    @closed.SET
    def _setClosed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QProcessPrivate::Channel::closed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('closed', value, bool)
      #  writes the data member bool QProcessPrivate::Channel::closed
      self.uglySide.call(
          'ritual_set_15QProcessPrivate7Channel6closed', value,
      )

    @append.SET
    def _setAppend(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QProcessPrivate::Channel::append'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('append', value, bool)
      #  writes the data member bool QProcessPrivate::Channel::append
      self.uglySide.call(
          'ritual_set_15QProcessPrivate7Channel6append', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Channel:
      """
      Gives a new QProcessPrivate::Channel made by Qt's copy constructor: a
      C++ QProcessPrivate::Channel of its own, which Python owns, holding
      what this one holds.
      """
      return QProcessPrivate.Channel(self)

    def __deepcopy__(self, memo: dict) -> Channel:
      """As '__copy__': C++ copies a QProcessPrivate::Channel whole."""
      return QProcessPrivate.Channel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QProcessPrivate::Channel::Channel()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-channel.html#Channel
      """
      #  QProcessPrivate::Channel::Channel()
      self._noteCreation(QProcessPrivate.Channel, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QProcessPrivate7ChannelC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QProcessPrivate.Channel) -> None:
      """
      Notes what was given, for Qt's 'QProcessPrivate::Channel::Channel(const
      QProcessPrivate::Channel &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-channel.html#Channel

      Parameters
      ----------

      other : QProcessPrivate.Channel
        Passed on as a value: Qt reads the C++ QProcessPrivate::Channel,
        which stays Python's own.
      """
      #  QProcessPrivate::Channel::Channel(const QProcessPrivate::Channel
      #      &other)
      self._noteCreation(QProcessPrivate.Channel, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QProcessPrivate7ChannelC1ERKS0_',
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

    def clear(self) -> None:
      """
      Calls Qt's 'void QProcessPrivate::Channel::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-channel.html#clear
      """
      #  void QProcessPrivate::Channel::clear()
      self.uglySide.call('ritual_ZN15QProcessPrivate7Channel5clearEv')

    @overload(QProcessPrivate)
    @overload(NoneType)
    def pipeTo(self, other: Optional[QProcessPrivate]) -> None:
      """
      Calls Qt's 'void QProcessPrivate::Channel::pipeTo(QProcessPrivate
      *other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-channel.html#pipeTo

      Parameters
      ----------

      other : Optional[QProcessPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QProcessPrivate::Channel::pipeTo(QProcessPrivate *other)
      self.uglySide.call(
          'ritual_ZN15QProcessPrivate7Channel6pipeToEPS_',
          self._addressOf(other),
      )

    @overload(QProcessPrivate)
    @overload(NoneType)
    def pipeFrom(self, other: Optional[QProcessPrivate]) -> None:
      """
      Calls Qt's 'void QProcessPrivate::Channel::pipeFrom(QProcessPrivate
      *other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-channel.html#pipeFrom

      Parameters
      ----------

      other : Optional[QProcessPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QProcessPrivate::Channel::pipeFrom(QProcessPrivate *other)
      self.uglySide.call(
          'ritual_ZN15QProcessPrivate7Channel8pipeFromEPS_',
          self._addressOf(other),
      )

  class UnixExtras(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QProcessPrivate::UnixExtras: a plain Python object
    standing in front of one C++ QProcessPrivate::UnixExtras.

    C++ hands a QProcessPrivate::UnixExtras around as a copy, so every C++
    QProcessPrivate::UnixExtras behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QProcessPrivate::UnixExtras yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QProcessPrivate::UnixExtras that Python can read are attributes, 1 in
    all: 'processParameters'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QProcessPrivate::UnixExtras::~UnixExtras()': the destructor:
      Python removes its C++ QProcessPrivate::UnixExtras by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QProcessPrivate::UnixExtras is created at the first use, not by
      'QProcessPrivate::UnixExtras(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QProcessPrivate::UnixExtras back gives a copy the
      ritual made for Python, in a new cute QProcessPrivate::UnixExtras.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QProcessPrivate::UnixExtras'

    #  Qt's '~QProcessPrivate::UnixExtras()'. Naming it makes this a value
    #  class: Python owns every C++ QProcessPrivate::UnixExtras behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QProcessPrivate10UnixExtrasD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QProcessPrivate::UnixExtras, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    processParameters = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @processParameters.GET
    def _getProcessParameters(self) -> QProcess.UnixProcessParameters:
      """
      Reads Qt's data member 'QProcess::UnixProcessParameters
      QProcessPrivate::UnixExtras::processParameters' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QProcessPrivate::UnixExtras. It keeps this object alive while it is
      held.
      """
      #  reads the data member QProcess::UnixProcessParameters
      #      QProcessPrivate::UnixExtras::processParameters
      address = self.uglySide.call(
          'ritual_get_15QProcessPrivate10UnixExtras17processParameters',
      )
      return QProcess.UnixProcessParameters._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @processParameters.SET
    def _setProcessParameters(
        self,
        value: QProcess.UnixProcessParameters,
    ) -> None:
      """
      Writes Qt's data member 'QProcess::UnixProcessParameters
      QProcessPrivate::UnixExtras::processParameters'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QProcess.UnixProcessParameters):
        raise TypeException(
            'processParameters', value, QProcess.UnixProcessParameters)
      #  writes the data member QProcess::UnixProcessParameters
      #      QProcessPrivate::UnixExtras::processParameters
      self.uglySide.call(
          'ritual_set_15QProcessPrivate10UnixExtras17processParameters',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UnixExtras:
      """
      Gives a new QProcessPrivate::UnixExtras made by Qt's copy constructor:
      a C++ QProcessPrivate::UnixExtras of its own, which Python owns,
      holding what this one holds.
      """
      return QProcessPrivate.UnixExtras(self)

    def __deepcopy__(self, memo: dict) -> UnixExtras:
      """As '__copy__': C++ copies a QProcessPrivate::UnixExtras whole."""
      return QProcessPrivate.UnixExtras(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QProcessPrivate::UnixExtras::UnixExtras()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-unixextras.html#UnixExtras
      """
      #  QProcessPrivate::UnixExtras::UnixExtras()
      self._noteCreation(
          QProcessPrivate.UnixExtras, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QProcessPrivate10UnixExtrasC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QProcessPrivate.UnixExtras) -> None:
      """
      Notes what was given, for Qt's
      'QProcessPrivate::UnixExtras::UnixExtras(const
      QProcessPrivate::UnixExtras &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprocessprivate-unixextras.html#UnixExtras

      Parameters
      ----------

      other : QProcessPrivate.UnixExtras
        Passed on as a value: Qt reads the C++ QProcessPrivate::UnixExtras,
        which stays Python's own.
      """
      #  QProcessPrivate::UnixExtras::UnixExtras(const
      #      QProcessPrivate::UnixExtras &other)
      self._noteCreation(
          QProcessPrivate.UnixExtras, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QProcessPrivate10UnixExtrasC1ERKS0_',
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
  __qt_class__ = 'QProcessPrivate'

  #  A C++ QProcessPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QProcessPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QProcessPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  stdinChannel = Field()
  stdoutChannel = Field()
  stderrChannel = Field()
  program = Field()
  arguments = Field()
  workingDirectory = Field()
  environment = Field()
  stateNotifier = Field()
  pid = Field()
  forkfd = Field()
  exitCode = Field()
  processState = Field()
  exitStatus = Field()
  processError = Field()
  processChannelMode = Field()
  inputChannelMode = Field()
  emittedReadyRead = Field()
  emittedBytesWritten = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stdinChannel.GET
  def _getStdinChannel(self) -> Channel:
    """
    Reads Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stdinChannel' in place: what it gives stands for the
    member itself, and a change made through it changes this QProcessPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member Channel QProcessPrivate::stdinChannel
    address = self.uglySide.call(
        'ritual_get_15QProcessPrivate12stdinChannel',
    )
    return QProcessPrivate.Channel._cuteInside(address, self)

  @stdoutChannel.GET
  def _getStdoutChannel(self) -> Channel:
    """
    Reads Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stdoutChannel' in place: what it gives stands for the
    member itself, and a change made through it changes this QProcessPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member Channel QProcessPrivate::stdoutChannel
    address = self.uglySide.call(
        'ritual_get_15QProcessPrivate13stdoutChannel',
    )
    return QProcessPrivate.Channel._cuteInside(address, self)

  @stderrChannel.GET
  def _getStderrChannel(self) -> Channel:
    """
    Reads Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stderrChannel' in place: what it gives stands for the
    member itself, and a change made through it changes this QProcessPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member Channel QProcessPrivate::stderrChannel
    address = self.uglySide.call(
        'ritual_get_15QProcessPrivate13stderrChannel',
    )
    return QProcessPrivate.Channel._cuteInside(address, self)

  @program.GET
  def _getProgram(self) -> str:
    """
    Reads Qt's data member 'QString QProcessPrivate::program'.
    """
    #  reads the data member QString QProcessPrivate::program
    return self.uglySide.call('ritual_get_15QProcessPrivate7program')

  @arguments.GET
  def _getArguments(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QProcessPrivate::arguments' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QProcessPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QProcessPrivate::arguments
    address = self.uglySide.call('ritual_get_15QProcessPrivate9arguments')
    return QStringList._cuteInside(address, self)

  @workingDirectory.GET
  def _getWorkingDirectory(self) -> str:
    """
    Reads Qt's data member 'QString QProcessPrivate::workingDirectory'.
    """
    #  reads the data member QString QProcessPrivate::workingDirectory
    return self.uglySide.call(
        'ritual_get_15QProcessPrivate16workingDirectory',
    )

  @environment.GET
  def _getEnvironment(self) -> QProcessEnvironment:
    """
    Reads Qt's data member 'QProcessEnvironment QProcessPrivate::environment'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QProcessPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QProcessEnvironment QProcessPrivate::environment
    address = self.uglySide.call('ritual_get_15QProcessPrivate11environment')
    from . import QProcessEnvironment
    return QProcessEnvironment._cuteInside(address, self)

  @stateNotifier.GET
  def _getStateNotifier(self) -> Optional[QSocketNotifier]:
    """
    Reads Qt's data member 'QSocketNotifier *
    QProcessPrivate::stateNotifier'.
    """
    #  reads the data member QSocketNotifier * QProcessPrivate::stateNotifier
    address = self.uglySide.call(
        'ritual_get_15QProcessPrivate13stateNotifier',
    )
    from . import QSocketNotifier
    return QSocketNotifier._cuteAt(address)

  @pid.GET
  def _getPid(self) -> int:
    """
    Reads Qt's data member 'pid_t QProcessPrivate::pid'.
    """
    #  reads the data member pid_t QProcessPrivate::pid
    return self.uglySide.call('ritual_get_15QProcessPrivate3pid')

  @forkfd.GET
  def _getForkfd(self) -> int:
    """
    Reads Qt's data member 'int QProcessPrivate::forkfd'.
    """
    #  reads the data member int QProcessPrivate::forkfd
    return self.uglySide.call('ritual_get_15QProcessPrivate6forkfd')

  @exitCode.GET
  def _getExitCode(self) -> int:
    """
    Reads Qt's data member 'int QProcessPrivate::exitCode'.
    """
    #  reads the data member int QProcessPrivate::exitCode
    return self.uglySide.call('ritual_get_15QProcessPrivate8exitCode')

  @processState.GET
  def _getProcessState(self) -> int:
    """
    Reads Qt's data member 'quint8 QProcessPrivate::processState'.
    """
    #  reads the data member quint8 QProcessPrivate::processState
    return self.uglySide.call('ritual_get_15QProcessPrivate12processState')

  @exitStatus.GET
  def _getExitStatus(self) -> int:
    """
    Reads Qt's data member 'quint8 QProcessPrivate::exitStatus'.
    """
    #  reads the data member quint8 QProcessPrivate::exitStatus
    return self.uglySide.call('ritual_get_15QProcessPrivate10exitStatus')

  @processError.GET
  def _getProcessError(self) -> int:
    """
    Reads Qt's data member 'quint8 QProcessPrivate::processError'.
    """
    #  reads the data member quint8 QProcessPrivate::processError
    return self.uglySide.call('ritual_get_15QProcessPrivate12processError')

  @processChannelMode.GET
  def _getProcessChannelMode(self) -> int:
    """
    Reads Qt's data member 'quint8 QProcessPrivate::processChannelMode'.
    """
    #  reads the data member quint8 QProcessPrivate::processChannelMode
    return self.uglySide.call(
        'ritual_get_15QProcessPrivate18processChannelMode',
    )

  @inputChannelMode.GET
  def _getInputChannelMode(self) -> int:
    """
    Reads Qt's data member 'quint8 QProcessPrivate::inputChannelMode'.
    """
    #  reads the data member quint8 QProcessPrivate::inputChannelMode
    return self.uglySide.call(
        'ritual_get_15QProcessPrivate16inputChannelMode',
    )

  @emittedReadyRead.GET
  def _getEmittedReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool QProcessPrivate::emittedReadyRead'.
    """
    #  reads the data member bool QProcessPrivate::emittedReadyRead
    return self.uglySide.call(
        'ritual_get_15QProcessPrivate16emittedReadyRead',
    )

  @emittedBytesWritten.GET
  def _getEmittedBytesWritten(self) -> bool:
    """
    Reads Qt's data member 'bool QProcessPrivate::emittedBytesWritten'.
    """
    #  reads the data member bool QProcessPrivate::emittedBytesWritten
    return self.uglySide.call(
        'ritual_get_15QProcessPrivate19emittedBytesWritten',
    )

  def environmentPrivate(self) -> Optional[QProcessEnvironmentPrivate]:
    """
    Calls Qt's 'const QProcessEnvironmentPrivate
    *QProcessPrivate::environmentPrivate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocessprivate.html#environmentPrivate

    Returns
    -------

    Optional[QProcessEnvironmentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QProcessEnvironmentPrivate
    #      *QProcessPrivate::environmentPrivate() const
    address = self.uglySide.call(
        'ritual_ZNK15QProcessPrivate18environmentPrivateEv',
    )
    from . import QProcessEnvironmentPrivate
    return QProcessEnvironmentPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stdinChannel.SET
  def _setStdinChannel(self, value: Channel) -> None:
    """
    Writes Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stdinChannel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QProcessPrivate.Channel):
      raise TypeException('stdinChannel', value, QProcessPrivate.Channel)
    #  writes the data member Channel QProcessPrivate::stdinChannel
    self.uglySide.call(
        'ritual_set_15QProcessPrivate12stdinChannel', self._valueOf(value),
    )

  @stdoutChannel.SET
  def _setStdoutChannel(self, value: Channel) -> None:
    """
    Writes Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stdoutChannel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QProcessPrivate.Channel):
      raise TypeException('stdoutChannel', value, QProcessPrivate.Channel)
    #  writes the data member Channel QProcessPrivate::stdoutChannel
    self.uglySide.call(
        'ritual_set_15QProcessPrivate13stdoutChannel', self._valueOf(value),
    )

  @stderrChannel.SET
  def _setStderrChannel(self, value: Channel) -> None:
    """
    Writes Qt's data member 'QProcessPrivate::Channel
    QProcessPrivate::stderrChannel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QProcessPrivate.Channel):
      raise TypeException('stderrChannel', value, QProcessPrivate.Channel)
    #  writes the data member Channel QProcessPrivate::stderrChannel
    self.uglySide.call(
        'ritual_set_15QProcessPrivate13stderrChannel', self._valueOf(value),
    )

  @program.SET
  def _setProgram(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QProcessPrivate::program'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('program', value, str)
    #  writes the data member QString QProcessPrivate::program
    self.uglySide.call('ritual_set_15QProcessPrivate7program', value)

  @arguments.SET
  def _setArguments(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QProcessPrivate::arguments'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('arguments', value, QStringList)
    #  writes the data member QStringList QProcessPrivate::arguments
    self.uglySide.call(
        'ritual_set_15QProcessPrivate9arguments', self._valueOf(value),
    )

  @workingDirectory.SET
  def _setWorkingDirectory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QProcessPrivate::workingDirectory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('workingDirectory', value, str)
    #  writes the data member QString QProcessPrivate::workingDirectory
    self.uglySide.call(
        'ritual_set_15QProcessPrivate16workingDirectory', value,
    )

  @environment.SET
  def _setEnvironment(self, value: QProcessEnvironment) -> None:
    """
    Writes Qt's data member 'QProcessEnvironment
    QProcessPrivate::environment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QProcessEnvironment
    if not isinstance(value, QProcessEnvironment):
      raise TypeException('environment', value, QProcessEnvironment)
    #  writes the data member QProcessEnvironment
    #      QProcessPrivate::environment
    self.uglySide.call(
        'ritual_set_15QProcessPrivate11environment', self._valueOf(value),
    )

  @stateNotifier.SET
  def _setStateNotifier(self, value: QSocketNotifier) -> None:
    """
    Writes Qt's data member 'QSocketNotifier *
    QProcessPrivate::stateNotifier'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSocketNotifier
    if not isinstance(value, (QSocketNotifier, NoneType)):
      raise TypeException('stateNotifier', value, QSocketNotifier, NoneType)
    #  writes the data member QSocketNotifier *
    #      QProcessPrivate::stateNotifier
    self.uglySide.call(
        'ritual_set_15QProcessPrivate13stateNotifier',
        self._addressOf(value),
    )

  @pid.SET
  def _setPid(self, value: int) -> None:
    """
    Writes Qt's data member 'pid_t QProcessPrivate::pid'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pid', value, int)
    #  writes the data member pid_t QProcessPrivate::pid
    self.uglySide.call('ritual_set_15QProcessPrivate3pid', value)

  @forkfd.SET
  def _setForkfd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QProcessPrivate::forkfd'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('forkfd', value, int)
    #  writes the data member int QProcessPrivate::forkfd
    self.uglySide.call('ritual_set_15QProcessPrivate6forkfd', value)

  @exitCode.SET
  def _setExitCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QProcessPrivate::exitCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('exitCode', value, int)
    #  writes the data member int QProcessPrivate::exitCode
    self.uglySide.call('ritual_set_15QProcessPrivate8exitCode', value)

  @processState.SET
  def _setProcessState(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QProcessPrivate::processState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processState', value, int)
    #  writes the data member quint8 QProcessPrivate::processState
    self.uglySide.call('ritual_set_15QProcessPrivate12processState', value)

  @exitStatus.SET
  def _setExitStatus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QProcessPrivate::exitStatus'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('exitStatus', value, int)
    #  writes the data member quint8 QProcessPrivate::exitStatus
    self.uglySide.call('ritual_set_15QProcessPrivate10exitStatus', value)

  @processError.SET
  def _setProcessError(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QProcessPrivate::processError'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processError', value, int)
    #  writes the data member quint8 QProcessPrivate::processError
    self.uglySide.call('ritual_set_15QProcessPrivate12processError', value)

  @processChannelMode.SET
  def _setProcessChannelMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QProcessPrivate::processChannelMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processChannelMode', value, int)
    #  writes the data member quint8 QProcessPrivate::processChannelMode
    self.uglySide.call(
        'ritual_set_15QProcessPrivate18processChannelMode', value,
    )

  @inputChannelMode.SET
  def _setInputChannelMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QProcessPrivate::inputChannelMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inputChannelMode', value, int)
    #  writes the data member quint8 QProcessPrivate::inputChannelMode
    self.uglySide.call(
        'ritual_set_15QProcessPrivate16inputChannelMode', value,
    )

  @emittedReadyRead.SET
  def _setEmittedReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QProcessPrivate::emittedReadyRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedReadyRead', value, bool)
    #  writes the data member bool QProcessPrivate::emittedReadyRead
    self.uglySide.call(
        'ritual_set_15QProcessPrivate16emittedReadyRead', value,
    )

  @emittedBytesWritten.SET
  def _setEmittedBytesWritten(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QProcessPrivate::emittedBytesWritten'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedBytesWritten', value, bool)
    #  writes the data member bool QProcessPrivate::emittedBytesWritten
    self.uglySide.call(
        'ritual_set_15QProcessPrivate19emittedBytesWritten', value,
    )

  @overload(QProcess.ProcessError)
  @overload(QProcess.ProcessError, str)
  def setError(
      self,
      error: QProcess.ProcessError,
      description: str = '',
  ) -> None:
    """
    Calls Qt's 'void QProcessPrivate::setError(QProcess::ProcessError error,
    const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qprocessprivate.html#setError

    Parameters
    ----------

    error : QProcess.ProcessError
      Passed on as its number.

    description : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QProcessPrivate::setError(QProcess::ProcessError error, const
    #      QString &description)
    self.uglySide.call(
        'ritual_ZN15QProcessPrivate8setErrorEN8QProcess12ProcessErrorERK7QS'
        'tring',
        error.value, description,
    )

  @overload(QProcess.ProcessError)
  @overload(QProcess.ProcessError, str)
  def setErrorAndEmit(
      self,
      error: QProcess.ProcessError,
      description: str = '',
  ) -> None:
    """
    Calls Qt's 'void QProcessPrivate::setErrorAndEmit(QProcess::ProcessError
    error, const QString &description)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocessprivate.html#setErrorAndEmit

    Parameters
    ----------

    error : QProcess.ProcessError
      Passed on as its number.

    description : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QProcessPrivate::setErrorAndEmit(QProcess::ProcessError error,
    #      const QString &description)
    self.uglySide.call(
        'ritual_ZN15QProcessPrivate15setErrorAndEmitEN8QProcess12ProcessErr'
        'orERK7QString',
        error.value, description,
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
    Notes what was given, for Qt's 'QProcessPrivate::QProcessPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocessprivate.html#QProcessPrivate
    """
    #  QProcessPrivate::QProcessPrivate()
    self._noteCreation(QProcessPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QProcessPrivateC1Ev',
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

  def q_func(self) -> Optional[QProcess]:
    """
    Calls Qt's 'QProcess *QProcessPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qprocessprivate.html#q_func

    Returns
    -------

    Optional[QProcess]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QProcess *QProcessPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QProcessPrivate6q_funcEv')
    return QProcess._cuteAt(address)

  def commitChannels(self) -> None:
    """
    Calls Qt's 'void QProcessPrivate::commitChannels() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprocessprivate.html#commitChannels
    """
    #  void QProcessPrivate::commitChannels() const
    self.uglySide.call('ritual_ZNK15QProcessPrivate14commitChannelsEv')

  @staticmethod
  def _q_canReadStandardError(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::_q_canReadStandardError()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate._q_canReadStandardError' has no cute function "
        "yet. Qt's 'bool QProcessPrivate::_q_canReadStandardError()': leans "
        "on 'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def _q_canReadStandardOutput(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::_q_canReadStandardOutput()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate._q_canReadStandardOutput' has no cute function "
        "yet. Qt's 'bool QProcessPrivate::_q_canReadStandardOutput()': "
        "leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def _q_canWrite(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::_q_canWrite()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate._q_canWrite' has no cute function yet. Qt's 'bool "
        "QProcessPrivate::_q_canWrite()': leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def _q_processDied(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::_q_processDied()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate._q_processDied' has no cute function yet. Qt's "
        "'void QProcessPrivate::_q_processDied()': leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def _q_startupNotification(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::_q_startupNotification()': leans on
    'QProcessPrivate::processStarted(QString*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate._q_startupNotification' has no cute function yet. "
        "Qt's 'bool QProcessPrivate::_q_startupNotification()': leans on "
        "'QProcessPrivate::processStarted(QString*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def bytesAvailableInChannel(*__, **_) -> Never:
    """
    Qt's 'qint64 QProcessPrivate::bytesAvailableInChannel(const Channel
    *channel) const': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.bytesAvailableInChannel' has no cute function "
        "yet. Qt's 'qint64 QProcessPrivate::bytesAvailableInChannel(const "
        "Channel *channel) const': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def cleanup(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::cleanup()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.cleanup' has no cute function yet. Qt's 'void "
        "QProcessPrivate::cleanup()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def closeChannel(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::closeChannel(Channel *channel)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.closeChannel' has no cute function yet. Qt's "
        "'void QProcessPrivate::closeChannel(Channel *channel)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def closeChannels(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::closeChannels()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.closeChannels' has no cute function yet. Qt's "
        "'void QProcessPrivate::closeChannels()': leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def closeWriteChannel(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::closeWriteChannel()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.closeWriteChannel' has no cute function yet. Qt's "
        "'void QProcessPrivate::closeWriteChannel()': leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def destroyPipe(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::destroyPipe(Q_PIPE *pipe)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.destroyPipe' has no cute function yet. Qt's 'void "
        "QProcessPrivate::destroyPipe(Q_PIPE *pipe)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def killProcess(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::killProcess()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.killProcess' has no cute function yet. Qt's 'void "
        "QProcessPrivate::killProcess()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def openChannel(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::openChannel(Channel &channel)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.openChannel' has no cute function yet. Qt's 'bool "
        "QProcessPrivate::openChannel(Channel &channel)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def openChannels(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::openChannels()': leans on
    'QProcessPrivate::openChannel(QProcessPrivate::Channel&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.openChannels' has no cute function yet. Qt's "
        "'bool QProcessPrivate::openChannels()': leans on "
        "'QProcessPrivate::openChannel(QProcessPrivate::Channel&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def openChannelsForDetached(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::openChannelsForDetached()': leans on
    'QProcessPrivate::openChannel(QProcessPrivate::Channel&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.openChannelsForDetached' has no cute function "
        "yet. Qt's 'bool QProcessPrivate::openChannelsForDetached()': leans "
        "on 'QProcessPrivate::openChannel(QProcessPrivate::Channel&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def processFinished(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::processFinished()': leans on
    'QProcessPrivate::cleanup()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.processFinished' has no cute function yet. Qt's "
        "'void QProcessPrivate::processFinished()': leans on "
        "'QProcessPrivate::cleanup()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def processStarted(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::processStarted(QString *errorMessage)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.processStarted' has no cute function yet. Qt's "
        "'bool QProcessPrivate::processStarted(QString *errorMessage)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def readFromChannel(*__, **_) -> Never:
    """
    Qt's 'qint64 QProcessPrivate::readFromChannel(const Channel *channel,
    char *data, qint64 maxlen)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.readFromChannel' has no cute function yet. Qt's "
        "'qint64 QProcessPrivate::readFromChannel(const Channel *channel, "
        "char *data, qint64 maxlen)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::start(QIODevice::OpenMode mode)': leans on
    'QProcessPrivate::startProcess()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.start' has no cute function yet. Qt's 'void "
        "QProcessPrivate::start(QIODevice::OpenMode mode)': leans on "
        "'QProcessPrivate::startProcess()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def startDetached(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::startDetached(qint64 *pPid)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.startDetached' has no cute function yet. Qt's "
        "'bool QProcessPrivate::startDetached(qint64 *pPid)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def startProcess(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::startProcess()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.startProcess' has no cute function yet. Qt's "
        "'void QProcessPrivate::startProcess()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def terminateProcess(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::terminateProcess()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.terminateProcess' has no cute function yet. Qt's "
        "'void QProcessPrivate::terminateProcess()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def tryReadFromChannel(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::tryReadFromChannel(Channel *channel)': leans
    on 'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.tryReadFromChannel' has no cute function yet. "
        "Qt's 'bool QProcessPrivate::tryReadFromChannel(Channel *channel)': "
        "leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def waitForBytesWritten(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::waitForBytesWritten(const QDeadlineTimer
    &deadline)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.waitForBytesWritten' has no cute function yet. "
        "Qt's 'bool QProcessPrivate::waitForBytesWritten(const "
        "QDeadlineTimer &deadline)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def waitForDeadChild(*__, **_) -> Never:
    """
    Qt's 'void QProcessPrivate::waitForDeadChild()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'forkfd_info'.
    """
    raise NotImplementedError(
        "'QProcessPrivate.waitForDeadChild' has no cute function yet. Qt's "
        "'void QProcessPrivate::waitForDeadChild()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'forkfd_info'.")

  @staticmethod
  def waitForFinished(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::waitForFinished(const QDeadlineTimer
    &deadline)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.waitForFinished' has no cute function yet. Qt's "
        "'bool QProcessPrivate::waitForFinished(const QDeadlineTimer "
        "&deadline)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def waitForReadyRead(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::waitForReadyRead(const QDeadlineTimer
    &deadline)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.waitForReadyRead' has no cute function yet. Qt's "
        "'bool QProcessPrivate::waitForReadyRead(const QDeadlineTimer "
        "&deadline)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def waitForStarted(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::waitForStarted(const QDeadlineTimer
    &deadline)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QProcessPrivate.waitForStarted' has no cute function yet. Qt's "
        "'bool QProcessPrivate::waitForStarted(const QDeadlineTimer "
        "&deadline)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def writeToStdin(*__, **_) -> Never:
    """
    Qt's 'bool QProcessPrivate::writeToStdin()': leans on
    'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QProcessPrivate.writeToStdin' has no cute function yet. Qt's "
        "'bool QProcessPrivate::writeToStdin()': leans on "
        "'QProcessPrivate::closeChannel(QProcessPrivate::Channel*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
