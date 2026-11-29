"""
QV4::Heap::QQmlEnumWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypewrapper_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::QQmlEnumWrapper to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlType

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlEnumWrapper(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::QQmlEnumWrapper: a plain Python object
  standing in front of one C++ QV4::Heap::QQmlEnumWrapper.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::QQmlEnumWrapper is built on Qt's QV4::Heap::Object, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::QQmlEnumWrapper that has a ritual and
  that Python can call so far, 3 names in all: 'init', 'destroy', 'type'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QV4::Heap::QQmlEnumWrapper
  that Python can read are attributes, 3 in all: 'typePrivate', 'enumIndex',
  'scoped'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::QQmlEnumWrapper is created at the first use, not by
    'QV4::Heap::QQmlEnumWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::QQmlEnumWrapper.
  - Each name of Qt's QV4::Heap::QQmlEnumWrapper that has no cute function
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
  __qt_class__ = 'QV4::Heap::QQmlEnumWrapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::QQmlEnumWrapper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  typePrivate = Field()
  enumIndex = Field()
  scoped = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typePrivate.GET
  def _getTypePrivate(self) -> Optional[QQmlTypePrivate]:
    """
    Reads Qt's data member 'const QQmlTypePrivate *
    QV4::Heap::QQmlEnumWrapper::typePrivate'.
    """
    #  reads the data member const QQmlTypePrivate *
    #      QV4::Heap::QQmlEnumWrapper::typePrivate
    address = self.uglySide.call(
        'ritual_get_3QV44Heap15QQmlEnumWrapper11typePrivate',
    )
    from . import QQmlTypePrivate
    return QQmlTypePrivate._cuteAt(address)

  @enumIndex.GET
  def _getEnumIndex(self) -> int:
    """
    Reads Qt's data member 'int QV4::Heap::QQmlEnumWrapper::enumIndex'.
    """
    #  reads the data member int QV4::Heap::QQmlEnumWrapper::enumIndex
    return self.uglySide.call(
        'ritual_get_3QV44Heap15QQmlEnumWrapper9enumIndex',
    )

  @scoped.GET
  def _getScoped(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Heap::QQmlEnumWrapper::scoped'.
    """
    #  reads the data member bool QV4::Heap::QQmlEnumWrapper::scoped
    return self.uglySide.call('ritual_get_3QV44Heap15QQmlEnumWrapper6scoped')

  def type(self) -> QQmlType:
    """
    Calls Qt's 'QQmlType QV4::Heap::QQmlEnumWrapper::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-qqmlenumwrapper.html#type

    Returns
    -------

    QQmlType
      A new cute QQmlType around the copy Qt gave back. Python owns it.
    """
    #  QQmlType QV4::Heap::QQmlEnumWrapper::type() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap15QQmlEnumWrapper4typeEv',
    )
    from . import QQmlType
    return QQmlType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typePrivate.SET
  def _setTypePrivate(self, value: QQmlTypePrivate) -> None:
    """
    Writes Qt's data member 'const QQmlTypePrivate *
    QV4::Heap::QQmlEnumWrapper::typePrivate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlTypePrivate
    if not isinstance(value, (QQmlTypePrivate, NoneType)):
      raise TypeException('typePrivate', value, QQmlTypePrivate, NoneType)
    #  writes the data member const QQmlTypePrivate *
    #      QV4::Heap::QQmlEnumWrapper::typePrivate
    self.uglySide.call(
        'ritual_set_3QV44Heap15QQmlEnumWrapper11typePrivate',
        self._addressOf(value),
    )

  @enumIndex.SET
  def _setEnumIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Heap::QQmlEnumWrapper::enumIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enumIndex', value, int)
    #  writes the data member int QV4::Heap::QQmlEnumWrapper::enumIndex
    self.uglySide.call(
        'ritual_set_3QV44Heap15QQmlEnumWrapper9enumIndex', value,
    )

  @scoped.SET
  def _setScoped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Heap::QQmlEnumWrapper::scoped'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scoped', value, bool)
    #  writes the data member bool QV4::Heap::QQmlEnumWrapper::scoped
    self.uglySide.call('ritual_set_3QV44Heap15QQmlEnumWrapper6scoped', value)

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
    Qt's 'QV4::Heap::QQmlEnumWrapper::QQmlEnumWrapper()': the compiler
    refuses its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.QQmlEnumWrapper.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::QQmlEnumWrapper::QQmlEnumWrapper()': the compiler "
        "refuses its ritual as it would be written here: call to deleted "
        "function 'operator new'.")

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

  def init(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::QQmlEnumWrapper::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-qqmlenumwrapper.html#init
    """
    #  void QV4::Heap::QQmlEnumWrapper::init()
    self.uglySide.call('ritual_ZN3QV44Heap15QQmlEnumWrapper4initEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::QQmlEnumWrapper::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qqmlenumwrapper.html#destroy
    """
    #  void QV4::Heap::QQmlEnumWrapper::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap15QQmlEnumWrapper7destroyEv')
