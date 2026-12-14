"""
QGrpcInitialMetadataInterceptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost, save
#  'onInitialMetadata', '__virtual_functions__', '__doc__', written by
#  hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#  Taken out by hand on 2026-12-12: '__virtual_left_out__', which held the
#  function onInitialMetadata alone, now among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMultiHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
  from . import QGrpcInterceptionContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QGrpcInterceptionContext = WAIT['QGrpcInterceptionContext']


class QGrpcInitialMetadataInterceptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInitialMetadataInterceptor: a plain Python
  object standing in front of one C++ QGrpcInitialMetadataInterceptor.

  What exists
  -----------

  Every function of Qt's QGrpcInitialMetadataInterceptor that has a ritual
  and that Python can call so far, 1 name in all: 'onInitialMetadata'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QGrpcInitialMetadataInterceptor::~QGrpcInitialMetadataInterceptor()':
    the destructor: Python never removes a C++
    QGrpcInitialMetadataInterceptor.

  What to expect
  --------------

  - The C++ QGrpcInitialMetadataInterceptor is created at the first use, not
    by 'QGrpcInitialMetadataInterceptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcInitialMetadataInterceptor.
  - A class of a program built on it writes 'onInitialMetadata', and Qt calls
    that with the initial metadata of a call, Qt's own map, which the
    function changes in place, as C++ does through the reference; see
    'onInitialMetadata'. Written by hand on 2026-12-12.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcInitialMetadataInterceptor'

  #  A C++ QGrpcInitialMetadataInterceptor Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcInitialMetadataInterceptor'

  #  The functions Qt calls itself that QGrpcInitialMetadataInterceptor is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes. Written by hand on
  #  2026-12-12: the metadata, Qt's 'QMultiHash<QByteArray, QByteArray> &',
  #  is handed over as a map, the cute QMultiHash standing for Qt's own,
  #  which the function changes in place, as C++ does through the
  #  reference.
  __virtual_functions__ = {
      'onInitialMetadata': (
          ('_ZN31QGrpcInitialMetadataInterceptor17onInitialMetadataER24QGrpc'
           'InterceptionContextR10QMultiHashI10QByteArrayS3_E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGrpc:QGrpcInterceptionContext'),
               ('address', 'map',
                'QMultiHash|QtCore:QByteArray|QtCore:QByteArray'),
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
    'QGrpcInitialMetadataInterceptor::QGrpcInitialMetadataInterceptor()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinitialmetadatainterceptor.html
    """
    #  QGrpcInitialMetadataInterceptor::QGrpcInitialMetadataInterceptor()
    self._noteCreation(
        QGrpcInitialMetadataInterceptor, lambda: Rituals.callFrom(
            'QtGrpc', 'ritual_ZN31QGrpcInitialMetadataInterceptorC1Ev',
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

  @overload(QGrpcInterceptionContext, QMultiHash[QByteArray, QByteArray])
  @AbstractCute
  def onInitialMetadata(
      self,
      context: QGrpcInterceptionContext,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> None:
    """
    Qt's 'void QGrpcInitialMetadataInterceptor::onInitialMetadata(
    QGrpcInterceptionContext &context, QMultiHash<QByteArray, QByteArray>
    &metadata)', an abstract method: a class built on
    QGrpcInitialMetadataInterceptor writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten. Written by hand on 2026-12-12: Qt hands the function the
    initial metadata of the call by reference, to read and to change in
    place, and Python hands it Qt's own map, as C++ does.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinitialmetadatainterceptor.html

    Parameters
    ----------

    context : QGrpcInterceptionContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    metadata : QMultiHash[QByteArray, QByteArray]
      Qt's own map, for the call alone: the cute QMultiHash standing for
      it, which Qt keeps owning. What the function adds to it by 'insert'
      is in Qt's map as the function returns, and Qt goes on with that.
      Keep a copy, as 'QMultiHash[QByteArray, QByteArray](
      metadata.items())', of what is to outlive the call.

    Called on an object Qt made of a class of its own, it calls Qt's,
    which that class writes in C++.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGrpcInitialMetadataInterceptor, as
      'super().onInitialMetadata(...)': Qt has no
      'onInitialMetadata' of its own to run.
    """
    #  Written by hand on 2026-12-14 (the ledger's P79): the call to Qt,
    #  for an interceptor Qt made of a class of its own. Qt is handed the
    #  C++ objects behind 'context' and 'metadata', and may change both;
    #  it keeps neither, so both stay Python's own.
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGrpcInitialMetadataInterceptor has no
      'onInitialMetadata' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QGrpcInitialMetadataInterceptor17onInitialMetadataER2'
        '4QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E',
        self._valueOf(context), self._valueOf(metadata),
    )
