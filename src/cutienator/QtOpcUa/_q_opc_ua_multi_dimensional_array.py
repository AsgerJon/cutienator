"""
QOpcUaMultiDimensionalArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuamultidimensionalarray.h, Qt 6.12.0. Changes made here are
#  lost, save 'valueArrayRef', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QOpcUaMultiDimensionalArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaMultiDimensionalArray: a plain Python object
  standing in front of one C++ QOpcUaMultiDimensionalArray.

  C++ hands a QOpcUaMultiDimensionalArray around as a copy, so every C++
  QOpcUaMultiDimensionalArray behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpcUaMultiDimensionalArray that has a ritual and
  that Python can call so far, 10 names in all: 'valueArray',
  'setValueArray', 'arrayIndex', 'value', 'setValue', 'isValid',
  'arrayDimensions', 'setArrayDimensions', '__eq__', 'valueArrayRef'. It can
  be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaMultiDimensionalArray
    &QOpcUaMultiDimensionalArray::operator=(const QOpcUaMultiDimensionalArray
    &rhs)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QOpcUaMultiDimensionalArray::~QOpcUaMultiDimensionalArray()': the
    destructor: Python removes its C++ QOpcUaMultiDimensionalArray by it, and
    has no other use for it.
  - Qt's 'QVariant QOpcUaMultiDimensionalArray::operator QVariant() const':
    an operator Python has no name for.

  What to expect
  --------------

  - The C++ QOpcUaMultiDimensionalArray is created at the first use, not by
    'QOpcUaMultiDimensionalArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaMultiDimensionalArray back gives a copy the
    ritual made for Python, in a new cute QOpcUaMultiDimensionalArray.
  - Qt's 'valueArrayRef' is written by hand: it gives the cute
    'QVariantList', which 'QList[QVariant]' is, standing for the list this
    object holds, not a copy, and a change made through it changes this
    object, as C++'s reference does. As in C++, it is the list this object
    holds at the call: Qt shares what a copy of this object holds until one
    of the two is changed, so a list asked for before this object was
    copied and then changed stands for what the copy holds, and must not be
    used once the copy is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaMultiDimensionalArray'

  #  Qt's '~QOpcUaMultiDimensionalArray()'. Naming it makes this a value
  #  class: Python owns every C++ QOpcUaMultiDimensionalArray behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QOpcUaMultiDimensionalArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def valueArray(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QOpcUaMultiDimensionalArray::valueArray()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#valueArray

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVariantList QOpcUaMultiDimensionalArray::valueArray() const
    address = self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArray10valueArrayEv',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  @overload(QList['quint32'])
  def arrayIndex(self, indices: QList['quint32']) -> int:
    """
    Calls Qt's 'int QOpcUaMultiDimensionalArray::arrayIndex(const
    QList<quint32> &indices) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#arrayIndex

    Parameters
    ----------

    indices : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  int QOpcUaMultiDimensionalArray::arrayIndex(const QList<quint32>
    #      &indices) const
    return self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArray10arrayIndexERK5QListIjE',
        self._valueOf(indices),
    )

  @overload(QList['quint32'])
  def value(self, indices: QList['quint32']) -> QVariant:
    """
    Calls Qt's 'QVariant QOpcUaMultiDimensionalArray::value(const
    QList<quint32> &indices) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#value

    Parameters
    ----------

    indices : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QOpcUaMultiDimensionalArray::value(const QList<quint32>
    #      &indices) const
    address = self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArray5valueERK5QListIjE',
        self._valueOf(indices),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QOpcUaMultiDimensionalArray::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#isValid
    """
    #  bool QOpcUaMultiDimensionalArray::isValid() const
    return self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArray7isValidEv',
    )

  def arrayDimensions(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QOpcUaMultiDimensionalArray::arrayDimensions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#arrayDimensions

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QOpcUaMultiDimensionalArray::arrayDimensions() const
    address = self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArray15arrayDimensionsEv',
    )
    return QList['quint32']._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QVariant])
  def setValueArray(self, valueArray: QList[QVariant]) -> None:
    """
    Calls Qt's 'void QOpcUaMultiDimensionalArray::setValueArray(const
    QVariantList &valueArray)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#setValueArray

    Parameters
    ----------

    valueArray : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaMultiDimensionalArray::setValueArray(const QVariantList
    #      &valueArray)
    self.uglySide.call(
        'ritual_ZN27QOpcUaMultiDimensionalArray13setValueArrayERK5QListI8QV'
        'ariantE',
        self._valueOf(valueArray),
    )

  @overload(QList['quint32'], QVariant)
  def setValue(self, indices: QList['quint32'], value: QVariant) -> bool:
    """
    Calls Qt's 'bool QOpcUaMultiDimensionalArray::setValue(const
    QList<quint32> &indices, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#setValue

    Parameters
    ----------

    indices : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QOpcUaMultiDimensionalArray::setValue(const QList<quint32>
    #      &indices, const QVariant &value)
    return self.uglySide.call(
        'ritual_ZN27QOpcUaMultiDimensionalArray8setValueERK5QListIjERK8QVar'
        'iant',
        self._valueOf(indices), self._valueOf(value),
    )

  @overload(QList['quint32'])
  def setArrayDimensions(self, arrayDimensions: QList['quint32']) -> None:
    """
    Calls Qt's 'void QOpcUaMultiDimensionalArray::setArrayDimensions(const
    QList<quint32> &arrayDimensions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html

    Parameters
    ----------

    arrayDimensions : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaMultiDimensionalArray::setArrayDimensions(const
    #      QList<quint32> &arrayDimensions)
    self.uglySide.call(
        'ritual_ZN27QOpcUaMultiDimensionalArray18setArrayDimensionsERK5QLis'
        'tIjE',
        self._valueOf(arrayDimensions),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaMultiDimensionalArray:
    """
    Gives a new QOpcUaMultiDimensionalArray made by Qt's copy constructor: a
    C++ QOpcUaMultiDimensionalArray of its own, which Python owns, holding
    what this one holds.
    """
    return QOpcUaMultiDimensionalArray(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaMultiDimensionalArray:
    """As '__copy__': C++ copies a QOpcUaMultiDimensionalArray whole."""
    return QOpcUaMultiDimensionalArray(self)

  @overload(THIS)
  def __eq__(self, other: QOpcUaMultiDimensionalArray) -> bool:
    """
    Calls Qt's 'bool QOpcUaMultiDimensionalArray::operator==(const
    QOpcUaMultiDimensionalArray &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#operator==

    Parameters
    ----------

    other : QOpcUaMultiDimensionalArray
      Passed on as a value: Qt reads the C++ QOpcUaMultiDimensionalArray,
      which stays Python's own.
    """
    #  bool QOpcUaMultiDimensionalArray::operator==(const
    #      QOpcUaMultiDimensionalArray &other) const
    return self.uglySide.call(
        'ritual_ZNK27QOpcUaMultiDimensionalArrayeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html
    """
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray()
    self._noteCreation(QOpcUaMultiDimensionalArray, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN27QOpcUaMultiDimensionalArrayC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpcUaMultiDimensionalArray) -> None:
    """
    Calls Qt's
    'QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    QOpcUaMultiDimensionalArray &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html

    Parameters
    ----------

    other : QOpcUaMultiDimensionalArray
      Passed on as a value: Qt reads the C++ QOpcUaMultiDimensionalArray,
      which stays Python's own.
    """
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    #      QOpcUaMultiDimensionalArray &other)
    self._noteCreation(QOpcUaMultiDimensionalArray, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN27QOpcUaMultiDimensionalArrayC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QList[QVariant], QList['quint32'])
  def __init__(
      self,
      valueArray: QList[QVariant],
      arrayDimensions: QList['quint32'],
  ) -> None:
    """
    Calls Qt's
    'QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    QVariantList &valueArray, const QList<quint32> &arrayDimensions)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html

    Parameters
    ----------

    valueArray : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    arrayDimensions : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    #      QVariantList &valueArray, const QList<quint32> &arrayDimensions)
    self._noteCreation(QOpcUaMultiDimensionalArray, lambda: Rituals.callFrom(
        'QtOpcUa',
        'ritual_ZN27QOpcUaMultiDimensionalArrayC1ERK5QListI8QVariantERKS0_I'
        'jE',
        self._valueOf(valueArray), self._valueOf(arrayDimensions),
    ))
    self._getUglySide()

  @overload(QList['quint32'])
  def __init__(self, arrayDimensions: QList['quint32']) -> None:
    """
    Calls Qt's
    'QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    QList<quint32> &arrayDimensions)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html

    Parameters
    ----------

    arrayDimensions : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    #      QList<quint32> &arrayDimensions)
    self._noteCreation(QOpcUaMultiDimensionalArray, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN27QOpcUaMultiDimensionalArrayC1ERK5QListIjE',
        self._valueOf(arrayDimensions),
    ))
    self._getUglySide()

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

  def valueArrayRef(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList &QOpcUaMultiDimensionalArray::valueArrayRef()'.
    Written by hand on 2026-12-07: Qt gives the list this object holds, not
    a copy, and so does this function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamultidimensionalarray.html#valueArrayRef

    Returns
    -------

    QList[QVariant]
      The cute 'QVariantList' standing for the list this
      QOpcUaMultiDimensionalArray holds itself: a change made through it, as
      'append', changes this QOpcUaMultiDimensionalArray, as in C++. It
      keeps this object alive while it is held, and Python never removes the
      C++ list.
    """
    #  QVariantList &QOpcUaMultiDimensionalArray::valueArrayRef()
    address = self.uglySide.call(
        'ritual_ZN27QOpcUaMultiDimensionalArray13valueArrayRefEv',
    )
    return QList[QVariant]._cuteInside(address, self)
