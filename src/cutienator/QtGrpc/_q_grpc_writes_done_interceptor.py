"""
QGrpcWritesDoneInterceptor binding of the Qt C++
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
  from . import QGrpcInterceptionContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcInterceptionContext = WAIT['QGrpcInterceptionContext']


class QGrpcWritesDoneInterceptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcWritesDoneInterceptor: a plain Python object
  standing in front of one C++ QGrpcWritesDoneInterceptor.

  What exists
  -----------

  Every function of Qt's QGrpcWritesDoneInterceptor that has a ritual and
  that Python can call so far, 1 name in all: 'onWritesDone'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcWritesDoneInterceptor::~QGrpcWritesDoneInterceptor()': the
    destructor: Python never removes a C++ QGrpcWritesDoneInterceptor.

  What to expect
  --------------

  - The C++ QGrpcWritesDoneInterceptor is created at the first use, not by
    'QGrpcWritesDoneInterceptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcWritesDoneInterceptor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcWritesDoneInterceptor'

  #  A C++ QGrpcWritesDoneInterceptor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcWritesDoneInterceptor'

  #  The functions Qt calls itself that QGrpcWritesDoneInterceptor is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'onWritesDone': (
          ('_ZN26QGrpcWritesDoneInterceptor12onWritesDoneER24QGrpcIntercept'
           'ionContext',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGrpc:QGrpcInterceptionContext'),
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
    'QGrpcWritesDoneInterceptor::QGrpcWritesDoneInterceptor()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcwritesdoneinterceptor.html
    """
    #  QGrpcWritesDoneInterceptor::QGrpcWritesDoneInterceptor()
    self._noteCreation(QGrpcWritesDoneInterceptor, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN26QGrpcWritesDoneInterceptorC1Ev',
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

  @overload(QGrpcInterceptionContext)
  @AbstractCute
  def onWritesDone(self, context: QGrpcInterceptionContext) -> None:
    """
    Qt's 'void
    QGrpcWritesDoneInterceptor::onWritesDone(QGrpcInterceptionContext
    &context)', an abstract method: a class built on
    QGrpcWritesDoneInterceptor writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcwritesdoneinterceptor.html#onWritesDone

    Parameters
    ----------

    context : QGrpcInterceptionContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGrpcWritesDoneInterceptor, as 'super().onWritesDone(context)': Qt has
      no 'onWritesDone' of its own to run.
    """
    #  void QGrpcWritesDoneInterceptor::onWritesDone(QGrpcInterceptionContext
    #      &context)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGrpcWritesDoneInterceptor has no 'onWritesDone'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN26QGrpcWritesDoneInterceptor12onWritesDoneER24QGrpcInterc'
        'eptionContext',
        self._addressOf(context),
    )
