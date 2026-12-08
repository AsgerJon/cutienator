"""
QSSGShaderDefine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderDefine to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSSGShaderDefine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderDefine: a plain Python object standing in
  front of one C++ QSSGShaderDefine.

  C++ hands a QSSGShaderDefine around as a copy, so every C++
  QSSGShaderDefine behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGShaderDefine yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGShaderDefine that Python
  can read are attributes, 2 in all: 'name', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderDefine::~QSSGShaderDefine()': the destructor: Python
    removes its C++ QSSGShaderDefine by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderDefine is created at the first use, not by
    'QSSGShaderDefine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderDefine back gives a copy the ritual made
    for Python, in a new cute QSSGShaderDefine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderDefine'

  #  Qt's '~QSSGShaderDefine()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGShaderDefine behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSSGShaderDefineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderDefine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGShaderDefine::name' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGShaderDefine::name
    address = self.uglySide.call('ritual_get_16QSSGShaderDefine4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGShaderDefine::value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGShaderDefine::value
    address = self.uglySide.call('ritual_get_16QSSGShaderDefine5value')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGShaderDefine::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGShaderDefine::name
    self.uglySide.call(
        'ritual_set_16QSSGShaderDefine4name', self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGShaderDefine::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('value', value, QByteArray)
    #  writes the data member QByteArray QSSGShaderDefine::value
    self.uglySide.call(
        'ritual_set_16QSSGShaderDefine5value', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderDefine:
    """
    Gives a new QSSGShaderDefine made by Qt's copy constructor: a C++
    QSSGShaderDefine of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGShaderDefine(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderDefine:
    """As '__copy__': C++ copies a QSSGShaderDefine whole."""
    return QSSGShaderDefine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDefine::QSSGShaderDefine()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdefine.html#QSSGShaderDefine
    """
    #  QSSGShaderDefine::QSSGShaderDefine()
    self._noteCreation(QSSGShaderDefine, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGShaderDefineC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderDefine) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDefine::QSSGShaderDefine(const
    QSSGShaderDefine &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdefine.html#QSSGShaderDefine

    Parameters
    ----------

    other : QSSGShaderDefine
      Passed on as a value: Qt reads the C++ QSSGShaderDefine, which stays
      Python's own.
    """
    #  QSSGShaderDefine::QSSGShaderDefine(const QSSGShaderDefine &other)
    self._noteCreation(QSSGShaderDefine, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGShaderDefineC1ERKS_',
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


#  Qt's 'QList<QSSGShaderDefine>': the list of QSSGShaderDefine, which
#  'QList[QSSGShaderDefine]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGShaderDefine. Qt has a name of its own for it.
QSSGShaderDefineList = QList.createSpecialization(
    QSSGShaderDefine, 'value',
    name='QSSGShaderDefineList',
    make='ritual_list_make_QSSGShaderDefine',
    add='ritual_list_add_QSSGShaderDefine',
    size='ritual_list_size_QSSGShaderDefine',
    at='ritual_list_at_QSSGShaderDefine',
    drop='ritual_list_drop_QSSGShaderDefine',
)
