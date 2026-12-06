"""
QSSGRenderItem2DData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderItem2DData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQuick import QSGRenderer
  from . import QSSGRenderItem2D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderItem2D = WAIT['QSSGRenderItem2D']


class QSSGRenderItem2DData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderItem2DData: a plain Python object standing
  in front of one C++ QSSGRenderItem2DData.

  What exists
  -----------

  Every function of Qt's QSSGRenderItem2DData that has a ritual and that
  Python can call so far, 3 names in all: 'getItem2DRenderer',
  'releaseRenderData', 'releaseAll'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QSSGRenderItem2DData that Python can read are attributes, 4 in all:
  'm_gnd', 'item2DRenderContext', 'flipMatrix', 'm_version'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderItem2DData::QSSGRenderItem2DData(const
    QSSGGlobalRenderNodeDataPtr &globalNodeData)': names
    'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.
  - Qt's 'QSSGRenderItem2DData::~QSSGRenderItem2DData()': the destructor:
    Python never removes a C++ QSSGRenderItem2DData.
  - Qt's 'ModelViewProjections
    QSSGRenderItem2DData::getModelViewProjection(QSSGRenderNodeHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'ModelViewProjections
    QSSGRenderItem2DData::getModelViewProjection(const QSSGRenderItem2D
    &item) const': gives a type Python has no way to take yet.
  - Qt's 'const QSSGGlobalRenderNodeDataPtr
    &QSSGRenderItem2DData::globalNodeData() const': gives
    'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute class yet.
  - Qt's 'void QSSGRenderItem2DData::updateItem2DData(QSSGItem2DsView &items,
    QSSGRenderer *renderer, const QSSGRenderCameraDataList
    &renderCameraData)': names 'QSSGItem2DsView', which has no cute class
    yet.
  - Qt's 'writes the data member QSSGGlobalRenderNodeDataPtr
    QSSGRenderItem2DData::m_gnd': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QSGRenderContext>
    QSSGRenderItem2DData::item2DRenderContext': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderItem2DData is created at the first use, not by
    'QSSGRenderItem2DData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderItem2DData.
  - Each name of Qt's QSSGRenderItem2DData that has no cute function yet,
    '__init__', 'getModelViewProjection', 'globalNodeData',
    'updateItem2DData', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderItem2DData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderItem2DData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_gnd = Field()
  item2DRenderContext = Field()
  flipMatrix = Field()
  m_version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_gnd.GET
  def _getM_gnd(self) -> Optional[QSSGGlobalRenderNodeData]:
    """
    Reads Qt's data member 'QSSGGlobalRenderNodeDataPtr
    QSSGRenderItem2DData::m_gnd'.
    """
    #  reads the data member QSSGGlobalRenderNodeDataPtr
    #      QSSGRenderItem2DData::m_gnd
    address = self.uglySide.call('ritual_get_20QSSGRenderItem2DData5m_gnd')
    from . import QSSGGlobalRenderNodeData
    return QSSGGlobalRenderNodeData._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderItem2DData__ssp_QSSGGlobalRenderNodeData')

  @item2DRenderContext.GET
  def _getItem2DRenderContext(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QPointer<QSGRenderContext>
    QSSGRenderItem2DData::item2DRenderContext'.
    """
    #  reads the data member QPointer<QSGRenderContext>
    #      QSSGRenderItem2DData::item2DRenderContext
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderItem2DData19item2DRenderContext',
    )
    from ..QtQuick import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @flipMatrix.GET
  def _getFlipMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderItem2DData::flipMatrix'.
    """
    #  reads the data member const QMatrix4x4
    #      QSSGRenderItem2DData::flipMatrix
    address = self.uglySide.call(
        'ritual_get_20QSSGRenderItem2DData10flipMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @m_version.GET
  def _getM_version(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderItem2DData::m_version'.
    """
    #  reads the data member quint32 QSSGRenderItem2DData::m_version
    return self.uglySide.call('ritual_get_20QSSGRenderItem2DData9m_version')

  @overload(QSSGRenderItem2D)
  def getItem2DRenderer(
      self,
      item: QSSGRenderItem2D,
  ) -> Optional[QSGRenderer]:
    """
    Calls Qt's 'Item2DRenderer QSSGRenderItem2DData::getItem2DRenderer(const
    QSSGRenderItem2D &item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderitem2ddata.html#getItem2DRenderer

    Parameters
    ----------

    item : QSSGRenderItem2D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSGRenderer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  Item2DRenderer QSSGRenderItem2DData::getItem2DRenderer(const
    #      QSSGRenderItem2D &item) const
    address = self.uglySide.call(
        'ritual_ZNK20QSSGRenderItem2DData17getItem2DRendererERK16QSSGRender'
        'Item2D',
        self._addressOf(item),
    )
    from ..QtQuick import QSGRenderer
    return QSGRenderer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_version.SET
  def _setM_version(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderItem2DData::m_version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_version', value, int)
    #  writes the data member quint32 QSSGRenderItem2DData::m_version
    self.uglySide.call('ritual_set_20QSSGRenderItem2DData9m_version', value)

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
    Qt's 'QSSGRenderItem2DData::QSSGRenderItem2DData(const
    QSSGGlobalRenderNodeDataPtr &globalNodeData)': names
    'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderItem2DData.__init__' has no cute function yet. Qt's "
        "'QSSGRenderItem2DData::QSSGRenderItem2DData(const "
        "QSSGGlobalRenderNodeDataPtr &globalNodeData)': names "
        "'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.")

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

  @overload(QSSGRenderItem2D)
  def releaseRenderData(self, item: QSSGRenderItem2D) -> None:
    """
    Calls Qt's 'void QSSGRenderItem2DData::releaseRenderData(const
    QSSGRenderItem2D &item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderitem2ddata.html#releaseRenderData

    Parameters
    ----------

    item : QSSGRenderItem2D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderItem2DData::releaseRenderData(const QSSGRenderItem2D
    #      &item)
    self.uglySide.call(
        'ritual_ZN20QSSGRenderItem2DData17releaseRenderDataERK16QSSGRenderI'
        'tem2D',
        self._addressOf(item),
    )

  def releaseAll(self) -> None:
    """
    Calls Qt's 'void QSSGRenderItem2DData::releaseAll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderitem2ddata.html#releaseAll
    """
    #  void QSSGRenderItem2DData::releaseAll()
    self.uglySide.call('ritual_ZN20QSSGRenderItem2DData10releaseAllEv')

  @staticmethod
  def getModelViewProjection(*__, **_) -> Never:
    """
    - Qt's 'ModelViewProjections
      QSSGRenderItem2DData::getModelViewProjection(QSSGRenderNodeHandle h)
      const': takes a type Python has no way to hand over yet.
    - Qt's 'ModelViewProjections
      QSSGRenderItem2DData::getModelViewProjection(const QSSGRenderItem2D
      &item) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRenderItem2DData.getModelViewProjection' has no cute function "
        "yet. Qt's 'ModelViewProjections "
        "QSSGRenderItem2DData::getModelViewProjection(QSSGRenderNodeHandle "
        "h) const': takes a type Python has no way to hand over yet. Qt's "
        "'ModelViewProjections "
        "QSSGRenderItem2DData::getModelViewProjection(const "
        "QSSGRenderItem2D &item) const': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def globalNodeData(*__, **_) -> Never:
    """
    Qt's 'const QSSGGlobalRenderNodeDataPtr
    &QSSGRenderItem2DData::globalNodeData() const': gives
    'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderItem2DData.globalNodeData' has no cute function yet. "
        "Qt's 'const QSSGGlobalRenderNodeDataPtr "
        "&QSSGRenderItem2DData::globalNodeData() const': gives "
        "'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute "
        "class yet.")

  @staticmethod
  def updateItem2DData(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderItem2DData::updateItem2DData(QSSGItem2DsView &items,
    QSSGRenderer *renderer, const QSSGRenderCameraDataList
    &renderCameraData)': names 'QSSGItem2DsView', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGRenderItem2DData.updateItem2DData' has no cute function yet. "
        "Qt's 'void QSSGRenderItem2DData::updateItem2DData(QSSGItem2DsView "
        "&items, QSSGRenderer *renderer, const QSSGRenderCameraDataList "
        "&renderCameraData)': names 'QSSGItem2DsView', which has no cute "
        "class yet.")
