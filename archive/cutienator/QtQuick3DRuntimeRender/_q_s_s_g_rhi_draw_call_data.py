"""
QSSGRhiDrawCallData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiDrawCallData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiDrawCallData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiDrawCallData: a plain Python object standing
  in front of one C++ QSSGRhiDrawCallData.

  C++ hands a QSSGRhiDrawCallData around as a copy, so every C++
  QSSGRhiDrawCallData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiDrawCallData that has a ritual and that
  Python can call so far, 1 name in all: 'reset'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRhiDrawCallData
  that Python can read are attributes, 7 in all: 'ubuf', 'srb', 'bindings',
  'pipeline', 'renderTargetDescriptionHash', 'renderTargetDescription', 'ps';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiDrawCallData::~QSSGRhiDrawCallData()': the destructor:
    Python removes its C++ QSSGRhiDrawCallData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiDrawCallData is created at the first use, not by
    'QSSGRhiDrawCallData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiDrawCallData back gives a copy the ritual made
    for Python, in a new cute QSSGRhiDrawCallData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiDrawCallData'

  #  Qt's '~QSSGRhiDrawCallData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiDrawCallData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRhiDrawCallDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiDrawCallData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ubuf = Field()
  srb = Field()
  bindings = Field()
  pipeline = Field()
  renderTargetDescriptionHash = Field()
  renderTargetDescription = Field()
  ps = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ubuf.GET
  def _getUbuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSSGRhiDrawCallData::ubuf'.
    """
    #  reads the data member QRhiBuffer * QSSGRhiDrawCallData::ubuf
    address = self.uglySide.call('ritual_get_19QSSGRhiDrawCallData4ubuf')
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @srb.GET
  def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGRhiDrawCallData::srb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGRhiDrawCallData::srb
    address = self.uglySide.call('ritual_get_19QSSGRhiDrawCallData3srb')
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @bindings.GET
  def _getBindings(self) -> QSSGRhiShaderResourceBindingList:
    """
    Reads Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRhiDrawCallData::bindings' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiDrawCallData. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiShaderResourceBindingList
    #      QSSGRhiDrawCallData::bindings
    address = self.uglySide.call('ritual_get_19QSSGRhiDrawCallData8bindings')
    from . import QSSGRhiShaderResourceBindingList
    return QSSGRhiShaderResourceBindingList._cuteInside(address, self)

  @pipeline.GET
  def _getPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QSSGRhiDrawCallData::pipeline'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QSSGRhiDrawCallData::pipeline
    address = self.uglySide.call('ritual_get_19QSSGRhiDrawCallData8pipeline')
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @renderTargetDescriptionHash.GET
  def _getRenderTargetDescriptionHash(self) -> int:
    """
    Reads Qt's data member 'size_t
    QSSGRhiDrawCallData::renderTargetDescriptionHash'.
    """
    #  reads the data member size_t
    #      QSSGRhiDrawCallData::renderTargetDescriptionHash
    return self.uglySide.call(
        'ritual_get_19QSSGRhiDrawCallData27renderTargetDescriptionHash',
    )

  @renderTargetDescription.GET
  def _getRenderTargetDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGRhiDrawCallData::renderTargetDescription' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRhiDrawCallData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGRhiDrawCallData::renderTargetDescription
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiDrawCallData23renderTargetDescription',
    )
    return QList['quint32']._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGRhiDrawCallData::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRhiDrawCallData. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      QSSGRhiDrawCallData::ps
    address = self.uglySide.call('ritual_get_19QSSGRhiDrawCallData2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ubuf.SET
  def _setUbuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSSGRhiDrawCallData::ubuf'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('ubuf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSSGRhiDrawCallData::ubuf
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData4ubuf', self._addressOf(value),
    )

  @srb.SET
  def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGRhiDrawCallData::srb'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException('srb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGRhiDrawCallData::srb
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData3srb', self._addressOf(value),
    )

  @bindings.SET
  def _setBindings(self, value: QSSGRhiShaderResourceBindingList) -> None:
    """
    Writes Qt's data member 'QSSGRhiShaderResourceBindingList
    QSSGRhiDrawCallData::bindings'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiShaderResourceBindingList
    if not isinstance(value, QSSGRhiShaderResourceBindingList):
      raise TypeException(
          'bindings', value, QSSGRhiShaderResourceBindingList)
    #  writes the data member QSSGRhiShaderResourceBindingList
    #      QSSGRhiDrawCallData::bindings
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData8bindings', self._valueOf(value),
    )

  @pipeline.SET
  def _setPipeline(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QSSGRhiDrawCallData::pipeline'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException('pipeline', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QSSGRhiDrawCallData::pipeline
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData8pipeline', self._addressOf(value),
    )

  @renderTargetDescriptionHash.SET
  def _setRenderTargetDescriptionHash(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QSSGRhiDrawCallData::renderTargetDescriptionHash'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderTargetDescriptionHash', value, int)
    #  writes the data member size_t
    #      QSSGRhiDrawCallData::renderTargetDescriptionHash
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData27renderTargetDescriptionHash',
        value,
    )

  @renderTargetDescription.SET
  def _setRenderTargetDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGRhiDrawCallData::renderTargetDescription'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('renderTargetDescription', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGRhiDrawCallData::renderTargetDescription
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData23renderTargetDescription',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGRhiDrawCallData::ps'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      QSSGRhiDrawCallData::ps
    self.uglySide.call(
        'ritual_set_19QSSGRhiDrawCallData2ps', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiDrawCallData:
    """
    Gives a new QSSGRhiDrawCallData made by Qt's copy constructor: a C++
    QSSGRhiDrawCallData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiDrawCallData(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiDrawCallData:
    """As '__copy__': C++ copies a QSSGRhiDrawCallData whole."""
    return QSSGRhiDrawCallData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDrawCallData::QSSGRhiDrawCallData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidrawcalldata.html#QSSGRhiDrawCallData
    """
    #  QSSGRhiDrawCallData::QSSGRhiDrawCallData()
    self._noteCreation(QSSGRhiDrawCallData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiDrawCallDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiDrawCallData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDrawCallData::QSSGRhiDrawCallData(const QSSGRhiDrawCallData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidrawcalldata.html#QSSGRhiDrawCallData

    Parameters
    ----------

    other : QSSGRhiDrawCallData
      Passed on as a value: Qt reads the C++ QSSGRhiDrawCallData, which stays
      Python's own.
    """
    #  QSSGRhiDrawCallData::QSSGRhiDrawCallData(const QSSGRhiDrawCallData
    #      &other)
    self._noteCreation(QSSGRhiDrawCallData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiDrawCallDataC1ERKS_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGRhiDrawCallData::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhidrawcalldata.html#reset
    """
    #  void QSSGRhiDrawCallData::reset()
    self.uglySide.call('ritual_ZN19QSSGRhiDrawCallData5resetEv')


#  Qt's 'QHash<QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData>', which
#  'QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from . import QSSGRhiDrawCallDataKey
QHash.createSpecialization(
    QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData, 'value',
    keyCrossing='value',
    make='ritual_map_make_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    put='ritual_map_put_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    size='ritual_map_size_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    key='ritual_map_key_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    value='ritual_map_value_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    has='ritual_map_has_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    get='ritual_map_get_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
    drop='ritual_map_drop_QHash_QSSGRhiDrawCallDataKey_QSSGRhiDrawCallData',
)
