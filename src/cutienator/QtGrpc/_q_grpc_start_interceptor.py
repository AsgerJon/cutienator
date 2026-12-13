"""
QGrpcStartInterceptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtProtobuf import QProtobufMessage
  from . import QGrpcCallOptions, QGrpcInterceptionContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcCallOptions = WAIT['QGrpcCallOptions']
  QGrpcInterceptionContext = WAIT['QGrpcInterceptionContext']
  QProtobufMessage = WAIT['QProtobufMessage']


class QGrpcStartInterceptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcStartInterceptor: a plain Python object standing
  in front of one C++ QGrpcStartInterceptor.

  What exists
  -----------

  Every function of Qt's QGrpcStartInterceptor that has a ritual and that
  Python can call so far, 1 name in all: 'onStart'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcStartInterceptor::~QGrpcStartInterceptor()': the destructor:
    Python never removes a C++ QGrpcStartInterceptor.

  What to expect
  --------------

  - The C++ QGrpcStartInterceptor is created at the first use, not by
    'QGrpcStartInterceptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcStartInterceptor.
  """

  #  The enums Qt writes inside QGrpcStartInterceptor, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Continuation(CuteNum, scoped=True):
    """
    The enum 'QGrpcStartInterceptor::Continuation' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Proceed = Kee[int](0)
    Drop = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcStartInterceptor'

  #  A C++ QGrpcStartInterceptor Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcStartInterceptor'

  #  The functions Qt calls itself that QGrpcStartInterceptor is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'onStart': (
          ('_ZN21QGrpcStartInterceptor7onStartER24QGrpcInterceptionContextR'
           '16QProtobufMessageR16QGrpcCallOptions',
           ('int', 'enum', 'QtGrpc:QGrpcStartInterceptor.Continuation'),
           (
               ('address', 'address', 'QtGrpc:QGrpcInterceptionContext'),
               ('address', 'address', 'QtProtobuf:QProtobufMessage'),
               ('address', 'address', 'QtGrpc:QGrpcCallOptions'),
           )),
      ),
  }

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
    Notes what was given, for Qt's
    'QGrpcStartInterceptor::QGrpcStartInterceptor()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcstartinterceptor.html#QGrpcStartInterceptor
    """
    #  QGrpcStartInterceptor::QGrpcStartInterceptor()
    self._noteCreation(QGrpcStartInterceptor, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN21QGrpcStartInterceptorC1Ev',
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

  @overload(QGrpcInterceptionContext, QProtobufMessage, QGrpcCallOptions)
  @AbstractCute
  def onStart(
      self,
      context: QGrpcInterceptionContext,
      message: QProtobufMessage,
      callOptions: QGrpcCallOptions,
  ) -> Continuation:
    """
    Qt's 'Continuation
    QGrpcStartInterceptor::onStart(QGrpcInterceptionContext &context,
    QProtobufMessage &message, QGrpcCallOptions &callOptions)', an abstract
    method: a class built on QGrpcStartInterceptor writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcstartinterceptor.html#onStart

    Parameters
    ----------

    context : QGrpcInterceptionContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    message : QProtobufMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    callOptions : QGrpcCallOptions
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Continuation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Continuation(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGrpcStartInterceptor, as 'super().onStart(context, message,
      callOptions)': Qt has no 'onStart' of its own to run.
    """
    #  Continuation QGrpcStartInterceptor::onStart(QGrpcInterceptionContext
    #      &context, QProtobufMessage &message, QGrpcCallOptions
    #      &callOptions)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGrpcStartInterceptor has no 'onStart' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QGrpcStartInterceptor.Continuation(self.uglySide.call(
        'ritual_ZN21QGrpcStartInterceptor7onStartER24QGrpcInterceptionConte'
        'xtR16QProtobufMessageR16QGrpcCallOptions',
        self._addressOf(context), self._addressOf(message),
        self._addressOf(callOptions),
    ))
