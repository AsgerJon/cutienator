"""
QMatrix3x4 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, after QtGui/qgenericmatrix.h, Qt
#  6.12.0, in the shape of the class file of QMatrix3x3: ClassGenerator
#  writes no class for a class template, and Qt's QMatrix3x4 is the
#  specialization QGenericMatrix<3, 4, float> of one. Kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Sequence, Tuple, Union

  from . import QMatrix2x3, QMatrix2x4, QMatrix3x3, QMatrix4x3
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix2x3 = WAIT['QMatrix2x3']
  QMatrix3x3 = WAIT['QMatrix3x3']

#  The 12 numbers of a QMatrix3x4, as C has them, for a call that reads or
#  writes all of them at once.
_TwelveFloats = ctypes.c_float * 12


class QMatrix3x4(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMatrix3x4: a plain Python object standing in front
  of one C++ QMatrix3x4, which is Qt's name for the specialization
  QGenericMatrix<3, 4, float> of the class template QGenericMatrix: 3 columns
  and 4 rows of float numbers.

  C++ hands a QMatrix3x4 around as a copy, so every C++ QMatrix3x4 behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  Written by hand on 2026-12-22, whole, on the hand rituals of
  'q_matrix3x4.cpp', each calling the function of QGenericMatrix<3, 4,
  float> it names.

  What exists
  -----------

  Every function of Qt's QGenericMatrix that has a ritual for QMatrix3x4
  and that Python can call, 22 names in all: '__call__', '__getitem__',
  '__setitem__', 'isIdentity', 'setToIdentity', 'fill', 'transposed',
  '__iadd__', '__isub__', '__imul__', '__itruediv__', '__eq__', '__ne__',
  'copyDataTo', 'data', 'constData', '__add__', '__sub__', '__mul__',
  '__rmul__', '__neg__', '__truediv__'. It can be made from Python, in 4
  ways; see '__init__'.

  What has no ritual
  ------------------

  - Qt's 'QDebug operator<<(QDebug dbg, const QGenericMatrix<N, M, T> &m)'
    and the two operators of QDataStream: templates over every
    QGenericMatrix, not written for QMatrix3x4.
  - Qt's operator* of this and a QMatrix4x3: what it gives is a
    QGenericMatrix<4, 4, float>, which Qt has no name for and which has no
    cute class. 'QMatrix4x4(this) * QMatrix4x4(that)' is the same matrix.

  What to expect
  --------------

  - The C++ QMatrix3x4 is created at the first use, not by
    'QMatrix3x4(...)'; a copy of another one at once, as C++ does.
  - A wrong argument is refused in Python, with 'DispatchException' or
    'TypeException', and never reaches C++.
  - Qt only asserts that a row is 0, 1, 2 or 3 and a column 0, 1 or 2; Python
    refuses any other with 'IndexError' before C++, as C++ would read or
    write outside the matrix.
  - 'matrix(row, column)' reads an element, as C++ reads it;
    'matrix[row, column]' reads it too, and 'matrix[row, column] = value'
    writes it, as C++ writes 'matrix(row, column) = value'.
  - 'data' and 'constData' give the 12 numbers as Qt keeps them, column by
    column, in a list; 'copyDataTo' gives them row by row, as Qt writes
    them. Each is a copy: a change made to the list does not reach the
    matrix.
  - A function giving a QMatrix3x4 back gives a copy the ritual made for
    Python, in a new cute QMatrix3x4.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _matrixSpot(row: Any, column: Any) -> Tuple[int, int]:
    """
    Gives the row and the column of an element, whole numbers, the row 0, 1,
    2 or 3 and the column 0, 1 or 2. Anything else is refused: Qt only
    asserts it, and C++ would read or write outside the matrix.

    Raises
    ------

    TypeException
      The row or the column is no whole number.

    IndexError
      The matrix has no such row or no such column.
    """
    for name, value, count in (('row', row, 4), ('column', column, 3)):
      if isinstance(value, bool) or not isinstance(value, int):
        raise TypeException(name, value, int)
      if not 0 <= value < count:
        infoSpec = """A QMatrix3x4 has the %ss 0 to %d, not %d."""
        raise IndexError(infoSpec % (name, count - 1, value))
    return row, column

  @staticmethod
  def _matrixNumbers(values: Sequence[Any]) -> Any:
    """
    Gives the 12 numbers of 'values' as C has them, for Qt's constructor
    reading 12 numbers, row by row.

    Raises
    ------

    TypeException
      A number is no int or float.

    ValueError
      'values' holds other than 12 numbers: Qt reads exactly 12.
    """
    if len(values) != 12:
      infoSpec = """Qt's 'QMatrix3x4(const float *values)' reads 12
      numbers, row by row; %d were given."""
      raise ValueError(' '.join((infoSpec % len(values)).split()))
    for value in values:
      if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeException('values', value, float)
    return _TwelveFloats(*values)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for: Qt's name for
  #  QGenericMatrix<3, 4, float>.
  __qt_class__ = 'QMatrix3x4'

  #  Its columns and its rows, 'N' and 'M' of Qt's class template.
  __matrix_size__ = (3, 4)

  #  Qt's '~QGenericMatrix()' for QMatrix3x4. Naming it makes this a value
  #  class: Python owns every C++ QMatrix3x4 behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_cute_matrix3x4_delete'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QGenericMatrix<3, 4, float>::isIdentity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#isIdentity
    """
    #  bool QGenericMatrix<3, 4, float>::isIdentity() const
    return self.uglySide.call('ritual_cute_matrix3x4_is_identity')

  def transposed(self) -> QMatrix4x3:
    """
    Calls Qt's 'QGenericMatrix<4, 3, float> QGenericMatrix<3, 4,
    float>::transposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#transposed

    Returns
    -------

    QMatrix4x3
      A new cute QMatrix4x3 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<4, 3, float> QGenericMatrix<3, 4, float>::transposed()
    #      const
    address = self.uglySide.call('ritual_cute_matrix3x4_transposed')
    from . import QMatrix4x3
    return QMatrix4x3._cuteOwning(address)

  def copyDataTo(self) -> List[float]:
    """
    Calls Qt's 'void QGenericMatrix<3, 4, float>::copyDataTo(float *values)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#copyDataTo

    Returns
    -------

    List[float]
      The 12 numbers Qt wrote to 'values', row by row: the first row, then
      the second, then the third, then the fourth.
    """
    #  void QGenericMatrix<3, 4, float>::copyDataTo(float *values) const
    values = _TwelveFloats()
    self.uglySide.call(
        'ritual_cute_matrix3x4_copy_data_to', ctypes.addressof(values),
    )
    return [*values]

  def data(self) -> List[float]:
    """
    Calls Qt's 'const float *QGenericMatrix<3, 4, float>::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#data

    Returns
    -------

    List[float]
      The 12 numbers Qt keeps at the address it gave back, read at once, in
      Qt's order: column by column, the first column, then the second, then
      the third. A copy: write an element by 'matrix[row, column] = value'.
    """
    #  const float *QGenericMatrix<3, 4, float>::data() const
    address = self.uglySide.call('ritual_cute_matrix3x4_data')
    return [*_TwelveFloats.from_address(address)]

  def constData(self) -> List[float]:
    """
    Calls Qt's 'const float *QGenericMatrix<3, 4, float>::constData()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#constData

    Returns
    -------

    List[float]
      The 12 numbers Qt keeps at the address it gave back, read at once,
      column by column, as 'data' gives them.
    """
    #  const float *QGenericMatrix<3, 4, float>::constData() const
    address = self.uglySide.call('ritual_cute_matrix3x4_const_data')
    return [*_TwelveFloats.from_address(address)]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setToIdentity(self) -> None:
    """
    Calls Qt's 'void QGenericMatrix<3, 4, float>::setToIdentity()'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#setToIdentity
    """
    #  void QGenericMatrix<3, 4, float>::setToIdentity()
    self.uglySide.call('ritual_cute_matrix3x4_set_to_identity')

  @overload(float)
  def fill(self, value: float) -> None:
    """
    Calls Qt's 'void QGenericMatrix<3, 4, float>::fill(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#fill

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QGenericMatrix<3, 4, float>::fill(float value)
    self.uglySide.call('ritual_cute_matrix3x4_fill', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMatrix3x4:
    """
    Gives a new QMatrix3x4 made by the copy constructor C++ writes for it: a
    C++ QMatrix3x4 of its own, which Python owns, holding what this one
    holds.
    """
    return QMatrix3x4(self)

  def __deepcopy__(self, memo: dict) -> QMatrix3x4:
    """As '__copy__': C++ copies a QMatrix3x4 whole."""
    return QMatrix3x4(self)

  @overload(int, int)
  def __call__(self, row: int, column: int) -> float:
    """
    Calls Qt's 'const float &QGenericMatrix<3, 4, float>::operator()(int
    row, int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator()

    Parameters
    ----------

    row : int
      0, 1, 2 or 3; any other is refused with 'IndexError'.

    column : int
      0, 1 or 2; any other is refused with 'IndexError'.
    """
    #  const float &QGenericMatrix<3, 4, float>::operator()(int row, int
    #      column) const
    row, column = QMatrix3x4._matrixSpot(row, column)
    return self.uglySide.call('ritual_cute_matrix3x4_at', row, column)

  def __getitem__(self, spot: Tuple[int, int]) -> float:
    """
    Reads an element, as 'matrix[row, column]', by Qt's 'const float
    &QGenericMatrix<3, 4, float>::operator()(int row, int column) const';
    the same as 'matrix(row, column)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator()

    Parameters
    ----------

    spot : Tuple[int, int]
      The row, 0, 1, 2 or 3, and the column, 0, 1 or 2.

    Raises
    ------

    TypeException
      'spot' is no tuple of two whole numbers.

    IndexError
      The matrix has no such row or no such column.
    """
    #  const float &QGenericMatrix<3, 4, float>::operator()(int row, int
    #      column) const
    if not isinstance(spot, tuple) or len(spot) != 2:
      raise TypeException('spot', spot, tuple)
    row, column = QMatrix3x4._matrixSpot(*spot)
    return self.uglySide.call('ritual_cute_matrix3x4_at', row, column)

  def __setitem__(self, spot: Tuple[int, int], value: float) -> None:
    """
    Writes an element, as 'matrix[row, column] = value', by Qt's 'float
    &QGenericMatrix<3, 4, float>::operator()(int row, int column)', as C++
    writes 'matrix(row, column) = value'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator()

    Parameters
    ----------

    spot : Tuple[int, int]
      The row, 0, 1, 2 or 3, and the column, 0, 1 or 2.

    value : float
      Passed on as a float; an int is taken as its float.

    Raises
    ------

    TypeException
      'spot' is no tuple of two whole numbers, or 'value' is no number.

    IndexError
      The matrix has no such row or no such column.
    """
    #  float &QGenericMatrix<3, 4, float>::operator()(int row, int column)
    if not isinstance(spot, tuple) or len(spot) != 2:
      raise TypeException('spot', spot, tuple)
    row, column = QMatrix3x4._matrixSpot(*spot)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('value', value, float)
    self.uglySide.call(
        'ritual_cute_matrix3x4_set_at', row, column, float(value),
    )

  @overload(THIS)
  def __iadd__(self, other: QMatrix3x4) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4,
    float>::operator+=(const QGenericMatrix<3, 4, float> &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator+=

    Parameters
    ----------

    other : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.
    """
    #  QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4, float>::operator+=(
    #      const QGenericMatrix<3, 4, float> &other)
    self.uglySide.call(
        'ritual_cute_matrix3x4_add_assign', self._valueOf(other),
    )
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __isub__(self, other: QMatrix3x4) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4,
    float>::operator-=(const QGenericMatrix<3, 4, float> &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator-=

    Parameters
    ----------

    other : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.
    """
    #  QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4, float>::operator-=(
    #      const QGenericMatrix<3, 4, float> &other)
    self.uglySide.call(
        'ritual_cute_matrix3x4_subtract_assign', self._valueOf(other),
    )
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __imul__(self, factor: float) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4,
    float>::operator*=(float factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator*=

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4, float>::operator*=(
    #      float factor)
    self.uglySide.call('ritual_cute_matrix3x4_multiply_assign', factor)
    return self

  @overload.fallback
  def __imul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __itruediv__(self, divisor: float) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4,
    float>::operator/=(float divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator/=

    Parameters
    ----------

    divisor : float
      Passed on as it is.
    """
    #  QGenericMatrix<3, 4, float> &QGenericMatrix<3, 4, float>::operator/=(
    #      float divisor)
    self.uglySide.call('ritual_cute_matrix3x4_divide_assign', divisor)
    return self

  @overload.fallback
  def __itruediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, other: QMatrix3x4) -> bool:
    """
    Calls Qt's 'bool QGenericMatrix<3, 4, float>::operator==(const
    QGenericMatrix<3, 4, float> &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator==

    Parameters
    ----------

    other : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.
    """
    #  bool QGenericMatrix<3, 4, float>::operator==(const QGenericMatrix<3,
    #      4, float> &other) const
    return self.uglySide.call(
        'ritual_cute_matrix3x4_equal', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QMatrix3x4) -> bool:
    """
    Calls Qt's 'bool QGenericMatrix<3, 4, float>::operator!=(const
    QGenericMatrix<3, 4, float> &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator!=

    Parameters
    ----------

    other : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.
    """
    #  bool QGenericMatrix<3, 4, float>::operator!=(const QGenericMatrix<3,
    #      4, float> &other) const
    return self.uglySide.call(
        'ritual_cute_matrix3x4_not_equal', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __add__(self, m2: QMatrix3x4) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator+(const
    QGenericMatrix<3, 4, float> &m1, const QGenericMatrix<3, 4, float>
    &m2)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator+

    Parameters
    ----------

    m2 : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator+(const QGenericMatrix<3, 4,
    #      float> &m1, const QGenericMatrix<3, 4, float> &m2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_add',
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    return QMatrix3x4._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, m2: QMatrix3x4) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator-(const
    QGenericMatrix<3, 4, float> &m1, const QGenericMatrix<3, 4, float>
    &m2)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator-

    Parameters
    ----------

    m2 : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator-(const QGenericMatrix<3, 4,
    #      float> &m1, const QGenericMatrix<3, 4, float> &m2)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_subtract',
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    return QMatrix3x4._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QMatrix2x3)
  @overload(QMatrix3x3)
  def __mul__(
      self,
      m2: Union[QMatrix2x3, QMatrix3x3],
  ) -> Union[QMatrix2x4, QMatrix3x4]:
    """
    Calls Qt's 'QGenericMatrix<M1, M2, T> operator*(const QGenericMatrix<N,
    M2, T> &m1, const QGenericMatrix<M1, N, T> &m2)' with N 3, M2 4 and T
    float: the product with a matrix of 3 rows, which has the columns of that
    one and the 4 rows of this one.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator*

    Parameters
    ----------

    m2 : Union[QMatrix2x3, QMatrix3x3]
      Passed on as a value: Qt reads the C++ matrix, which stays Python's
      own.

    Returns
    -------

    Union[QMatrix2x4, QMatrix3x4]
      A QMatrix2x4 for a QMatrix2x3, a QMatrix3x4 for a QMatrix3x3, around
      the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<M1, M2, T> operator*(const QGenericMatrix<N, M2,
    #      T> &m1, const QGenericMatrix<M1, N, T> &m2)
    columns, _ = m2.__matrix_size__
    address = Rituals.callFrom(
        'QtGui',
        'ritual_cute_matrix3x4_times_matrix%dx3' % columns,
        CuteMixin._valueOf(self), CuteMixin._valueOf(m2),
    )
    from . import QMatrix2x4
    made = {2: QMatrix2x4, 3: QMatrix3x4}[columns]
    return made._cuteOwning(address)

  @overload(float)
  def __mul__(self, factor: float) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator*(const
    QGenericMatrix<3, 4, float> &matrix, float factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator*(const QGenericMatrix<3, 4,
    #      float> &matrix, float factor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_times_factor',
        CuteMixin._valueOf(self), factor,
    )
    return QMatrix3x4._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __rmul__(self, factor: float) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator*(float factor, const
    QGenericMatrix<3, 4, float> &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator*

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator*(float factor, const
    #      QGenericMatrix<3, 4, float> &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_factor_times',
        factor, CuteMixin._valueOf(self),
    )
    return QMatrix3x4._cuteOwning(address)

  @overload.fallback
  def __rmul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __neg__(self) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator-(const
    QGenericMatrix<3, 4, float> &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator-

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator-(const QGenericMatrix<3, 4,
    #      float> &matrix)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_negate', CuteMixin._valueOf(self),
    )
    return QMatrix3x4._cuteOwning(address)

  @overload(float)
  def __truediv__(self, divisor: float) -> QMatrix3x4:
    """
    Calls Qt's 'QGenericMatrix<3, 4, float> operator/(const
    QGenericMatrix<3, 4, float> &matrix, float divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#operator/

    Parameters
    ----------

    divisor : float
      Passed on as it is.

    Returns
    -------

    QMatrix3x4
      A new cute QMatrix3x4 around the copy Qt gave back. Python owns it.
    """
    #  QGenericMatrix<3, 4, float> operator/(const QGenericMatrix<3, 4,
    #      float> &matrix, float divisor)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_divide',
        CuteMixin._valueOf(self), divisor,
    )
    return QMatrix3x4._cuteOwning(address)

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QGenericMatrix<3, 4,
    float>::QGenericMatrix()', which is called at the first use: the
    identity.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#QGenericMatrix
    """
    #  QGenericMatrix<3, 4, float>::QGenericMatrix()
    self._noteCreation(QMatrix3x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_new',
    ))

  @overload(Qt.Initialization)
  def __init__(self, a0: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's 'QGenericMatrix<3, 4,
    float>::QGenericMatrix(Qt::Initialization)', which is called at the
    first use: the numbers are left as the memory holds them, as in C++.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#QGenericMatrix

    Parameters
    ----------

    a0 : Qt.Initialization
      Passed on as its number.
    """
    #  QGenericMatrix<3, 4, float>::QGenericMatrix(Qt::Initialization)
    self._noteCreation(QMatrix3x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_new_initialization', a0.value,
    ))

  @overload(THIS)
  def __init__(self, other: QMatrix3x4) -> None:
    """
    Calls the copy constructor C++ writes for QGenericMatrix<3, 4, float>
    at once, as C++ does: a change made to the other one later does not
    reach this one.

    Parameters
    ----------

    other : QMatrix3x4
      Passed on as a value: Qt reads the C++ QMatrix3x4, which stays
      Python's own.
    """
    #  QGenericMatrix<3, 4, float>::QGenericMatrix(const QGenericMatrix<3,
    #      4, float> &other)
    self._noteCreation(QMatrix3x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_copy', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(list)
  @overload(tuple)
  def __init__(self, values: Sequence[float]) -> None:
    """
    Notes what was given, for Qt's 'QGenericMatrix<3, 4,
    float>::QGenericMatrix(const float *values)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qgenericmatrix.html#QGenericMatrix

    Parameters
    ----------

    values : Sequence[float]
      A list or tuple of exactly 12 numbers, row by row, as Qt reads them:
      the first row, then the second, then the third, then the fourth. They
      are copied at once, so a change made to the list later does not reach
      the matrix. Other than 12 is refused with 'ValueError', anything but an
      int or a float with 'TypeException'.
    """
    #  QGenericMatrix<3, 4, float>::QGenericMatrix(const float *values)
    numbers = QMatrix3x4._matrixNumbers(values)
    self._noteCreation(QMatrix3x4, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_matrix3x4_new_values',
        ctypes.addressof(numbers),
    ))


#  Qt's 'QList<QMatrix3x4>': the list of QMatrix3x4, which
#  'QList[QMatrix3x4]' gives. It is made here, so that there is one as soon
#  as there can be a QMatrix3x4.
QList.createSpecialization(
    QMatrix3x4, 'value',
    make='ritual_cute_matrix3x4_list_make',
    add='ritual_cute_matrix3x4_list_add',
    size='ritual_cute_matrix3x4_list_size',
    at='ritual_cute_matrix3x4_list_at',
    drop='ritual_cute_matrix3x4_list_drop',
)
