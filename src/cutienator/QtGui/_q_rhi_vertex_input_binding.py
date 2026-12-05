"""
QRhiVertexInputBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRhiVertexInputBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiVertexInputBinding: a plain Python object
  standing in front of one C++ QRhiVertexInputBinding.

  C++ hands a QRhiVertexInputBinding around as a copy, so every C++
  QRhiVertexInputBinding behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiVertexInputBinding that has a ritual and that
  Python can call so far, 8 names in all: 'stride', 'setStride',
  'classification', 'setClassification', 'instanceStepRate',
  'setInstanceStepRate', '__eq__', '__ne__'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QRhiVertexInputBinding that
  Python can read are attributes, 3 in all: 'm_stride', 'm_classification',
  'm_instanceStepRate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiVertexInputBinding::~QRhiVertexInputBinding()': the destructor:
    Python removes its C++ QRhiVertexInputBinding by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiVertexInputBinding is created at the first use, not by
    'QRhiVertexInputBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVertexInputBinding back gives a copy the ritual
    made for Python, in a new cute QRhiVertexInputBinding.
  """

  #  The enums Qt writes inside QRhiVertexInputBinding, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Classification(CuteNum):
    """
    The enum 'QRhiVertexInputBinding::Classification' of Qt, with the 2 names
    Qt gives in it.
    """

    PerVertex = Kee[int](0)
    PerInstance = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVertexInputBinding'

  #  What C++ makes a QRhiVertexInputBinding of, unasked, where a
  #  QRhiVertexInputBinding is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QRhiVertexInputBinding is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QRhiVertexInputBinding()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiVertexInputBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QRhiVertexInputBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVertexInputBinding, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_stride = Field()
  m_classification = Field()
  m_instanceStepRate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stride.GET
  def _getM_stride(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVertexInputBinding::m_stride'.
    """
    #  reads the data member quint32 QRhiVertexInputBinding::m_stride
    return self.uglySide.call('ritual_get_22QRhiVertexInputBinding8m_stride')

  @m_classification.GET
  def _getM_classification(self) -> Classification:
    """
    Reads Qt's data member 'QRhiVertexInputBinding::Classification
    QRhiVertexInputBinding::m_classification'.
    """
    #  reads the data member Classification
    #      QRhiVertexInputBinding::m_classification
    return QRhiVertexInputBinding.Classification(self.uglySide.call(
        'ritual_get_22QRhiVertexInputBinding16m_classification',
    ))

  @m_instanceStepRate.GET
  def _getM_instanceStepRate(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiVertexInputBinding::m_instanceStepRate'.
    """
    #  reads the data member quint32
    #      QRhiVertexInputBinding::m_instanceStepRate
    return self.uglySide.call(
        'ritual_get_22QRhiVertexInputBinding18m_instanceStepRate',
    )

  def stride(self) -> int:
    """
    Calls Qt's 'quint32 QRhiVertexInputBinding::stride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivertexinputbinding.html#stride
    """
    #  quint32 QRhiVertexInputBinding::stride() const
    return self.uglySide.call('ritual_ZNK22QRhiVertexInputBinding6strideEv')

  def classification(self) -> Classification:
    """
    Calls Qt's 'Classification QRhiVertexInputBinding::classification()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#classification

    Returns
    -------

    Classification
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Classification(number)'
      gives.
    """
    #  Classification QRhiVertexInputBinding::classification() const
    return QRhiVertexInputBinding.Classification(self.uglySide.call(
        'ritual_ZNK22QRhiVertexInputBinding14classificationEv',
    ))

  def instanceStepRate(self) -> int:
    """
    Calls Qt's 'quint32 QRhiVertexInputBinding::instanceStepRate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#instanceStepRate
    """
    #  quint32 QRhiVertexInputBinding::instanceStepRate() const
    return self.uglySide.call(
        'ritual_ZNK22QRhiVertexInputBinding16instanceStepRateEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stride.SET
  def _setM_stride(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVertexInputBinding::m_stride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stride', value, int)
    #  writes the data member quint32 QRhiVertexInputBinding::m_stride
    self.uglySide.call('ritual_set_22QRhiVertexInputBinding8m_stride', value)

  @m_classification.SET
  def _setM_classification(self, value: Classification) -> None:
    """
    Writes Qt's data member 'QRhiVertexInputBinding::Classification
    QRhiVertexInputBinding::m_classification'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiVertexInputBinding.Classification):
      raise TypeException(
          'm_classification', value, QRhiVertexInputBinding.Classification)
    #  writes the data member Classification
    #      QRhiVertexInputBinding::m_classification
    self.uglySide.call(
        'ritual_set_22QRhiVertexInputBinding16m_classification', value.value,
    )

  @m_instanceStepRate.SET
  def _setM_instanceStepRate(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiVertexInputBinding::m_instanceStepRate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceStepRate', value, int)
    #  writes the data member quint32
    #      QRhiVertexInputBinding::m_instanceStepRate
    self.uglySide.call(
        'ritual_set_22QRhiVertexInputBinding18m_instanceStepRate', value,
    )

  @overload(int)
  def setStride(self, s: int) -> None:
    """
    Calls Qt's 'void QRhiVertexInputBinding::setStride(quint32 s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#setStride

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QRhiVertexInputBinding::setStride(quint32 s)
    self.uglySide.call('ritual_ZN22QRhiVertexInputBinding9setStrideEj', s)

  @overload(Classification)
  def setClassification(self, c: Classification) -> None:
    """
    Calls Qt's 'void QRhiVertexInputBinding::setClassification(Classification
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#setClassification

    Parameters
    ----------

    c : Classification
      Passed on as its number.
    """
    #  void QRhiVertexInputBinding::setClassification(Classification c)
    self.uglySide.call(
        'ritual_ZN22QRhiVertexInputBinding17setClassificationENS_14Classifi'
        'cationE',
        c.value,
    )

  @overload(int)
  def setInstanceStepRate(self, rate: int) -> None:
    """
    Calls Qt's 'void QRhiVertexInputBinding::setInstanceStepRate(quint32
    rate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#setInstanceStepRate

    Parameters
    ----------

    rate : int
      Passed on as it is.
    """
    #  void QRhiVertexInputBinding::setInstanceStepRate(quint32 rate)
    self.uglySide.call(
        'ritual_ZN22QRhiVertexInputBinding19setInstanceStepRateEj', rate,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVertexInputBinding:
    """
    Gives a new QRhiVertexInputBinding made by Qt's copy constructor: a C++
    QRhiVertexInputBinding of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiVertexInputBinding(self)

  def __deepcopy__(self, memo: dict) -> QRhiVertexInputBinding:
    """As '__copy__': C++ copies a QRhiVertexInputBinding whole."""
    return QRhiVertexInputBinding(self)

  @overload(THIS)
  def __eq__(self, b: QRhiVertexInputBinding) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiVertexInputBinding &a, const
    QRhiVertexInputBinding &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#operator==

    Parameters
    ----------

    b : QRhiVertexInputBinding
      Passed on as a value: Qt reads the C++ QRhiVertexInputBinding, which
      stays Python's own.
    """
    #  bool operator==(const QRhiVertexInputBinding &a, const
    #      QRhiVertexInputBinding &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK22QRhiVertexInputBindingS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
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
  def __ne__(self, b: QRhiVertexInputBinding) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiVertexInputBinding &a, const
    QRhiVertexInputBinding &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#operator!=

    Parameters
    ----------

    b : QRhiVertexInputBinding
      Passed on as a value: Qt reads the C++ QRhiVertexInputBinding, which
      stays Python's own.
    """
    #  bool operator!=(const QRhiVertexInputBinding &a, const
    #      QRhiVertexInputBinding &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK22QRhiVertexInputBindingS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    'QRhiVertexInputBinding::QRhiVertexInputBinding()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#QRhiVertexInputBinding
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding()
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiVertexInputBindingC1Ev',
    ))

  @overload(int)
  @overload(int, Classification)
  @overload(int, Classification, int)
  def __init__(
      self,
      stride: int,
      cls: Classification = Classification.PerVertex,
      stepRate: int = 1,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
    Classification cls, quint32 stepRate)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#QRhiVertexInputBinding

    Parameters
    ----------

    stride : int
      Passed on as it is.

    cls : Classification
      Passed on as its number. May be left out, as in Qt: it is then
      Classification.PerVertex.

    stepRate : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
    #      Classification cls, quint32 stepRate)
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QRhiVertexInputBindingC1EjNS_14ClassificationEj',
        stride, cls.value, stepRate,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVertexInputBinding) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputBinding::QRhiVertexInputBinding(const
    QRhiVertexInputBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputbinding.html#QRhiVertexInputBinding

    Parameters
    ----------

    other : QRhiVertexInputBinding
      Passed on as a value: Qt reads the C++ QRhiVertexInputBinding, which
      stays Python's own.
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(const
    #      QRhiVertexInputBinding &other)
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiVertexInputBindingC1ERKS_',
        self._valueOf(other),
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
