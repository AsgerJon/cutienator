"""
QQmlThread binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlthread_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlThread to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlThread(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlThread: a plain Python object standing in front
  of one C++ QQmlThread.

  C++ hands a QQmlThread around as a copy, so every C++ QQmlThread behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlThread yet. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QQmlThread that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlThread::~QQmlThread()': the destructor: Python removes its C++
    QQmlThread by it, and has no other use for it.
  - Qt's 'writes the data member QQmlThreadPrivate * QQmlThread::d': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  25 of the 26 functions Qt declares: 19 cannot be called and cannot be
  called through the meta-object and cannot be copied; 5 a template; 1 leans
  on 'vtable for QQmlThread', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQmlThread is created at the first use, not by 'QQmlThread(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlThread back gives a copy the ritual made for
    Python, in a new cute QQmlThread.
  - Each name of Qt's QQmlThread that has no cute function yet, '__init__',
    'callMethodInMain', 'callMethodInThread', 'createMessageFromMethod',
    'discardMessages', 'internalCallMethodInMain',
    'internalCallMethodInThread', 'internalPostMethodToMain',
    'internalPostMethodToThread', 'isParentThread', 'isRunning',
    'isThisThread', 'lock', 'postMethodToMain', 'postMethodToThread',
    'restart', 'shutdown', 'startup', 'thread', 'threadObject', 'unlock',
    'wait', 'waitForNextMessage', 'wakeOne', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlThread, each a class in here as in C++.

  class Message(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlThread::Message: a plain Python object standing
    in front of one C++ QQmlThread::Message.

    What exists
    -----------

    Every function of Qt's QQmlThread::Message that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlThread::Message that Python can read are attributes, 1 in all:
    'next'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlThread::Message::~Message()': the destructor: Python never
      removes a C++ QQmlThread::Message.

    What to expect
    --------------

    - The C++ QQmlThread::Message is created at the first use, not by
      'QQmlThread::Message(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlThread::Message.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlThread = WAIT['QQmlThread']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlThread::Message'

    #  A C++ QQmlThread::Message Python makes is of a Cute++ class, in which
    #  Python can take functions over. This ritual hands one over; see
    #  'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQmlThread_Message'

    #  The functions Qt calls itself that QQmlThread::Message is the first to
    #  declare. A class of a program built on it can write one anew, and Qt
    #  then calls that. For each name: the key C++ knows the function by,
    #  what it gives, and what it takes.
    __virtual_functions__ = {
        'call': (
            ('_ZN10QQmlThread7Message4callEPS_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address', 'QtQml:QQmlThread'),
             )),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlThread::Message, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    next = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @next.GET
    def _getNext(self) -> Optional[QQmlThread.Message]:
      """
      Reads Qt's data member 'QQmlThread::Message *
      QQmlThread::Message::next'.
      """
      #  reads the data member Message * QQmlThread::Message::next
      address = self.uglySide.call('ritual_get_10QQmlThread7Message4next')
      return QQmlThread.Message._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @next.SET
    def _setNext(self, value: QQmlThread.Message) -> None:
      """
      Writes Qt's data member 'QQmlThread::Message *
      QQmlThread::Message::next'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlThread.Message, NoneType)):
        raise TypeException('next', value, QQmlThread.Message, NoneType)
      #  writes the data member Message * QQmlThread::Message::next
      self.uglySide.call(
          'ritual_set_10QQmlThread7Message4next', self._addressOf(value),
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
      Notes what was given, for Qt's 'QQmlThread::Message::Message()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmlthread-message.html#Message
      """
      #  QQmlThread::Message::Message()
      self._noteCreation(QQmlThread.Message, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN10QQmlThread7MessageC1Ev',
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

    @overload(QQmlThread)
    @overload(NoneType)
    @abstract
    def call(self, a0: Optional[QQmlThread]) -> None:
      """
      Qt's 'void QQmlThread::Message::call(QQmlThread *a0)', an abstract
      method: a class built on QQmlThread.Message writes it, and Qt calls
      what it wrote. worktoy's '@abstract' makes no object of a class that
      leaves it unwritten.

      Qt's own words: https://doc.qt.io/qt-6/qqmlthread-message.html#call

      Parameters
      ----------

      a0 : Optional[QQmlThread]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlThread'

  #  Qt's '~QQmlThread()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlThread behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QQmlThreadD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlThread, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlThreadPrivate * QQmlThread::d'.
    """
    #  reads the data member QQmlThreadPrivate * QQmlThread::d
    return self.uglySide.call('ritual_get_10QQmlThread1d')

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQmlThread::QQmlThread()': cannot be called and cannot be called
      through the meta-object and cannot be copied: no header file has its
      code, Qt's source does not mark it or its class for use from outside Qt
      or writes it 'inline' or nowhere, and it is no signal, slot or
      invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    - Qt's 'QQmlThread::QQmlThread(const QQmlThread &other)': leans on
      'vtable for QQmlThread', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlThread.__init__' has no cute function yet. Qt's "
        "'QQmlThread::QQmlThread()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'QQmlThread::QQmlThread(const QQmlThread "
        "&other)': leans on 'vtable for QQmlThread', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @staticmethod
  def callMethodInMain(*__, **_) -> Never:
    """
    Qt's 'QQmlThread::callMethodInMain': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlThread.callMethodInMain' has no cute function yet. Qt's "
        "'QQmlThread::callMethodInMain': a template: a pattern and no "
        "single function.")

  @staticmethod
  def callMethodInThread(*__, **_) -> Never:
    """
    Qt's 'QQmlThread::callMethodInThread': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlThread.callMethodInThread' has no cute function yet. Qt's "
        "'QQmlThread::callMethodInThread': a template: a pattern and no "
        "single function.")

  @staticmethod
  def createMessageFromMethod(*__, **_) -> Never:
    """
    Qt's 'QQmlThread::createMessageFromMethod': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlThread.createMessageFromMethod' has no cute function yet. "
        "Qt's 'QQmlThread::createMessageFromMethod': a template: a pattern "
        "and no single function.")

  @staticmethod
  def discardMessages(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::discardMessages()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.discardMessages' has no cute function yet. Qt's 'void "
        "QQmlThread::discardMessages()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def internalCallMethodInMain(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::internalCallMethodInMain(Message *a0)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.internalCallMethodInMain' has no cute function yet. "
        "Qt's 'void QQmlThread::internalCallMethodInMain(Message *a0)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def internalCallMethodInThread(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::internalCallMethodInThread(Message *a0)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.internalCallMethodInThread' has no cute function yet. "
        "Qt's 'void QQmlThread::internalCallMethodInThread(Message *a0)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def internalPostMethodToMain(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::internalPostMethodToMain(Message *a0)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.internalPostMethodToMain' has no cute function yet. "
        "Qt's 'void QQmlThread::internalPostMethodToMain(Message *a0)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def internalPostMethodToThread(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::internalPostMethodToThread(Message *a0)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.internalPostMethodToThread' has no cute function yet. "
        "Qt's 'void QQmlThread::internalPostMethodToThread(Message *a0)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def isParentThread(*__, **_) -> Never:
    """
    Qt's 'bool QQmlThread::isParentThread() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.isParentThread' has no cute function yet. Qt's 'bool "
        "QQmlThread::isParentThread() const': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def isRunning(*__, **_) -> Never:
    """
    Qt's 'bool QQmlThread::isRunning() const': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.isRunning' has no cute function yet. Qt's 'bool "
        "QQmlThread::isRunning() const': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def isThisThread(*__, **_) -> Never:
    """
    Qt's 'bool QQmlThread::isThisThread() const': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.isThisThread' has no cute function yet. Qt's 'bool "
        "QQmlThread::isThisThread() const': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def lock(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::lock()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.lock' has no cute function yet. Qt's 'void "
        "QQmlThread::lock()': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def postMethodToMain(*__, **_) -> Never:
    """
    Qt's 'QQmlThread::postMethodToMain': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlThread.postMethodToMain' has no cute function yet. Qt's "
        "'QQmlThread::postMethodToMain': a template: a pattern and no "
        "single function.")

  @staticmethod
  def postMethodToThread(*__, **_) -> Never:
    """
    Qt's 'QQmlThread::postMethodToThread': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlThread.postMethodToThread' has no cute function yet. Qt's "
        "'QQmlThread::postMethodToThread': a template: a pattern and no "
        "single function.")

  @staticmethod
  def restart(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::restart()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.restart' has no cute function yet. Qt's 'void "
        "QQmlThread::restart()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def shutdown(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::shutdown()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.shutdown' has no cute function yet. Qt's 'void "
        "QQmlThread::shutdown()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def startup(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::startup()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.startup' has no cute function yet. Qt's 'void "
        "QQmlThread::startup()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def thread(*__, **_) -> Never:
    """
    Qt's 'QThread *QQmlThread::thread() const': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.thread' has no cute function yet. Qt's 'QThread "
        "*QQmlThread::thread() const': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def threadObject(*__, **_) -> Never:
    """
    Qt's 'QObject *QQmlThread::threadObject() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.threadObject' has no cute function yet. Qt's 'QObject "
        "*QQmlThread::threadObject() const': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def unlock(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::unlock()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.unlock' has no cute function yet. Qt's 'void "
        "QQmlThread::unlock()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def wait(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::wait()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.wait' has no cute function yet. Qt's 'void "
        "QQmlThread::wait()': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def waitForNextMessage(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::waitForNextMessage()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.waitForNextMessage' has no cute function yet. Qt's "
        "'void QQmlThread::waitForNextMessage()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def wakeOne(*__, **_) -> Never:
    """
    Qt's 'void QQmlThread::wakeOne()': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlThread.wakeOne' has no cute function yet. Qt's 'void "
        "QQmlThread::wakeOne()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
