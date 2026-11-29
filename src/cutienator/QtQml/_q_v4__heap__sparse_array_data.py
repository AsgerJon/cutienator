"""
QV4::Heap::SparseArrayData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4arraydata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::SparseArrayData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class SparseArrayData(QV4.Heap.ArrayData):
  """
  The cute side of Qt's QV4::Heap::SparseArrayData: a plain Python object
  standing in front of one C++ QV4::Heap::SparseArrayData.

  It is built on the cute 'QV4::Heap::ArrayData', as Qt's
  QV4::Heap::SparseArrayData is built on Qt's QV4::Heap::ArrayData, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::SparseArrayData that has a ritual and
  that Python can call so far, 3 names in all: 'destroy', 'mappedIndex',
  'attributes'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::SparseArrayData is created at the first use, not by
    'QV4::Heap::SparseArrayData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::SparseArrayData.
  - Each name of Qt's QV4::Heap::SparseArrayData that has no cute function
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
  __qt_class__ = 'QV4::Heap::SparseArrayData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def mappedIndex(self, index: int) -> int:
    """
    Calls Qt's 'uint QV4::Heap::SparseArrayData::mappedIndex(uint index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sparsearraydata.html#mappedIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  uint QV4::Heap::SparseArrayData::mappedIndex(uint index) const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15SparseArrayData11mappedIndexEj', index,
    )

  @overload(int)
  def attributes(self, i: int) -> QV4.PropertyAttributes:
    """
    Calls Qt's 'PropertyAttributes
    QV4::Heap::SparseArrayData::attributes(uint i) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sparsearraydata.html#attributes

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QV4.PropertyAttributes
      A new cute QV4::PropertyAttributes around the copy Qt gave back. Python
      owns it.
    """
    #  PropertyAttributes QV4::Heap::SparseArrayData::attributes(uint i)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap15SparseArrayData10attributesEj', i,
    )
    return QV4.PropertyAttributes._cuteOwning(address)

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
    Qt's 'QV4::Heap::SparseArrayData::SparseArrayData()': the compiler
    refuses its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.SparseArrayData.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::SparseArrayData::SparseArrayData()': the compiler "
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::SparseArrayData::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sparsearraydata.html#destroy
    """
    #  void QV4::Heap::SparseArrayData::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap15SparseArrayData7destroyEv')
