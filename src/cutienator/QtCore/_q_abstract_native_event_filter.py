"""
QAbstractNativeEventFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractnativeeventfilter.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QAbstractNativeEventFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractNativeEventFilter: a plain Python object
  standing in front of one C++ QAbstractNativeEventFilter.

  What exists
  -----------

  No function of Qt's QAbstractNativeEventFilter yet. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractNativeEventFilter::~QAbstractNativeEventFilter()': the
    destructor: Python never removes a C++ QAbstractNativeEventFilter.
  - Qt's 'bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
    &eventType, void *message, qintptr *result)': names 'void', which has no
    cute class yet.
  - Qt's 'reads the data member QAbstractNativeEventFilterPrivate *
    QAbstractNativeEventFilter::d': gives
    'QAbstractNativeEventFilterPrivate', which has no cute class yet.

  What has no ritual
  ------------------

  3 of the 5 functions Qt declares: 2 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the C++ class of ours does not fill in every
  function it leaves open.

  What to expect
  --------------

  - The C++ QAbstractNativeEventFilter is created at the first use, not by
    'QAbstractNativeEventFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractNativeEventFilter.
  - Each name of Qt's QAbstractNativeEventFilter that has no cute function
    yet, '__init__', 'nativeEventFilter', holds a function that raises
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
  __qt_class__ = 'QAbstractNativeEventFilter'

  #  The functions Qt calls itself that QAbstractNativeEventFilter is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'nativeEventFilter': (
          'bool QAbstractNativeEventFilter::nativeEventFilter(const '
          'QByteArray &, void *, qintptr *)',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAbstractNativeEventFilter::QAbstractNativeEventFilter()': the
    class is abstract, so C++ cannot make one, and the C++ class of ours does
    not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAbstractNativeEventFilter.__init__' has no cute function yet. "
        "Qt's 'QAbstractNativeEventFilter::QAbstractNativeEventFilter()': "
        "the class is abstract, so C++ cannot make one, and the C++ class "
        "of ours does not fill in every function it leaves open.")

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
  def nativeEventFilter(*__, **_) -> Never:
    """
    Qt's 'bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
    &eventType, void *message, qintptr *result)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QAbstractNativeEventFilter.nativeEventFilter' has no cute "
        "function yet. Qt's 'bool "
        "QAbstractNativeEventFilter::nativeEventFilter(const QByteArray "
        "&eventType, void *message, qintptr *result)': names 'void', which "
        "has no cute class yet.")


#  Qt's 'QList<QAbstractNativeEventFilter *>': the list of
#  QAbstractNativeEventFilter, which 'QList[QAbstractNativeEventFilter]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QAbstractNativeEventFilter.
QList.createKind(
    QAbstractNativeEventFilter, 'address',
    make='ritual_list_make_QAbstractNativeEventFilter_ptr',
    add='ritual_list_add_QAbstractNativeEventFilter_ptr',
    size='ritual_list_size_QAbstractNativeEventFilter_ptr',
    at='ritual_list_at_QAbstractNativeEventFilter_ptr',
    drop='ritual_list_drop_QAbstractNativeEventFilter_ptr',
)
