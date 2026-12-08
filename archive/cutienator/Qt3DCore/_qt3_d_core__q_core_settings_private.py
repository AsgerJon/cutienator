"""
Qt3DCore::QCoreSettingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qcoresettings_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QCoreSettingsPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCoreSettingsPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DCore::QCoreSettingsPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QCoreSettingsPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DCore::QCoreSettingsPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QCoreSettingsPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'get'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QCoreSettingsPrivate that Python can read are attributes, 1 in
  all: 'm_boundingVolumesEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCoreSettings *Qt3DCore::QCoreSettingsPrivate::q_func()
    const': takes in Python what 'QCoreSettings
    *Qt3DCore::QCoreSettingsPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QCoreSettingsPrivate is created at the first use, not
    by 'Qt3DCore::QCoreSettingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QCoreSettingsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QCoreSettings'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DCore.QCoreSettings],
  ) -> Optional[QCoreSettingsPrivate]:
    """
    Calls Qt's 'QCoreSettingsPrivate
    *Qt3DCore::QCoreSettingsPrivate::get(QCoreSettings *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcoresettingsprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QCoreSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCoreSettingsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoreSettingsPrivate
    #      *Qt3DCore::QCoreSettingsPrivate::get(QCoreSettings *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore20QCoreSettingsPrivate3getEPNS_13QCoreSettingsE',
        CuteMixin._addressOf(q),
    )
    return QCoreSettingsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QCoreSettingsPrivate'

  #  A C++ Qt3DCore::QCoreSettingsPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QCoreSettingsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QCoreSettingsPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_boundingVolumesEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boundingVolumesEnabled.GET
  def _getM_boundingVolumesEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled'.
    """
    #  reads the data member bool
    #      Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QCoreSettingsPrivate24m_boundingVolumesEnabl'
        'ed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boundingVolumesEnabled.SET
  def _setM_boundingVolumesEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_boundingVolumesEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QCoreSettingsPrivate::m_boundingVolumesEnabled
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QCoreSettingsPrivate24m_boundingVolumesEnabl'
        'ed',
        value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QCoreSettingsPrivate::QCoreSettingsPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcoresettingsprivate.html
    """
    #  Qt3DCore::QCoreSettingsPrivate::QCoreSettingsPrivate()
    self._noteCreation(QCoreSettingsPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore20QCoreSettingsPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QCoreSettings]:
    """
    Calls Qt's 'QCoreSettings *Qt3DCore::QCoreSettingsPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcoresettingsprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QCoreSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoreSettings *Qt3DCore::QCoreSettingsPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore20QCoreSettingsPrivate6q_funcEv',
    )
    return Qt3DCore.QCoreSettings._cuteAt(address)
