"""
QSSGShaderKeySpecularModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderKeySpecularModel to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGShaderKeySpecularModel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderKeySpecularModel: a plain Python object
  standing in front of one C++ QSSGShaderKeySpecularModel.

  C++ hands a QSSGShaderKeySpecularModel around as a copy, so every C++
  QSSGShaderKeySpecularModel behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGShaderKeySpecularModel yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QSSGShaderKeySpecularModel::setSpecularModel(QSSGDataRef<quint32>
    inKeySet, QSSGRenderDefaultMaterial::MaterialSpecularModel inModel)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QSSGRenderDefaultMaterial::MaterialSpecularModel
    QSSGShaderKeySpecularModel::getSpecularModel(QSSGDataView<quint32>
    inKeySet) const': takes a type Python has no way to hand over yet.
  - Qt's 'void QSSGShaderKeySpecularModel::toString(QByteArray &ioStr,
    QSSGDataView<quint32> inKeySet) const': takes a type Python has no way to
    hand over yet.
  - Qt's 'void QSSGShaderKeySpecularModel::fromString(const QByteArray
    &ioStr, QSSGDataRef<quint32> inKeySet)': takes a type Python has no way
    to hand over yet.
  - Qt's 'QSSGShaderKeySpecularModel::~QSSGShaderKeySpecularModel()': the
    destructor: Python removes its C++ QSSGShaderKeySpecularModel by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderKeySpecularModel is created at the first use, not by
    'QSSGShaderKeySpecularModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderKeySpecularModel back gives a copy the
    ritual made for Python, in a new cute QSSGShaderKeySpecularModel.
  - Each name of Qt's QSSGShaderKeySpecularModel that has no cute function
    yet, 'fromString', 'getSpecularModel', 'setSpecularModel', 'toString',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderKeySpecularModel'

  #  Qt's '~QSSGShaderKeySpecularModel()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGShaderKeySpecularModel behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGShaderKeySpecularModelD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderKeySpecularModel:
    """
    Gives a new QSSGShaderKeySpecularModel made by Qt's copy constructor: a
    C++ QSSGShaderKeySpecularModel of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGShaderKeySpecularModel(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderKeySpecularModel:
    """As '__copy__': C++ copies a QSSGShaderKeySpecularModel whole."""
    return QSSGShaderKeySpecularModel(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(str)
  @overload(NoneType)
  def __init__(self, inName: Optional[str] = '') -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderKeySpecularModel::QSSGShaderKeySpecularModel(const char
    *inName)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeyspecularmodel.html

    Parameters
    ----------

    inName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then ''.
    """
    #  QSSGShaderKeySpecularModel::QSSGShaderKeySpecularModel(const char
    #      *inName)
    self._noteCreation(QSSGShaderKeySpecularModel, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGShaderKeySpecularModelC1EPKc',
        self._bytesOf(inName),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderKeySpecularModel) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderKeySpecularModel::QSSGShaderKeySpecularModel(const
    QSSGShaderKeySpecularModel &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderkeyspecularmodel.html

    Parameters
    ----------

    other : QSSGShaderKeySpecularModel
      Passed on as a value: Qt reads the C++ QSSGShaderKeySpecularModel,
      which stays Python's own.
    """
    #  QSSGShaderKeySpecularModel::QSSGShaderKeySpecularModel(const
    #      QSSGShaderKeySpecularModel &other)
    self._noteCreation(QSSGShaderKeySpecularModel, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGShaderKeySpecularModelC1ERKS_',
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

  @staticmethod
  def fromString(*__, **_) -> Never:
    """
    Qt's 'void QSSGShaderKeySpecularModel::fromString(const QByteArray
    &ioStr, QSSGDataRef<quint32> inKeySet)': takes a type Python has no way
    to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGShaderKeySpecularModel.fromString' has no cute function yet. "
        "Qt's 'void QSSGShaderKeySpecularModel::fromString(const QByteArray "
        "&ioStr, QSSGDataRef<quint32> inKeySet)': takes a type Python has "
        "no way to hand over yet.")

  @staticmethod
  def getSpecularModel(*__, **_) -> Never:
    """
    Qt's 'QSSGRenderDefaultMaterial::MaterialSpecularModel
    QSSGShaderKeySpecularModel::getSpecularModel(QSSGDataView<quint32>
    inKeySet) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGShaderKeySpecularModel.getSpecularModel' has no cute function "
        "yet. Qt's 'QSSGRenderDefaultMaterial::MaterialSpecularModel "
        "QSSGShaderKeySpecularModel::getSpecularModel(QSSGDataView<quint32> "
        "inKeySet) const': takes a type Python has no way to hand over yet.")

  @staticmethod
  def setSpecularModel(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGShaderKeySpecularModel::setSpecularModel(QSSGDataRef<quint32>
    inKeySet, QSSGRenderDefaultMaterial::MaterialSpecularModel inModel)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGShaderKeySpecularModel.setSpecularModel' has no cute function "
        "yet. Qt's 'void "
        "QSSGShaderKeySpecularModel::setSpecularModel(QSSGDataRef<quint32> "
        "inKeySet, QSSGRenderDefaultMaterial::MaterialSpecularModel "
        "inModel)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def toString(*__, **_) -> Never:
    """
    Qt's 'void QSSGShaderKeySpecularModel::toString(QByteArray &ioStr,
    QSSGDataView<quint32> inKeySet) const': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QSSGShaderKeySpecularModel.toString' has no cute function yet. "
        "Qt's 'void QSSGShaderKeySpecularModel::toString(QByteArray &ioStr, "
        "QSSGDataView<quint32> inKeySet) const': takes a type Python has no "
        "way to hand over yet.")
