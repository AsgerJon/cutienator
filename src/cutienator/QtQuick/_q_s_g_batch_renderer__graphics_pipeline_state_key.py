"""
QSGBatchRenderer::GraphicsPipelineStateKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::GraphicsPipelineStateKey to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSGBatchRenderer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiRenderPassDescriptor, QRhiShaderResourceBindings
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GraphicsPipelineStateKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::GraphicsPipelineStateKey: a plain
  Python object standing in front of one C++
  QSGBatchRenderer::GraphicsPipelineStateKey.

  C++ hands a QSGBatchRenderer::GraphicsPipelineStateKey around as a copy, so
  every C++ QSGBatchRenderer::GraphicsPipelineStateKey behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::GraphicsPipelineStateKey that has
  a ritual and that Python can call so far, 1 name in all: 'create'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::GraphicsPipelineStateKey that Python can read are
  attributes, 4 in all: 'state', 'sms', 'renderTargetDescription',
  'srbLayoutDescription'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSGBatchRenderer::GraphicsPipelineStateKey::~GraphicsPipelineStateKey(
    )': the destructor: Python removes its C++
    QSGBatchRenderer::GraphicsPipelineStateKey by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::GraphicsPipelineStateKey is created at the
    first use, not by 'QSGBatchRenderer::GraphicsPipelineStateKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::GraphicsPipelineStateKey back gives
    a copy the ritual made for Python, in a new cute
    QSGBatchRenderer::GraphicsPipelineStateKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'],
      WAIT['QSGBatchRenderer.ShaderManagerShader'], QRhiRenderPassDescriptor,
      QRhiShaderResourceBindings,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'],
      WAIT['QSGBatchRenderer.ShaderManagerShader'], QRhiRenderPassDescriptor,
      NoneType,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'],
      WAIT['QSGBatchRenderer.ShaderManagerShader'], NoneType,
      QRhiShaderResourceBindings,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'],
      WAIT['QSGBatchRenderer.ShaderManagerShader'], NoneType, NoneType,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'], NoneType,
      QRhiRenderPassDescriptor, QRhiShaderResourceBindings,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'], NoneType,
      QRhiRenderPassDescriptor, NoneType,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'], NoneType, NoneType,
      QRhiShaderResourceBindings,
  )
  @overload(
      WAIT['QSGBatchRenderer.GraphicsState'], NoneType, NoneType, NoneType,
  )
  def create(
      state: QSGBatchRenderer.GraphicsState,
      sms: Optional[QSGBatchRenderer.ShaderManagerShader],
      rpDesc: Optional[QRhiRenderPassDescriptor],
      srb: Optional[QRhiShaderResourceBindings],
  ) -> GraphicsPipelineStateKey:
    """
    Calls Qt's 'GraphicsPipelineStateKey
    QSGBatchRenderer::GraphicsPipelineStateKey::create(const GraphicsState
    &state, const ShaderManagerShader *sms, const QRhiRenderPassDescriptor
    *rpDesc, const QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-graphicspipelinestatekey.html

    Parameters
    ----------

    state : QSGBatchRenderer.GraphicsState
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::GraphicsState,
      which stays Python's own.

    sms : Optional[QSGBatchRenderer.ShaderManagerShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    GraphicsPipelineStateKey
      A new cute QSGBatchRenderer::GraphicsPipelineStateKey around the copy
      Qt gave back. Python owns it.
    """
    #  GraphicsPipelineStateKey
    #      QSGBatchRenderer::GraphicsPipelineStateKey::create(const
    #      GraphicsState &state, const ShaderManagerShader *sms, const
    #      QRhiRenderPassDescriptor *rpDesc, const QRhiShaderResourceBindings
    #      *srb)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKey6createERKNS_'
        '13GraphicsStateEPKNS_19ShaderManagerShaderEPK24QRhiRenderPassDescr'
        'iptorPK26QRhiShaderResourceBindings',
        CuteMixin._valueOf(state), CuteMixin._addressOf(sms),
        CuteMixin._addressOf(rpDesc), CuteMixin._addressOf(srb),
    )
    return GraphicsPipelineStateKey._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::GraphicsPipelineStateKey'

  #  Qt's '~QSGBatchRenderer::GraphicsPipelineStateKey()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QSGBatchRenderer::GraphicsPipelineStateKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::GraphicsPipelineStateKey,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  state = Field()
  sms = Field()
  renderTargetDescription = Field()
  srbLayoutDescription = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> QSGBatchRenderer.GraphicsState:
    """
    Reads Qt's data member 'QSGBatchRenderer::GraphicsState
    QSGBatchRenderer::GraphicsPipelineStateKey::state' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGBatchRenderer::GraphicsPipelineStateKey. It keeps this object
    alive while it is held.
    """
    #  reads the data member GraphicsState
    #      QSGBatchRenderer::GraphicsPipelineStateKey::state
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey5state',
    )
    return QSGBatchRenderer.GraphicsState._cuteInside(address, self)

  @sms.GET
  def _getSms(self) -> Optional[QSGBatchRenderer.ShaderManagerShader]:
    """
    Reads Qt's data member 'const QSGBatchRenderer::ShaderManagerShader *
    QSGBatchRenderer::GraphicsPipelineStateKey::sms'.
    """
    #  reads the data member const ShaderManagerShader *
    #      QSGBatchRenderer::GraphicsPipelineStateKey::sms
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey3sms',
    )
    return QSGBatchRenderer.ShaderManagerShader._cuteAt(address)

  @renderTargetDescription.GET
  def _getRenderTargetDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QSGBatchRenderer::GraphicsPipelineStateKey::renderTargetDescription' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::GraphicsPipelineStateKey. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<quint32>
    #      QSGBatchRenderer::GraphicsPipelineStateKey::
    #      renderTargetDescription
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey23renderTar'
        'getDescription',
    )
    return QList['quint32']._cuteInside(address, self)

  @srbLayoutDescription.GET
  def _getSrbLayoutDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::GraphicsPipelineStateKey. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<quint32>
    #      QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer24GraphicsPipelineStateKey20srbLayout'
        'Description',
    )
    return QList['quint32']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QSGBatchRenderer.GraphicsState) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::GraphicsState
    QSGBatchRenderer::GraphicsPipelineStateKey::state'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.GraphicsState):
      raise TypeException('state', value, QSGBatchRenderer.GraphicsState)
    #  writes the data member GraphicsState
    #      QSGBatchRenderer::GraphicsPipelineStateKey::state
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey5state',
        self._valueOf(value),
    )

  @sms.SET
  def _setSms(self, value: QSGBatchRenderer.ShaderManagerShader) -> None:
    """
    Writes Qt's data member 'const QSGBatchRenderer::ShaderManagerShader *
    QSGBatchRenderer::GraphicsPipelineStateKey::sms'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.ShaderManagerShader, NoneType)):
      raise TypeException(
          'sms', value, QSGBatchRenderer.ShaderManagerShader, NoneType)
    #  writes the data member const ShaderManagerShader *
    #      QSGBatchRenderer::GraphicsPipelineStateKey::sms
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey3sms',
        self._addressOf(value),
    )

  @renderTargetDescription.SET
  def _setRenderTargetDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QSGBatchRenderer::GraphicsPipelineStateKey::renderTargetDescription'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('renderTargetDescription', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QSGBatchRenderer::GraphicsPipelineStateKey::
    #      renderTargetDescription
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey23renderTar'
        'getDescription',
        self._valueOf(value),
    )

  @srbLayoutDescription.SET
  def _setSrbLayoutDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('srbLayoutDescription', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QSGBatchRenderer::GraphicsPipelineStateKey::srbLayoutDescription
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer24GraphicsPipelineStateKey20srbLayout'
        'Description',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GraphicsPipelineStateKey:
    """
    Gives a new QSGBatchRenderer::GraphicsPipelineStateKey made by Qt's copy
    constructor: a C++ QSGBatchRenderer::GraphicsPipelineStateKey of its own,
    which Python owns, holding what this one holds.
    """
    return GraphicsPipelineStateKey(self)

  def __deepcopy__(self, memo: dict) -> GraphicsPipelineStateKey:
    """As '__copy__': C++ copies a QSGBatchRenderer::GraphicsPipelineStateKey whole."""
    return GraphicsPipelineStateKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::GraphicsPipelineStateKey::GraphicsPipelineStateKey()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-graphicspipelinestatekey.html
    """
    #  QSGBatchRenderer::GraphicsPipelineStateKey::GraphicsPipelineStateKey()
    self._noteCreation(GraphicsPipelineStateKey, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GraphicsPipelineStateKey) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::GraphicsPipelineStateKey::GraphicsPipelineStateKey(
    const QSGBatchRenderer::GraphicsPipelineStateKey &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-graphicspipelinestatekey.html

    Parameters
    ----------

    other : GraphicsPipelineStateKey
      Passed on as a value: Qt reads the C++
      QSGBatchRenderer::GraphicsPipelineStateKey, which stays Python's own.
    """
    #  QSGBatchRenderer::GraphicsPipelineStateKey::
    #      GraphicsPipelineStateKey(const
    #      QSGBatchRenderer::GraphicsPipelineStateKey &other)
    self._noteCreation(GraphicsPipelineStateKey, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGBatchRenderer24GraphicsPipelineStateKeyC1ERKS0_',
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
