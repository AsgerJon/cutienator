"""
QSSGCustomMaterialVariableSubstitution binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGCustomMaterialVariableSubstitution to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGCustomMaterialVariableSubstitution(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCustomMaterialVariableSubstitution: a plain
  Python object standing in front of one C++
  QSSGCustomMaterialVariableSubstitution.

  C++ hands a QSSGCustomMaterialVariableSubstitution around as a copy, so
  every C++ QSSGCustomMaterialVariableSubstitution behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGCustomMaterialVariableSubstitution yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGCustomMaterialVariableSubstitution that Python can read are attributes,
  3 in all: 'builtin', 'actualName', 'multiViewDependent'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGCustomMaterialVariableSubstitution::
    ~QSSGCustomMaterialVariableSubstitution()': the destructor: Python
    removes its C++ QSSGCustomMaterialVariableSubstitution by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QSSGCustomMaterialVariableSubstitution is created at the first
    use, not by 'QSSGCustomMaterialVariableSubstitution(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGCustomMaterialVariableSubstitution back gives a
    copy the ritual made for Python, in a new cute
    QSSGCustomMaterialVariableSubstitution.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCustomMaterialVariableSubstitution'

  #  Qt's '~QSSGCustomMaterialVariableSubstitution()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QSSGCustomMaterialVariableSubstitution behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QSSGCustomMaterialVariableSubstitutionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCustomMaterialVariableSubstitution, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  builtin = Field()
  actualName = Field()
  multiViewDependent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @builtin.GET
  def _getBuiltin(self) -> QByteArrayView:
    """
    Reads Qt's data member 'QByteArrayView
    QSSGCustomMaterialVariableSubstitution::builtin' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGCustomMaterialVariableSubstitution. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArrayView
    #      QSSGCustomMaterialVariableSubstitution::builtin
    address = self.uglySide.call(
        'ritual_get_38QSSGCustomMaterialVariableSubstitution7builtin',
    )
    from ..QtCore import QByteArrayView
    return QByteArrayView._cuteInside(address, self)

  @actualName.GET
  def _getActualName(self) -> QByteArrayView:
    """
    Reads Qt's data member 'QByteArrayView
    QSSGCustomMaterialVariableSubstitution::actualName' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGCustomMaterialVariableSubstitution. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArrayView
    #      QSSGCustomMaterialVariableSubstitution::actualName
    address = self.uglySide.call(
        'ritual_get_38QSSGCustomMaterialVariableSubstitution10actualName',
    )
    from ..QtCore import QByteArrayView
    return QByteArrayView._cuteInside(address, self)

  @multiViewDependent.GET
  def _getMultiViewDependent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGCustomMaterialVariableSubstitution::multiViewDependent'.
    """
    #  reads the data member bool
    #      QSSGCustomMaterialVariableSubstitution::multiViewDependent
    return self.uglySide.call(
        'ritual_get_38QSSGCustomMaterialVariableSubstitution18multiViewDepe'
        'ndent',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @builtin.SET
  def _setBuiltin(self, value: QByteArrayView) -> None:
    """
    Writes Qt's data member 'QByteArrayView
    QSSGCustomMaterialVariableSubstitution::builtin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArrayView
    if not isinstance(value, QByteArrayView):
      raise TypeException('builtin', value, QByteArrayView)
    #  writes the data member QByteArrayView
    #      QSSGCustomMaterialVariableSubstitution::builtin
    self.uglySide.call(
        'ritual_set_38QSSGCustomMaterialVariableSubstitution7builtin',
        self._valueOf(value),
    )

  @actualName.SET
  def _setActualName(self, value: QByteArrayView) -> None:
    """
    Writes Qt's data member 'QByteArrayView
    QSSGCustomMaterialVariableSubstitution::actualName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArrayView
    if not isinstance(value, QByteArrayView):
      raise TypeException('actualName', value, QByteArrayView)
    #  writes the data member QByteArrayView
    #      QSSGCustomMaterialVariableSubstitution::actualName
    self.uglySide.call(
        'ritual_set_38QSSGCustomMaterialVariableSubstitution10actualName',
        self._valueOf(value),
    )

  @multiViewDependent.SET
  def _setMultiViewDependent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGCustomMaterialVariableSubstitution::multiViewDependent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiViewDependent', value, bool)
    #  writes the data member bool
    #      QSSGCustomMaterialVariableSubstitution::multiViewDependent
    self.uglySide.call(
        'ritual_set_38QSSGCustomMaterialVariableSubstitution18multiViewDepe'
        'ndent',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGCustomMaterialVariableSubstitution:
    """
    Gives a new QSSGCustomMaterialVariableSubstitution made by Qt's copy
    constructor: a C++ QSSGCustomMaterialVariableSubstitution of its own,
    which Python owns, holding what this one holds.
    """
    return QSSGCustomMaterialVariableSubstitution(self)

  def __deepcopy__(self, memo: dict) -> QSSGCustomMaterialVariableSubstitution:
    """As '__copy__': C++ copies a QSSGCustomMaterialVariableSubstitution whole."""
    return QSSGCustomMaterialVariableSubstitution(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGCustomMaterialVariableSubstitution::
    QSSGCustomMaterialVariableSubstitution()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialvariablesubstitution.html
    """
    #  QSSGCustomMaterialVariableSubstitution::
    #      QSSGCustomMaterialVariableSubstitution()
    self._noteCreation(
        QSSGCustomMaterialVariableSubstitution, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGCustomMaterialVariableSubstitutionC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGCustomMaterialVariableSubstitution) -> None:
    """
    Notes what was given, for Qt's 'QSSGCustomMaterialVariableSubstitution::
    QSSGCustomMaterialVariableSubstitution(const
    QSSGCustomMaterialVariableSubstitution &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustommaterialvariablesubstitution.html

    Parameters
    ----------

    other : QSSGCustomMaterialVariableSubstitution
      Passed on as a value: Qt reads the C++
      QSSGCustomMaterialVariableSubstitution, which stays Python's own.
    """
    #  QSSGCustomMaterialVariableSubstitution::
    #      QSSGCustomMaterialVariableSubstitution(const
    #      QSSGCustomMaterialVariableSubstitution &other)
    self._noteCreation(
        QSSGCustomMaterialVariableSubstitution, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGCustomMaterialVariableSubstitutionC1ERKS_',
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
