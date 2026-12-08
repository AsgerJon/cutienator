"""
Qt3DRender::QParameterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qparameter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QParameterPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QParameterPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QParameterPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QParameterPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QParameterPrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QParameterPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'setValue'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QParameterPrivate that Python can read are attributes, 3 in
  all: 'm_name', 'm_value', 'm_backendValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QParameter *Qt3DRender::QParameterPrivate::q_func() const':
    takes in Python what 'QParameter
    *Qt3DRender::QParameterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QParameterPrivate is created at the first use, not by
    'Qt3DRender::QParameterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QParameterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QParameterPrivate'

  #  A C++ Qt3DRender::QParameterPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QParameterPrivate'

  #  The functions Qt calls itself that Qt3DRender::QParameterPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setValue': (
          ('_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QParameterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_value = Field()
  m_backendValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::QParameterPrivate::m_name'.
    """
    #  reads the data member QString Qt3DRender::QParameterPrivate::m_name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QParameterPrivate6m_name',
    )

  @m_value.GET
  def _getM_value(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant Qt3DRender::QParameterPrivate::m_value'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QParameterPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant Qt3DRender::QParameterPrivate::m_value
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QParameterPrivate7m_value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_backendValue.GET
  def _getM_backendValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    Qt3DRender::QParameterPrivate::m_backendValue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QParameterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      Qt3DRender::QParameterPrivate::m_backendValue
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QParameterPrivate14m_backendValue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::QParameterPrivate::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DRender::QParameterPrivate::m_name
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QParameterPrivate6m_name', value,
    )

  @m_value.SET
  def _setM_value(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::QParameterPrivate::m_value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_value', value, QVariant)
    #  writes the data member QVariant Qt3DRender::QParameterPrivate::m_value
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QParameterPrivate7m_value',
        self._valueOf(value),
    )

  @m_backendValue.SET
  def _setM_backendValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::QParameterPrivate::m_backendValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_backendValue', value, QVariant)
    #  writes the data member QVariant
    #      Qt3DRender::QParameterPrivate::m_backendValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QParameterPrivate14m_backendValue',
        self._valueOf(value),
    )

  @overload(QVariant)
  def setValue(self, v: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DRender::QParameterPrivate::setValue(const QVariant
    &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameterprivate.html#setValue

    Parameters
    ----------

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DRender::QParameterPrivate::setValue(const QVariant &v)
    ritual = 'ritual_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVarian'
          't')
    self.uglySide.call(ritual, self._valueOf(v))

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
    'Qt3DRender::QParameterPrivate::QParameterPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameterprivate.html
    """
    #  Qt3DRender::QParameterPrivate::QParameterPrivate()
    self._noteCreation(QParameterPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QParameterPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QParameter]:
    """
    Calls Qt's 'QParameter *Qt3DRender::QParameterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameterprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QParameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QParameter *Qt3DRender::QParameterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QParameterPrivate6q_funcEv',
    )
    return Qt3DRender.QParameter._cuteAt(address)
