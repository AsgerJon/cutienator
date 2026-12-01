"""
QAbstractNativeEventFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractnativeeventfilter.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QAbstractNativeEventFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractNativeEventFilter: a plain Python object
  standing in front of one C++ QAbstractNativeEventFilter.

  What exists
  -----------

  Every function of Qt's QAbstractNativeEventFilter that has a ritual and
  that Python can call so far, 1 name in all: 'nativeEventFilter'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QAbstractNativeEventFilter that
  Python can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractNativeEventFilter::~QAbstractNativeEventFilter()': the
    destructor: Python never removes a C++ QAbstractNativeEventFilter.
  - Qt's 'writes the data member QAbstractNativeEventFilterPrivate *
    QAbstractNativeEventFilter::d': a data member of a type Python has no way
    to hand over yet.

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
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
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
  #  The data members of Qt's QAbstractNativeEventFilter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QAbstractNativeEventFilterPrivate *
    QAbstractNativeEventFilter::d'.
    """
    #  reads the data member QAbstractNativeEventFilterPrivate *
    #      QAbstractNativeEventFilter::d
    return self.uglySide.call('ritual_get_26QAbstractNativeEventFilter1d')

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

  @overload(QByteArray, object)
  def nativeEventFilter(
      self,
      eventType: QByteArray,
      message: object,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QAbstractNativeEventFilter::nativeEventFilter(const
    QByteArray &eventType, void *message, qintptr *result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnativeeventfilter.html#nativeEventFilter

    Parameters
    ----------

    eventType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    message : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QAbstractNativeEventFilter::nativeEventFilter(const QByteArray
    #      &eventType, void *message, qintptr *result)
    message = self._memoryOf(message, None, True)
    result = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10QByte'
        'ArrayPvPx',
        self._valueOf(eventType), message[0], ctypes.addressof(result),
    )
    return given, result.value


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
