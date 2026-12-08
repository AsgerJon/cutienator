"""
QSSGLayerRenderPreparationResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLayerRenderPreparationResult to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize
  from . import QSSGLayerRenderPreparationResultFlags, QSSGRenderLayer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLayerRenderPreparationResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLayerRenderPreparationResult: a plain Python
  object standing in front of one C++ QSSGLayerRenderPreparationResult.

  C++ hands a QSSGLayerRenderPreparationResult around as a copy, so every C++
  QSSGLayerRenderPreparationResult behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGLayerRenderPreparationResult that has a ritual
  and that Python can call so far, 8 names in all: 'setState', 'getState',
  'isNull', 'isLayerVisible', 'textureDimensions', 'getViewport', 'getFlags',
  'getLayer'. It can be made from Python, in 3 ways; see '__init__'. The data
  members of Qt's QSSGLayerRenderPreparationResult that Python can read are
  attributes, 4 in all: 'flags', 'viewport', 'layer', 'm_state'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSSGLayerRenderPreparationResult::~QSSGLayerRenderPreparationResult()':
    the destructor: Python removes its C++ QSSGLayerRenderPreparationResult
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGLayerRenderPreparationResult is created at the first use, not
    by 'QSSGLayerRenderPreparationResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLayerRenderPreparationResult back gives a copy
    the ritual made for Python, in a new cute
    QSSGLayerRenderPreparationResult.
  """

  #  The enums Qt writes inside QSSGLayerRenderPreparationResult, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class State(CuteNum, scoped=True):
    """
    The enum 'QSSGLayerRenderPreparationResult::State' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Null = Kee[int](0)
    DataPrep = Kee[int](1)
    Done = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLayerRenderPreparationResult'

  #  Qt's '~QSSGLayerRenderPreparationResult()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGLayerRenderPreparationResult behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QSSGLayerRenderPreparationResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLayerRenderPreparationResult, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  flags = Field()
  viewport = Field()
  layer = Field()
  m_state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.GET
  def _getFlags(self) -> QSSGLayerRenderPreparationResultFlags:
    """
    Reads Qt's data member 'QSSGLayerRenderPreparationResultFlags
    QSSGLayerRenderPreparationResult::flags' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLayerRenderPreparationResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGLayerRenderPreparationResultFlags
    #      QSSGLayerRenderPreparationResult::flags
    address = self.uglySide.call(
        'ritual_get_32QSSGLayerRenderPreparationResult5flags',
    )
    from . import QSSGLayerRenderPreparationResultFlags
    return QSSGLayerRenderPreparationResultFlags._cuteInside(address, self)

  @viewport.GET
  def _getViewport(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSSGLayerRenderPreparationResult::viewport' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLayerRenderPreparationResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSSGLayerRenderPreparationResult::viewport
    address = self.uglySide.call(
        'ritual_get_32QSSGLayerRenderPreparationResult8viewport',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @layer.GET
  def _getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer *
    QSSGLayerRenderPreparationResult::layer'.
    """
    #  reads the data member QSSGRenderLayer *
    #      QSSGLayerRenderPreparationResult::layer
    address = self.uglySide.call(
        'ritual_get_32QSSGLayerRenderPreparationResult5layer',
    )
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'QSSGLayerRenderPreparationResult::State
    QSSGLayerRenderPreparationResult::m_state'.
    """
    #  reads the data member State QSSGLayerRenderPreparationResult::m_state
    return QSSGLayerRenderPreparationResult.State(self.uglySide.call(
        'ritual_get_32QSSGLayerRenderPreparationResult7m_state',
    ))

  def getState(self) -> State:
    """
    Calls Qt's 'State QSSGLayerRenderPreparationResult::getState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#getState

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  State QSSGLayerRenderPreparationResult::getState() const
    return QSSGLayerRenderPreparationResult.State(self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult8getStateEv',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QSSGLayerRenderPreparationResult::isNull() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#isNull
    """
    #  bool QSSGLayerRenderPreparationResult::isNull() const
    return self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult6isNullEv',
    )

  def isLayerVisible(self) -> bool:
    """
    Calls Qt's 'bool QSSGLayerRenderPreparationResult::isLayerVisible()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html
    """
    #  bool QSSGLayerRenderPreparationResult::isLayerVisible() const
    return self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult14isLayerVisibleEv',
    )

  def textureDimensions(self) -> QSize:
    """
    Calls Qt's 'QSize QSSGLayerRenderPreparationResult::textureDimensions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSSGLayerRenderPreparationResult::textureDimensions() const
    address = self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult17textureDimensionsEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def getViewport(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSSGLayerRenderPreparationResult::getViewport()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#getViewport

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSSGLayerRenderPreparationResult::getViewport() const
    address = self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult11getViewportEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def getFlags(self) -> QSSGLayerRenderPreparationResultFlags:
    """
    Calls Qt's 'const QSSGLayerRenderPreparationResultFlags
    &QSSGLayerRenderPreparationResult::getFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#getFlags

    Returns
    -------

    QSSGLayerRenderPreparationResultFlags
      A new cute QSSGLayerRenderPreparationResultFlags around the copy Qt
      gave back. Python owns it.
    """
    #  const QSSGLayerRenderPreparationResultFlags
    #      &QSSGLayerRenderPreparationResult::getFlags() const
    address = self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult8getFlagsEv',
    )
    from . import QSSGLayerRenderPreparationResultFlags
    return QSSGLayerRenderPreparationResultFlags._cuteOwning(address)

  def getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Calls Qt's 'QSSGRenderLayer *QSSGLayerRenderPreparationResult::getLayer()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#getLayer

    Returns
    -------

    Optional[QSSGRenderLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderLayer *QSSGLayerRenderPreparationResult::getLayer() const
    address = self.uglySide.call(
        'ritual_ZNK32QSSGLayerRenderPreparationResult8getLayerEv',
    )
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: QSSGLayerRenderPreparationResultFlags) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderPreparationResultFlags
    QSSGLayerRenderPreparationResult::flags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGLayerRenderPreparationResultFlags
    if not isinstance(value, QSSGLayerRenderPreparationResultFlags):
      raise TypeException(
          'flags', value, QSSGLayerRenderPreparationResultFlags)
    #  writes the data member QSSGLayerRenderPreparationResultFlags
    #      QSSGLayerRenderPreparationResult::flags
    self.uglySide.call(
        'ritual_set_32QSSGLayerRenderPreparationResult5flags',
        self._valueOf(value),
    )

  @viewport.SET
  def _setViewport(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSSGLayerRenderPreparationResult::viewport'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('viewport', value, QRectF)
    #  writes the data member QRectF
    #      QSSGLayerRenderPreparationResult::viewport
    self.uglySide.call(
        'ritual_set_32QSSGLayerRenderPreparationResult8viewport',
        self._valueOf(value),
    )

  @layer.SET
  def _setLayer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer *
    QSSGLayerRenderPreparationResult::layer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('layer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer *
    #      QSSGLayerRenderPreparationResult::layer
    self.uglySide.call(
        'ritual_set_32QSSGLayerRenderPreparationResult5layer',
        self._addressOf(value),
    )

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderPreparationResult::State
    QSSGLayerRenderPreparationResult::m_state'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGLayerRenderPreparationResult.State):
      raise TypeException(
          'm_state', value, QSSGLayerRenderPreparationResult.State)
    #  writes the data member State QSSGLayerRenderPreparationResult::m_state
    self.uglySide.call(
        'ritual_set_32QSSGLayerRenderPreparationResult7m_state', value.value,
    )

  @overload(State)
  def setState(self, state: State) -> None:
    """
    Calls Qt's 'void QSSGLayerRenderPreparationResult::setState(State
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html#setState

    Parameters
    ----------

    state : State
      Passed on as its number.
    """
    #  void QSSGLayerRenderPreparationResult::setState(State state)
    self.uglySide.call(
        'ritual_ZN32QSSGLayerRenderPreparationResult8setStateENS_5StateE',
        state.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLayerRenderPreparationResult:
    """
    Gives a new QSSGLayerRenderPreparationResult made by Qt's copy
    constructor: a C++ QSSGLayerRenderPreparationResult of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGLayerRenderPreparationResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGLayerRenderPreparationResult:
    """As '__copy__': C++ copies a QSSGLayerRenderPreparationResult whole."""
    return QSSGLayerRenderPreparationResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLayerRenderPreparationResult::QSSGLayerRenderPreparationResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html
    """
    #  QSSGLayerRenderPreparationResult::QSSGLayerRenderPreparationResult()
    self._noteCreation(
        QSSGLayerRenderPreparationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN32QSSGLayerRenderPreparationResultC1Ev',
        ))

  @overload(QRectF, QSSGRenderLayer)
  def __init__(self, inViewport: QRectF, inLayer: QSSGRenderLayer) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLayerRenderPreparationResult::QSSGLayerRenderPreparationResult(const
    QRectF &inViewport, QSSGRenderLayer &inLayer)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html

    Parameters
    ----------

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    inLayer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGLayerRenderPreparationResult::
    #      QSSGLayerRenderPreparationResult(const QRectF &inViewport,
    #      QSSGRenderLayer &inLayer)
    self._noteCreation(
        QSSGLayerRenderPreparationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN32QSSGLayerRenderPreparationResultC1ERK6QRectFR15QSSG'
            'RenderLayer',
            self._valueOf(inViewport), self._addressOf(inLayer),
        ))

  @overload(THIS)
  def __init__(self, other: QSSGLayerRenderPreparationResult) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLayerRenderPreparationResult::QSSGLayerRenderPreparationResult(const
    QSSGLayerRenderPreparationResult &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglayerrenderpreparationresult.html

    Parameters
    ----------

    other : QSSGLayerRenderPreparationResult
      Passed on as a value: Qt reads the C++
      QSSGLayerRenderPreparationResult, which stays Python's own.
    """
    #  QSSGLayerRenderPreparationResult::
    #      QSSGLayerRenderPreparationResult(const
    #      QSSGLayerRenderPreparationResult &other)
    self._noteCreation(
        QSSGLayerRenderPreparationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN32QSSGLayerRenderPreparationResultC1ERKS_',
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
