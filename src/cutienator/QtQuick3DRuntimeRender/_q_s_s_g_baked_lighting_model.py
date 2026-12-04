"""
QSSGBakedLightingModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBakedLightingModel to be private: it declares the class in a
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGBakedLightingModel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBakedLightingModel: a plain Python object
  standing in front of one C++ QSSGBakedLightingModel.

  C++ hands a QSSGBakedLightingModel around as a copy, so every C++
  QSSGBakedLightingModel behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGBakedLightingModel yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSSGBakedLightingModel
  that Python can read are attributes, 2 in all: 'model', 'renderables'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBakedLightingModel::QSSGBakedLightingModel(const
    QSSGRenderModel *model, const QVector<QSSGRenderableObjectHandle>
    &renderables)': names 'QVector<QSSGRenderableObjectHandle>', which has no
    cute class yet.
  - Qt's 'QSSGBakedLightingModel::~QSSGBakedLightingModel()': the destructor:
    Python removes its C++ QSSGBakedLightingModel by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGBakedLightingModel is created at the first use, not by
    'QSSGBakedLightingModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBakedLightingModel back gives a copy the ritual
    made for Python, in a new cute QSSGBakedLightingModel.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBakedLightingModel'

  #  Qt's '~QSSGBakedLightingModel()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGBakedLightingModel behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGBakedLightingModelD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBakedLightingModel, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  renderables = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QSSGRenderModel]:
    """
    Reads Qt's data member 'const QSSGRenderModel *
    QSSGBakedLightingModel::model'.
    """
    #  reads the data member const QSSGRenderModel *
    #      QSSGBakedLightingModel::model
    address = self.uglySide.call('ritual_get_22QSSGBakedLightingModel5model')
    from . import QSSGRenderModel
    return QSSGRenderModel._cuteAt(address)

  @renderables.GET
  def _getRenderables(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QVector<QSSGRenderableObjectHandle>
    QSSGBakedLightingModel::renderables' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGBakedLightingModel. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderableObjectHandle>
    #      QSSGBakedLightingModel::renderables
    address = self.uglySide.call(
        'ritual_get_22QSSGBakedLightingModel11renderables',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.SET
  def _setModel(self, value: QSSGRenderModel) -> None:
    """
    Writes Qt's data member 'const QSSGRenderModel *
    QSSGBakedLightingModel::model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderModel
    if not isinstance(value, (QSSGRenderModel, NoneType)):
      raise TypeException('model', value, QSSGRenderModel, NoneType)
    #  writes the data member const QSSGRenderModel *
    #      QSSGBakedLightingModel::model
    self.uglySide.call(
        'ritual_set_22QSSGBakedLightingModel5model', self._addressOf(value),
    )

  @renderables.SET
  def _setRenderables(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderableObjectHandle>
    QSSGBakedLightingModel::renderables'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'renderables', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QVector<QSSGRenderableObjectHandle>
    #      QSSGBakedLightingModel::renderables
    self.uglySide.call(
        'ritual_set_22QSSGBakedLightingModel11renderables',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBakedLightingModel:
    """
    Gives a new QSSGBakedLightingModel made by Qt's copy constructor: a C++
    QSSGBakedLightingModel of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGBakedLightingModel(self)

  def __deepcopy__(self, memo: dict) -> QSSGBakedLightingModel:
    """As '__copy__': C++ copies a QSSGBakedLightingModel whole."""
    return QSSGBakedLightingModel(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGBakedLightingModel) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBakedLightingModel::QSSGBakedLightingModel(const
    QSSGBakedLightingModel &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbakedlightingmodel.html#QSSGBakedLightingModel

    Parameters
    ----------

    other : QSSGBakedLightingModel
      Passed on as a value: Qt reads the C++ QSSGBakedLightingModel, which
      stays Python's own.
    """
    #  QSSGBakedLightingModel::QSSGBakedLightingModel(const
    #      QSSGBakedLightingModel &other)
    self._noteCreation(QSSGBakedLightingModel, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGBakedLightingModelC1ERKS_',
        self._valueOf(other)))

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
