"""
QV4::Heap::ComplexString binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4string_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::Heap::ComplexString to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ComplexString(QV4.Heap.String):
  """
  The cute side of Qt's QV4::Heap::ComplexString: a plain Python object
  standing in front of one C++ QV4::Heap::ComplexString.

  It is built on the cute 'QV4::Heap::String', as Qt's
  QV4::Heap::ComplexString is built on Qt's QV4::Heap::String, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::ComplexString that has a ritual and that
  Python can call so far, 1 name in all: 'init'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QV4::Heap::ComplexString that Python can read are
  attributes, 3 in all: 'left', 'right', 'len'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::ComplexString is created at the first use, not by
    'QV4::Heap::ComplexString(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::ComplexString.
  - Each name of Qt's QV4::Heap::ComplexString that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ComplexString'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ComplexString, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  left = Field()
  right = Field()
  len = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> Optional[QV4.Heap.String]:
    """
    Reads Qt's data member 'QV4::Heap::String *
    QV4::Heap::ComplexString::left'.
    """
    #  reads the data member String * QV4::Heap::ComplexString::left
    address = self.uglySide.call('ritual_get_3QV44Heap13ComplexString4left')
    return QV4.Heap.String._cuteAt(address)

  @right.GET
  def _getRight(self) -> Optional[QV4.Heap.String]:
    """
    Reads Qt's data member 'QV4::Heap::String *
    QV4::Heap::ComplexString::right'.
    """
    #  reads the data member String * QV4::Heap::ComplexString::right
    address = self.uglySide.call('ritual_get_3QV44Heap13ComplexString5right')
    return QV4.Heap.String._cuteAt(address)

  @len.GET
  def _getLen(self) -> int:
    """
    Reads Qt's data member 'int QV4::Heap::ComplexString::len'.
    """
    #  reads the data member int QV4::Heap::ComplexString::len
    return self.uglySide.call('ritual_get_3QV44Heap13ComplexString3len')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.SET
  def _setLeft(self, value: QV4.Heap.String) -> None:
    """
    Writes Qt's data member 'QV4::Heap::String *
    QV4::Heap::ComplexString::left'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.String, NoneType)):
      raise TypeException('left', value, QV4.Heap.String, NoneType)
    #  writes the data member String * QV4::Heap::ComplexString::left
    self.uglySide.call(
        'ritual_set_3QV44Heap13ComplexString4left', self._addressOf(value),
    )

  @right.SET
  def _setRight(self, value: QV4.Heap.String) -> None:
    """
    Writes Qt's data member 'QV4::Heap::String *
    QV4::Heap::ComplexString::right'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.String, NoneType)):
      raise TypeException('right', value, QV4.Heap.String, NoneType)
    #  writes the data member String * QV4::Heap::ComplexString::right
    self.uglySide.call(
        'ritual_set_3QV44Heap13ComplexString5right', self._addressOf(value),
    )

  @len.SET
  def _setLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Heap::ComplexString::len'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('len', value, int)
    #  writes the data member int QV4::Heap::ComplexString::len
    self.uglySide.call('ritual_set_3QV44Heap13ComplexString3len', value)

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
    Qt's 'QV4::Heap::ComplexString::ComplexString()': the compiler refuses
    its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.ComplexString.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::ComplexString::ComplexString()': the compiler refuses "
        "its ritual as it would be written here: call to deleted function "
        "'operator new'.")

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

  @overload(QV4.Heap.String, QV4.Heap.String)
  @overload(QV4.Heap.String, NoneType)
  @overload(NoneType, QV4.Heap.String)
  @overload(NoneType, NoneType)
  def init(
      self,
      l: Optional[QV4.Heap.String],
      n: Optional[QV4.Heap.String],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ComplexString::init(String *l, String *n)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-complexstring.html#init

    Parameters
    ----------

    l : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::ComplexString::init(String *l, String *n)
    self.uglySide.call(
        'ritual_ZN3QV44Heap13ComplexString4initEPNS0_6StringES3_',
        self._addressOf(l), self._addressOf(n),
    )

  @overload(QV4.Heap.String, int, int)
  @overload(NoneType, int, int)
  def init(
      self,
      ref: Optional[QV4.Heap.String],
      from_: int,
      len: int,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ComplexString::init(String *ref, int from,
    int len)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-complexstring.html#init

    Parameters
    ----------

    ref : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    from_ : int
      Passed on as it is.

    len : int
      Passed on as it is.
    """
    #  void QV4::Heap::ComplexString::init(String *ref, int from, int len)
    self.uglySide.call(
        'ritual_ZN3QV44Heap13ComplexString4initEPNS0_6StringEii',
        self._addressOf(ref), from_, len,
    )
