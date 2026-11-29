"""
QVertexIndexVector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVertexIndexVector to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QVertexIndexVector(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVertexIndexVector: a plain Python object standing in
  front of one C++ QVertexIndexVector.

  C++ hands a QVertexIndexVector around as a copy, so every C++
  QVertexIndexVector behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVertexIndexVector that has a ritual and that Python
  can call so far, 4 names in all: 'type', 'setDataUint', 'setDataUshort',
  'size'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QVertexIndexVector that Python can read are attributes, 3
  in all: 't', 'indices32', 'indices16'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const void *QVertexIndexVector::data() const': gives 'void', which
    has no cute class yet.
  - Qt's 'QVertexIndexVector::~QVertexIndexVector()': the destructor: Python
    removes its C++ QVertexIndexVector by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QVertexIndexVector is created at the first use, not by
    'QVertexIndexVector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVertexIndexVector back gives a copy the ritual made
    for Python, in a new cute QVertexIndexVector.
  - Each name of Qt's QVertexIndexVector that has no cute function yet,
    'data', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QVertexIndexVector, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QVertexIndexVector::Type' of Qt, with the 2 names Qt gives in
    it.
    """

    UnsignedInt = Kee[int](0)
    UnsignedShort = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVertexIndexVector'

  #  Qt's '~QVertexIndexVector()'. Naming it makes this a value class: Python
  #  owns every C++ QVertexIndexVector behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QVertexIndexVectorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVertexIndexVector, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  t = Field()
  indices32 = Field()
  indices16 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.GET
  def _getT(self) -> Type:
    """
    Reads Qt's data member 'QVertexIndexVector::Type QVertexIndexVector::t'.
    """
    #  reads the data member Type QVertexIndexVector::t
    return QVertexIndexVector.Type(self.uglySide.call(
        'ritual_get_18QVertexIndexVector1t',
    ))

  @indices32.GET
  def _getIndices32(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32> QVertexIndexVector::indices32' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVertexIndexVector. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<quint32> QVertexIndexVector::indices32
    address = self.uglySide.call('ritual_get_18QVertexIndexVector9indices32')
    return QList['quint32']._cuteInside(address, self)

  @indices16.GET
  def _getIndices16(self) -> QList['quint16']:
    """
    Reads Qt's data member 'QList<quint16> QVertexIndexVector::indices16' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVertexIndexVector. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<quint16> QVertexIndexVector::indices16
    address = self.uglySide.call('ritual_get_18QVertexIndexVector9indices16')
    return QList['quint16']._cuteInside(address, self)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QVertexIndexVector::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvertexindexvector.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QVertexIndexVector::type() const
    return QVertexIndexVector.Type(self.uglySide.call(
        'ritual_ZNK18QVertexIndexVector4typeEv',
    ))

  def size(self) -> int:
    """
    Calls Qt's 'int QVertexIndexVector::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvertexindexvector.html#size
    """
    #  int QVertexIndexVector::size() const
    return self.uglySide.call('ritual_ZNK18QVertexIndexVector4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.SET
  def _setT(self, value: Type) -> None:
    """
    Writes Qt's data member 'QVertexIndexVector::Type QVertexIndexVector::t'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVertexIndexVector.Type):
      raise TypeException('t', value, QVertexIndexVector.Type)
    #  writes the data member Type QVertexIndexVector::t
    self.uglySide.call('ritual_set_18QVertexIndexVector1t', value.value)

  @indices32.SET
  def _setIndices32(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32> QVertexIndexVector::indices32'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('indices32', value, QList['quint32'])
    #  writes the data member QList<quint32> QVertexIndexVector::indices32
    self.uglySide.call(
        'ritual_set_18QVertexIndexVector9indices32', self._valueOf(value),
    )

  @indices16.SET
  def _setIndices16(self, value: QList['quint16']) -> None:
    """
    Writes Qt's data member 'QList<quint16> QVertexIndexVector::indices16'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint16'](value)
    if not isinstance(value, QList['quint16']):
      raise TypeException('indices16', value, QList['quint16'])
    #  writes the data member QList<quint16> QVertexIndexVector::indices16
    self.uglySide.call(
        'ritual_set_18QVertexIndexVector9indices16', self._valueOf(value),
    )

  @overload(QList['quint32'])
  def setDataUint(self, data: QList['quint32']) -> None:
    """
    Calls Qt's 'void QVertexIndexVector::setDataUint(const QList<quint32>
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexindexvector.html#setDataUint

    Parameters
    ----------

    data : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVertexIndexVector::setDataUint(const QList<quint32> &data)
    self.uglySide.call(
        'ritual_ZN18QVertexIndexVector11setDataUintERK5QListIjE',
        self._valueOf(data),
    )

  @overload(QList['quint16'])
  def setDataUshort(self, data: QList['quint16']) -> None:
    """
    Calls Qt's 'void QVertexIndexVector::setDataUshort(const QList<quint16>
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexindexvector.html#setDataUshort

    Parameters
    ----------

    data : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVertexIndexVector::setDataUshort(const QList<quint16> &data)
    self.uglySide.call(
        'ritual_ZN18QVertexIndexVector13setDataUshortERK5QListItE',
        self._valueOf(data),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVertexIndexVector:
    """
    Gives a new QVertexIndexVector made by Qt's copy constructor: a C++
    QVertexIndexVector of its own, which Python owns, holding what this one
    holds.
    """
    return QVertexIndexVector(self)

  def __deepcopy__(self, memo: dict) -> QVertexIndexVector:
    """As '__copy__': C++ copies a QVertexIndexVector whole."""
    return QVertexIndexVector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVertexIndexVector::QVertexIndexVector()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexindexvector.html#QVertexIndexVector
    """
    #  QVertexIndexVector::QVertexIndexVector()
    self._noteCreation(QVertexIndexVector, lambda: Rituals.call(
        'ritual_ZN18QVertexIndexVectorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVertexIndexVector) -> None:
    """
    Notes what was given, for Qt's
    'QVertexIndexVector::QVertexIndexVector(const QVertexIndexVector
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexindexvector.html#QVertexIndexVector

    Parameters
    ----------

    other : QVertexIndexVector
      Passed on as a value: Qt reads the C++ QVertexIndexVector, which stays
      Python's own.
    """
    #  QVertexIndexVector::QVertexIndexVector(const QVertexIndexVector
    #      &other)
    self._noteCreation(QVertexIndexVector, lambda: Rituals.call(
        'ritual_ZN18QVertexIndexVectorC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'const void *QVertexIndexVector::data() const': gives 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QVertexIndexVector.data' has no cute function yet. Qt's 'const "
        "void *QVertexIndexVector::data() const': gives 'void', which has "
        "no cute class yet.")
