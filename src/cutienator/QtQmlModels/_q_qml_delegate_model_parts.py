"""
QQmlDelegateModelParts binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDelegateModelParts to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDelegateModelParts(QObject):
  """
  The cute side of Qt's QQmlDelegateModelParts: a plain Python object
  standing in front of one C++ QQmlDelegateModelParts.

  It is built on the cute 'QObject', as Qt's QQmlDelegateModelParts is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlDelegateModelParts that has a ritual and that
  Python can call so far, 1 name in all: 'metaObject'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQmlDelegateModelParts that Python can read are
  attributes, 2 in all: 'model', 'models'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlDelegateModelParts::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlDelegateModelParts::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 not a gap; 2 leans on
  'QQmlDelegateModelParts.

  What to expect
  --------------

  - The C++ QQmlDelegateModelParts is created at the first use, not by
    'QQmlDelegateModelParts(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDelegateModelParts.
  - Qt tells when it has removed the C++ QQmlDelegateModelParts. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlDelegateModelParts that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDelegateModelParts'

  #  A C++ QQmlDelegateModelParts Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDelegateModelParts'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDelegateModelParts, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  models = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QQmlDelegateModel]:
    """
    Reads Qt's data member 'QQmlDelegateModel *
    QQmlDelegateModelParts::model'.
    """
    #  reads the data member QQmlDelegateModel *
    #      QQmlDelegateModelParts::model
    address = self.uglySide.call('ritual_get_22QQmlDelegateModelParts5model')
    from . import QQmlDelegateModel
    return QQmlDelegateModel._cuteAt(address)

  @models.GET
  def _getModels(self) -> QList[QQmlPartsModel]:
    """
    Reads Qt's data member 'QList<QQmlPartsModel *>
    QQmlDelegateModelParts::models' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlDelegateModelParts. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlPartsModel *>
    #      QQmlDelegateModelParts::models
    address = self.uglySide.call(
        'ritual_get_22QQmlDelegateModelParts6models',
    )
    from . import QQmlPartsModel
    return QList[QQmlPartsModel]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlDelegateModelParts::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelparts.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlDelegateModelParts::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQmlDelegateModelParts10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.SET
  def _setModel(self, value: QQmlDelegateModel) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModel *
    QQmlDelegateModelParts::model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlDelegateModel
    if not isinstance(value, (QQmlDelegateModel, NoneType)):
      raise TypeException('model', value, QQmlDelegateModel, NoneType)
    #  writes the data member QQmlDelegateModel *
    #      QQmlDelegateModelParts::model
    self.uglySide.call(
        'ritual_set_22QQmlDelegateModelParts5model', self._addressOf(value),
    )

  @models.SET
  def _setModels(self, value: QList[QQmlPartsModel]) -> None:
    """
    Writes Qt's data member 'QList<QQmlPartsModel *>
    QQmlDelegateModelParts::models'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlPartsModel
    if isinstance(value, (list, tuple)):
      value = QList[QQmlPartsModel](value)
    if not isinstance(value, QList[QQmlPartsModel]):
      raise TypeException('models', value, QList[QQmlPartsModel])
    #  writes the data member QList<QQmlPartsModel *>
    #      QQmlDelegateModelParts::models
    self.uglySide.call(
        'ritual_set_22QQmlDelegateModelParts6models', self._valueOf(value),
    )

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
    Qt's 'QQmlDelegateModelParts::QQmlDelegateModelParts(QQmlDelegateModel
    *parent)': leans on
    'QQmlDelegateModelParts::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelParts.__init__' has no cute function yet. Qt's "
        "'QQmlDelegateModelParts::QQmlDelegateModelParts(QQmlDelegateModel "
        "*parent)': leans on "
        "'QQmlDelegateModelParts::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
