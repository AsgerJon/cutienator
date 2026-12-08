"""
QSSGGraphicsPipelineStateKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGGraphicsPipelineStateKey to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiRenderPassDescriptor, QRhiShaderResourceBindings
  from . import QSSGRhiGraphicsPipelineState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGGraphicsPipelineStateKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGGraphicsPipelineStateKey: a plain Python object
  standing in front of one C++ QSSGGraphicsPipelineStateKey.

  C++ hands a QSSGGraphicsPipelineStateKey around as a copy, so every C++
  QSSGGraphicsPipelineStateKey behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGGraphicsPipelineStateKey that has a ritual and
  that Python can call so far, 1 name in all: 'create'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGGraphicsPipelineStateKey that Python can read are attributes, 3 in all:
  'state', 'renderTargetDescription', 'srbLayoutDescription'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGGraphicsPipelineStateKey::~QSSGGraphicsPipelineStateKey()': the
    destructor: Python removes its C++ QSSGGraphicsPipelineStateKey by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGGraphicsPipelineStateKey is created at the first use, not by
    'QSSGGraphicsPipelineStateKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGGraphicsPipelineStateKey back gives a copy the
    ritual made for Python, in a new cute QSSGGraphicsPipelineStateKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QSSGRhiGraphicsPipelineState, QRhiRenderPassDescriptor,
      QRhiShaderResourceBindings,
  )
  @overload(QSSGRhiGraphicsPipelineState, QRhiRenderPassDescriptor, NoneType)
  @overload(
      QSSGRhiGraphicsPipelineState, NoneType, QRhiShaderResourceBindings,
  )
  @overload(QSSGRhiGraphicsPipelineState, NoneType, NoneType)
  def create(
      state: QSSGRhiGraphicsPipelineState,
      rpDesc: Optional[QRhiRenderPassDescriptor],
      srb: Optional[QRhiShaderResourceBindings],
  ) -> QSSGGraphicsPipelineStateKey:
    """
    Calls Qt's 'QSSGGraphicsPipelineStateKey
    QSSGGraphicsPipelineStateKey::create(const QSSGRhiGraphicsPipelineState
    &state, const QRhiRenderPassDescriptor *rpDesc, const
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssggraphicspipelinestatekey.html#create

    Parameters
    ----------

    state : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGGraphicsPipelineStateKey
      A new cute QSSGGraphicsPipelineStateKey around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGGraphicsPipelineStateKey
    #      QSSGGraphicsPipelineStateKey::create(const
    #      QSSGRhiGraphicsPipelineState &state, const
    #      QRhiRenderPassDescriptor *rpDesc, const QRhiShaderResourceBindings
    #      *srb)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN28QSSGGraphicsPipelineStateKey6createERK28QSSGRhiGraphics'
        'PipelineStatePK24QRhiRenderPassDescriptorPK26QRhiShaderResourceBin'
        'dings',
        CuteMixin._valueOf(state), CuteMixin._addressOf(rpDesc),
        CuteMixin._addressOf(srb),
    )
    return QSSGGraphicsPipelineStateKey._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGGraphicsPipelineStateKey'

  #  Qt's '~QSSGGraphicsPipelineStateKey()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGGraphicsPipelineStateKey behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSSGGraphicsPipelineStateKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGGraphicsPipelineStateKey, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  state = Field()
  renderTargetDescription = Field()
  srbLayoutDescription = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGGraphicsPipelineStateKey::state' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGGraphicsPipelineStateKey. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      QSSGGraphicsPipelineStateKey::state
    address = self.uglySide.call(
        'ritual_get_28QSSGGraphicsPipelineStateKey5state',
    )
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @renderTargetDescription.GET
  def _getRenderTargetDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGGraphicsPipelineStateKey::renderTargetDescription' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGGraphicsPipelineStateKey. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGGraphicsPipelineStateKey::renderTargetDescription
    address = self.uglySide.call(
        'ritual_get_28QSSGGraphicsPipelineStateKey23renderTargetDescription',
    )
    return QList['quint32']._cuteInside(address, self)

  @srbLayoutDescription.GET
  def _getSrbLayoutDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGGraphicsPipelineStateKey::srbLayoutDescription' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGGraphicsPipelineStateKey. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGGraphicsPipelineStateKey::srbLayoutDescription
    address = self.uglySide.call(
        'ritual_get_28QSSGGraphicsPipelineStateKey20srbLayoutDescription',
    )
    return QList['quint32']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    QSSGGraphicsPipelineStateKey::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('state', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      QSSGGraphicsPipelineStateKey::state
    self.uglySide.call(
        'ritual_set_28QSSGGraphicsPipelineStateKey5state',
        self._valueOf(value),
    )

  @renderTargetDescription.SET
  def _setRenderTargetDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGGraphicsPipelineStateKey::renderTargetDescription'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('renderTargetDescription', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGGraphicsPipelineStateKey::renderTargetDescription
    self.uglySide.call(
        'ritual_set_28QSSGGraphicsPipelineStateKey23renderTargetDescription',
        self._valueOf(value),
    )

  @srbLayoutDescription.SET
  def _setSrbLayoutDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGGraphicsPipelineStateKey::srbLayoutDescription'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('srbLayoutDescription', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGGraphicsPipelineStateKey::srbLayoutDescription
    self.uglySide.call(
        'ritual_set_28QSSGGraphicsPipelineStateKey20srbLayoutDescription',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGGraphicsPipelineStateKey:
    """
    Gives a new QSSGGraphicsPipelineStateKey made by Qt's copy constructor: a
    C++ QSSGGraphicsPipelineStateKey of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGGraphicsPipelineStateKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGGraphicsPipelineStateKey:
    """As '__copy__': C++ copies a QSSGGraphicsPipelineStateKey whole."""
    return QSSGGraphicsPipelineStateKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssggraphicspipelinestatekey.html
    """
    #  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey()
    self._noteCreation(
        QSSGGraphicsPipelineStateKey, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGGraphicsPipelineStateKeyC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGGraphicsPipelineStateKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey(const
    QSSGGraphicsPipelineStateKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssggraphicspipelinestatekey.html

    Parameters
    ----------

    other : QSSGGraphicsPipelineStateKey
      Passed on as a value: Qt reads the C++ QSSGGraphicsPipelineStateKey,
      which stays Python's own.
    """
    #  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey(const
    #      QSSGGraphicsPipelineStateKey &other)
    self._noteCreation(
        QSSGGraphicsPipelineStateKey, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGGraphicsPipelineStateKeyC1ERKS_',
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


#  Qt's 'QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>', which
#  'QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from ..QtGui import QRhiGraphicsPipeline
QHash.createSpecialization(
    QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    put='ritual_map_put_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    size='ritual_map_size_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    key='ritual_map_key_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    value='ritual_map_value_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    has='ritual_map_has_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    get='ritual_map_get_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
    drop='ritual_map_drop_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr',
)
