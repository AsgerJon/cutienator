"""
QGrpcWriteMessageInterceptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtProtobuf import QProtobufMessage
  from . import QGrpcInterceptionContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcInterceptionContext = WAIT['QGrpcInterceptionContext']
  QProtobufMessage = WAIT['QProtobufMessage']


class QGrpcWriteMessageInterceptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcWriteMessageInterceptor: a plain Python object
  standing in front of one C++ QGrpcWriteMessageInterceptor.

  What exists
  -----------

  Every function of Qt's QGrpcWriteMessageInterceptor that has a ritual and
  that Python can call so far, 1 name in all: 'onWriteMessage'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcWriteMessageInterceptor::~QGrpcWriteMessageInterceptor()': the
    destructor: Python never removes a C++ QGrpcWriteMessageInterceptor.

  What to expect
  --------------

  - The C++ QGrpcWriteMessageInterceptor is created at the first use, not by
    'QGrpcWriteMessageInterceptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcWriteMessageInterceptor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcWriteMessageInterceptor'

  #  A C++ QGrpcWriteMessageInterceptor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcWriteMessageInterceptor'

  #  The functions Qt calls itself that QGrpcWriteMessageInterceptor is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'onWriteMessage': (
          ('_ZN28QGrpcWriteMessageInterceptor14onWriteMessageER24QGrpcInter'
           'ceptionContextR16QProtobufMessage',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGrpc:QGrpcInterceptionContext'),
               ('address', 'address', 'QtProtobuf:QProtobufMessage'),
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
    'QGrpcWriteMessageInterceptor::QGrpcWriteMessageInterceptor()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcwritemessageinterceptor.html
    """
    #  QGrpcWriteMessageInterceptor::QGrpcWriteMessageInterceptor()
    self._noteCreation(
        QGrpcWriteMessageInterceptor, lambda: Rituals.callFrom(
            'QtGrpc', 'ritual_ZN28QGrpcWriteMessageInterceptorC1Ev',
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

  @overload(QGrpcInterceptionContext, QProtobufMessage)
  @AbstractCute
  def onWriteMessage(
      self,
      context: QGrpcInterceptionContext,
      message: QProtobufMessage,
  ) -> None:
    """
    Qt's 'void
    QGrpcWriteMessageInterceptor::onWriteMessage(QGrpcInterceptionContext
    &context, QProtobufMessage &message)', an abstract method: a class built
    on QGrpcWriteMessageInterceptor writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcwritemessageinterceptor.html#onWriteMessage

    Parameters
    ----------

    context : QGrpcInterceptionContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    message : QProtobufMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGrpcWriteMessageInterceptor, as 'super().onWriteMessage(context,
      message)': Qt has no 'onWriteMessage' of its own to run.
    """
    #  void QGrpcWriteMessageInterceptor::onWriteMessage(
    #      QGrpcInterceptionContext &context, QProtobufMessage &message)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGrpcWriteMessageInterceptor has no
      'onWriteMessage' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QGrpcWriteMessageInterceptor14onWriteMessageER24QGrpcIn'
        'terceptionContextR16QProtobufMessage',
        self._addressOf(context), self._addressOf(message),
    )
