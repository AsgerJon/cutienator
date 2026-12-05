"""
Qt3DCore::Sqt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/sqt_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means Qt3DCore::Sqt to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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
  from ..QtGui import QMatrix4x4


class Sqt(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::Sqt: a plain Python object standing in
  front of one C++ Qt3DCore::Sqt.

  C++ hands a Qt3DCore::Sqt around as a copy, so every C++ Qt3DCore::Sqt
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::Sqt that has a ritual and that Python can
  call so far, 2 names in all: 'toMatrix', '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's Qt3DCore::Sqt
  that Python can read are attributes, 5 in all: 'rotation', 'scale', 'pad1',
  'translation', 'pad2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::Sqt::~Sqt()': the destructor: Python removes its C++
    Qt3DCore::Sqt by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::Sqt is created at the first use, not by
    'Qt3DCore::Sqt(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::Sqt back gives a copy the ritual made for
    Python, in a new cute Qt3DCore::Sqt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Sqt'

  #  Qt's '~Qt3DCore::Sqt()'. Naming it makes this a value class: Python owns
  #  every C++ Qt3DCore::Sqt behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore3SqtD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::Sqt, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rotation = Field()
  scale = Field()
  pad1 = Field()
  translation = Field()
  pad2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.GET
  def _getRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Qt3DCore::Sqt::rotation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::Sqt. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion Qt3DCore::Sqt::rotation
    address = self.uglySide.call('ritual_get_8Qt3DCore3Sqt8rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::Sqt::scale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::Sqt. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::Sqt::scale
    address = self.uglySide.call('ritual_get_8Qt3DCore3Sqt5scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @pad1.GET
  def _getPad1(self) -> float:
    """
    Reads Qt's data member 'float Qt3DCore::Sqt::pad1'.
    """
    #  reads the data member float Qt3DCore::Sqt::pad1
    return self.uglySide.call('ritual_get_8Qt3DCore3Sqt4pad1')

  @translation.GET
  def _getTranslation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::Sqt::translation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::Sqt. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::Sqt::translation
    address = self.uglySide.call('ritual_get_8Qt3DCore3Sqt11translation')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @pad2.GET
  def _getPad2(self) -> float:
    """
    Reads Qt's data member 'float Qt3DCore::Sqt::pad2'.
    """
    #  reads the data member float Qt3DCore::Sqt::pad2
    return self.uglySide.call('ritual_get_8Qt3DCore3Sqt4pad2')

  def toMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 Qt3DCore::Sqt::toMatrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-sqt.html#toMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 Qt3DCore::Sqt::toMatrix() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore3Sqt8toMatrixEv')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.SET
  def _setRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion Qt3DCore::Sqt::rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('rotation', value, QQuaternion)
    #  writes the data member QQuaternion Qt3DCore::Sqt::rotation
    self.uglySide.call(
        'ritual_set_8Qt3DCore3Sqt8rotation', self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::Sqt::scale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::Sqt::scale
    self.uglySide.call(
        'ritual_set_8Qt3DCore3Sqt5scale', self._valueOf(value),
    )

  @pad1.SET
  def _setPad1(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DCore::Sqt::pad1'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pad1', value, int, float)
    #  writes the data member float Qt3DCore::Sqt::pad1
    self.uglySide.call('ritual_set_8Qt3DCore3Sqt4pad1', value)

  @translation.SET
  def _setTranslation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::Sqt::translation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('translation', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::Sqt::translation
    self.uglySide.call(
        'ritual_set_8Qt3DCore3Sqt11translation', self._valueOf(value),
    )

  @pad2.SET
  def _setPad2(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DCore::Sqt::pad2'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pad2', value, int, float)
    #  writes the data member float Qt3DCore::Sqt::pad2
    self.uglySide.call('ritual_set_8Qt3DCore3Sqt4pad2', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Sqt:
    """
    Gives a new Qt3DCore::Sqt made by Qt's copy constructor: a C++
    Qt3DCore::Sqt of its own, which Python owns, holding what this one holds.
    """
    return Sqt(self)

  def __deepcopy__(self, memo: dict) -> Sqt:
    """As '__copy__': C++ copies a Qt3DCore::Sqt whole."""
    return Sqt(self)

  @overload(THIS)
  def __eq__(self, rhs: Sqt) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::Sqt::operator==(const Sqt &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-sqt.html#operator==

    Parameters
    ----------

    rhs : Sqt
      Passed on as a value: Qt reads the C++ Qt3DCore::Sqt, which stays
      Python's own.
    """
    #  bool Qt3DCore::Sqt::operator==(const Sqt &rhs) const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore3SqteqERKS0_', self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::Sqt::Sqt()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-sqt.html#Sqt
    """
    #  Qt3DCore::Sqt::Sqt()
    self._noteCreation(Sqt, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore3SqtC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Sqt) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::Sqt::Sqt(const Qt3DCore::Sqt
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-sqt.html#Sqt

    Parameters
    ----------

    other : Sqt
      Passed on as a value: Qt reads the C++ Qt3DCore::Sqt, which stays
      Python's own.
    """
    #  Qt3DCore::Sqt::Sqt(const Qt3DCore::Sqt &other)
    self._noteCreation(Sqt, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore3SqtC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<Qt3DCore::Sqt>': the list of Qt3DCore::Sqt, which 'QList[Sqt]'
#  gives. It is made here, so that there is one as soon as there can be a
#  Qt3DCore::Sqt.
QList.createSpecialization(
    Sqt, 'value',
    make='ritual_list_make_Qt3DCore__Sqt',
    add='ritual_list_add_Qt3DCore__Sqt',
    size='ritual_list_size_Qt3DCore__Sqt',
    at='ritual_list_at_Qt3DCore__Sqt',
    drop='ritual_list_drop_Qt3DCore__Sqt',
)
