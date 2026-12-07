"""
QGrpcInterceptorChainPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/6.12.0/QtGrpc/private/qgrpcinterceptorchain_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGrpcInterceptorChainPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QGrpcInterceptorChainPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptorChainPrivate: a plain Python object
  standing in front of one C++ QGrpcInterceptorChainPrivate.

  C++ hands a QGrpcInterceptorChainPrivate around as a copy, so every C++
  QGrpcInterceptorChainPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptorChainPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'clear', 'hasHandlerFor'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QGrpcInterceptorChainPrivate::add(void *interceptor, DeleterFn
    deleter, QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding>
    bindings)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcInterceptorChainPrivate::~QGrpcInterceptorChainPrivate()': the
    destructor: Python removes its C++ QGrpcInterceptorChainPrivate by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QGrpcInterceptorChainPrivate is created at the first use, not by
    'QGrpcInterceptorChainPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGrpcInterceptorChainPrivate back gives a copy the
    ritual made for Python, in a new cute QGrpcInterceptorChainPrivate.
  - Each name of Qt's QGrpcInterceptorChainPrivate that has no cute function
    yet, '__init__', 'add', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QGrpcInterceptorChainPrivate, each a class
  #  in here as in C++.

  class Entry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGrpcInterceptorChainPrivate::Entry: a plain Python
    object standing in front of one C++ QGrpcInterceptorChainPrivate::Entry.

    What exists
    -----------

    Every function of Qt's QGrpcInterceptorChainPrivate::Entry that has a
    ritual and that Python can call so far, 1 name in all: 'swap'. It can be
    made from Python, in 1 way; see '__init__'. The data members of Qt's
    QGrpcInterceptorChainPrivate::Entry that Python can read are attributes,
    2 in all: 'storage', 'deleter'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGrpcInterceptorChainPrivate::Entry::~Entry()': the destructor:
      Python never removes a C++ QGrpcInterceptorChainPrivate::Entry.
    - Qt's 'QGrpcInterceptorChainPrivate::Entry::Entry(void *s, DeleterFn d,
      std::vector<QtGrpcPrivate::InterceptorCapabilityBinding> b)': takes a
      type Python has no way to hand over yet.
    - Qt's 'QGrpcInterceptorChainPrivate::Entry::Entry(Entry &&other)': takes
      a type Python has no way to hand over yet.
    - Qt's 'Entry &QGrpcInterceptorChainPrivate::Entry::operator=(Entry
      &&other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'writes the data member void *
      QGrpcInterceptorChainPrivate::Entry::storage': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member DeleterFn
      QGrpcInterceptorChainPrivate::Entry::deleter': a data member of a type
      Python has no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 8 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QGrpcInterceptorChainPrivate::Entry is created at the first
      use, not by 'QGrpcInterceptorChainPrivate::Entry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QGrpcInterceptorChainPrivate::Entry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGrpcInterceptorChainPrivate::Entry'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGrpcInterceptorChainPrivate::Entry, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    storage = Field()
    deleter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @storage.GET
    def _getStorage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QGrpcInterceptorChainPrivate::Entry::storage'.
      """
      #  reads the data member void *
      #      QGrpcInterceptorChainPrivate::Entry::storage
      return self.uglySide.call(
          'ritual_get_28QGrpcInterceptorChainPrivate5Entry7storage',
      )

    @deleter.GET
    def _getDeleter(self) -> Optional[int]:
      """
      Reads Qt's data member 'QGrpcInterceptorChainPrivate::DeleterFn
      QGrpcInterceptorChainPrivate::Entry::deleter'.
      """
      #  reads the data member DeleterFn
      #      QGrpcInterceptorChainPrivate::Entry::deleter
      return self.uglySide.call(
          'ritual_get_28QGrpcInterceptorChainPrivate5Entry7deleter',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Notes what was given, for Qt's
      'QGrpcInterceptorChainPrivate::Entry::Entry()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcinterceptorchainprivate-entry.html#Entry
      """
      #  QGrpcInterceptorChainPrivate::Entry::Entry()
      self._noteCreation(
          QGrpcInterceptorChainPrivate.Entry, lambda: Rituals.callFrom(
              'QtGrpc', 'ritual_ZN28QGrpcInterceptorChainPrivate5EntryC1Ev',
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

    @overload(THIS)
    def swap(self, other: QGrpcInterceptorChainPrivate.Entry) -> None:
      """
      Calls Qt's 'void QGrpcInterceptorChainPrivate::Entry::swap(Entry
      &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcinterceptorchainprivate-entry.html#swap

      Parameters
      ----------

      other : QGrpcInterceptorChainPrivate.Entry
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QGrpcInterceptorChainPrivate::Entry::swap(Entry &other)
      self.uglySide.call(
          'ritual_ZN28QGrpcInterceptorChainPrivate5Entry4swapERS0_',
          self._addressOf(other),
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcInterceptorChainPrivate'

  #  Qt's '~QGrpcInterceptorChainPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QGrpcInterceptorChainPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QGrpcInterceptorChainPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QtGrpc.InterceptorCapability)
  def hasHandlerFor(self, cap: QtGrpc.InterceptorCapability) -> bool:
    """
    Calls Qt's 'bool
    QGrpcInterceptorChainPrivate::hasHandlerFor(QtGrpc::InterceptorCapability
    cap) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchainprivate.html#hasHandlerFor

    Parameters
    ----------

    cap : QtGrpc.InterceptorCapability
      Passed on as its number.
    """
    #  bool QGrpcInterceptorChainPrivate::hasHandlerFor(QtGrpc::
    #      InterceptorCapability cap) const
    return self.uglySide.call(
        'ritual_ZNK28QGrpcInterceptorChainPrivate13hasHandlerForEN6QtGrpc21'
        'InterceptorCapabilityE',
        cap.value,
    )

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
    - Qt's 'QGrpcInterceptorChainPrivate::QGrpcInterceptorChainPrivate(const
      QGrpcInterceptorChainPrivate &other)': the compiler refuses code it
      writes itself for the class, where the file stands, and names no line
      of the ritual: call to deleted constructor of
      'QGrpcInterceptorChainPrivate::Entry'.
    - Qt's 'QGrpcInterceptorChainPrivate::QGrpcInterceptorChainPrivate()':
      the compiler refuses code it writes itself for the class, where the
      file stands, and names no line of the ritual: call to deleted
      constructor of 'QGrpcInterceptorChainPrivate::Entry'.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorChainPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QGrpcInterceptorChainPrivate::QGrpcInterceptorChainPrivate(const "
        "QGrpcInterceptorChainPrivate &other)': the compiler refuses code "
        "it writes itself for the class, where the file stands, and names "
        "no line of the ritual: call to deleted constructor of "
        "'QGrpcInterceptorChainPrivate::Entry'. Qt's "
        "'QGrpcInterceptorChainPrivate::QGrpcInterceptorChainPrivate()': "
        "the compiler refuses code it writes itself for the class, where "
        "the file stands, and names no line of the ritual: call to deleted "
        "constructor of 'QGrpcInterceptorChainPrivate::Entry'.")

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

  def clear(self) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorChainPrivate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchainprivate.html#clear
    """
    #  void QGrpcInterceptorChainPrivate::clear()
    self.uglySide.call('ritual_ZN28QGrpcInterceptorChainPrivate5clearEv')

  @staticmethod
  def add(*__, **_) -> Never:
    """
    Qt's 'bool QGrpcInterceptorChainPrivate::add(void *interceptor, DeleterFn
    deleter, QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding>
    bindings)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorChainPrivate.add' has no cute function yet. Qt's "
        "'bool QGrpcInterceptorChainPrivate::add(void *interceptor, "
        "DeleterFn deleter, QSpan<const "
        "QtGrpcPrivate::InterceptorCapabilityBinding> bindings)': takes a "
        "type Python has no way to hand over yet.")
