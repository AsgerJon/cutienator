"""
QGrpcInitialMetadataInterceptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QGrpcInitialMetadataInterceptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInitialMetadataInterceptor: a plain Python
  object standing in front of one C++ QGrpcInitialMetadataInterceptor.

  What exists
  -----------

  No function of Qt's QGrpcInitialMetadataInterceptor yet. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QGrpcInitialMetadataInterceptor::~QGrpcInitialMetadataInterceptor()':
    the destructor: Python never removes a C++
    QGrpcInitialMetadataInterceptor.
  - Qt's 'void QGrpcInitialMetadataInterceptor::onInitialMetadata(
    QGrpcInterceptionContext &context, QMultiHash<QByteArray, QByteArray>
    &metadata)': names 'QMultiHash<QByteArray, QByteArray>', which has no
    cute class yet.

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
  - Each name of Qt's QGrpcInitialMetadataInterceptor that has no cute
    function yet, 'onInitialMetadata', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'onInitialMetadata': (
          'void '
          'QGrpcInitialMetadataInterceptor::onInitialMetadata(QGrpcIntercep'
          'tionContext &, QMultiHash<QByteArray, QByteArray> &)',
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
            'QtGrpc', 'ritual_ZN31QGrpcInitialMetadataInterceptorC1Ev'))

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
  def onInitialMetadata(*__, **_) -> Never:
    """
    Qt's 'void QGrpcInitialMetadataInterceptor::onInitialMetadata(
    QGrpcInterceptionContext &context, QMultiHash<QByteArray, QByteArray>
    &metadata)': names 'QMultiHash<QByteArray, QByteArray>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QGrpcInitialMetadataInterceptor.onInitialMetadata' has no cute "
        "function yet. Qt's 'void "
        "QGrpcInitialMetadataInterceptor::onInitialMetadata(QGrpcInterceptio"
        "nContext &context, QMultiHash<QByteArray, QByteArray> &metadata)': "
        "names 'QMultiHash<QByteArray, QByteArray>', which has no cute "
        "class yet.")
