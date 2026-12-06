"""
QButtonGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qbuttongroup_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QButtonGroupPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QHash, QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QButtonGroup


class QButtonGroupPrivate(QObjectPrivate):
  """
  The cute side of Qt's QButtonGroupPrivate: a plain Python object standing
  in front of one C++ QButtonGroupPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QButtonGroupPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QButtonGroupPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'detectCheckedButton'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QButtonGroupPrivate that Python can read are attributes, 4 in all:
  'buttonList', 'checkedButton', 'exclusive', 'mapping'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QButtonGroup *QButtonGroupPrivate::q_func() const': takes in
    Python what 'QButtonGroup *QButtonGroupPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QAbstractButton>
    QButtonGroupPrivate::checkedButton': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QButtonGroupPrivate is created at the first use, not by
    'QButtonGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QButtonGroupPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QButtonGroupPrivate'

  #  A C++ QButtonGroupPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QButtonGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QButtonGroupPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  buttonList = Field()
  checkedButton = Field()
  exclusive = Field()
  mapping = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonList.GET
  def _getButtonList(self) -> QList[QAbstractButton]:
    """
    Reads Qt's data member 'QList<QAbstractButton *>
    QButtonGroupPrivate::buttonList' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QButtonGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractButton *>
    #      QButtonGroupPrivate::buttonList
    address = self.uglySide.call(
        'ritual_get_19QButtonGroupPrivate10buttonList',
    )
    from . import QAbstractButton
    return QList[QAbstractButton]._cuteInside(address, self)

  @checkedButton.GET
  def _getCheckedButton(self) -> Optional[QAbstractButton]:
    """
    Reads Qt's data member 'QPointer<QAbstractButton>
    QButtonGroupPrivate::checkedButton'.
    """
    #  reads the data member QPointer<QAbstractButton>
    #      QButtonGroupPrivate::checkedButton
    address = self.uglySide.call(
        'ritual_get_19QButtonGroupPrivate13checkedButton',
    )
    from . import QAbstractButton
    return QAbstractButton._cuteAt(address)

  @exclusive.GET
  def _getExclusive(self) -> bool:
    """
    Reads Qt's data member 'bool QButtonGroupPrivate::exclusive'.
    """
    #  reads the data member bool QButtonGroupPrivate::exclusive
    return self.uglySide.call('ritual_get_19QButtonGroupPrivate9exclusive')

  @mapping.GET
  def _getMapping(self) -> QHash[QAbstractButton, int]:
    """
    Reads Qt's data member 'QHash<QAbstractButton *, int>
    QButtonGroupPrivate::mapping' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QButtonGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QAbstractButton *, int>
    #      QButtonGroupPrivate::mapping
    address = self.uglySide.call('ritual_get_19QButtonGroupPrivate7mapping')
    from . import QAbstractButton
    return QHash[QAbstractButton, int]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonList.SET
  def _setButtonList(self, value: QList[QAbstractButton]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractButton *>
    QButtonGroupPrivate::buttonList'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractButton
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractButton](value)
    if not isinstance(value, QList[QAbstractButton]):
      raise TypeException('buttonList', value, QList[QAbstractButton])
    #  writes the data member QList<QAbstractButton *>
    #      QButtonGroupPrivate::buttonList
    self.uglySide.call(
        'ritual_set_19QButtonGroupPrivate10buttonList', self._valueOf(value),
    )

  @exclusive.SET
  def _setExclusive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QButtonGroupPrivate::exclusive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exclusive', value, bool)
    #  writes the data member bool QButtonGroupPrivate::exclusive
    self.uglySide.call('ritual_set_19QButtonGroupPrivate9exclusive', value)

  @mapping.SET
  def _setMapping(self, value: QHash[QAbstractButton, int]) -> None:
    """
    Writes Qt's data member 'QHash<QAbstractButton *, int>
    QButtonGroupPrivate::mapping'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractButton
    if isinstance(value, (list, tuple)):
      value = QHash[QAbstractButton, int](value)
    if not isinstance(value, QHash[QAbstractButton, int]):
      raise TypeException('mapping', value, QHash[QAbstractButton, int])
    #  writes the data member QHash<QAbstractButton *, int>
    #      QButtonGroupPrivate::mapping
    self.uglySide.call(
        'ritual_set_19QButtonGroupPrivate7mapping', self._valueOf(value),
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
    'QButtonGroupPrivate::QButtonGroupPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbuttongroupprivate.html#QButtonGroupPrivate
    """
    #  QButtonGroupPrivate::QButtonGroupPrivate()
    self._noteCreation(QButtonGroupPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QButtonGroupPrivateC1Ev',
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

  def q_func(self) -> Optional[QButtonGroup]:
    """
    Calls Qt's 'QButtonGroup *QButtonGroupPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qbuttongroupprivate.html#q_func

    Returns
    -------

    Optional[QButtonGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QButtonGroup *QButtonGroupPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QButtonGroupPrivate6q_funcEv')
    from . import QButtonGroup
    return QButtonGroup._cuteAt(address)

  def detectCheckedButton(self) -> None:
    """
    Calls Qt's 'void QButtonGroupPrivate::detectCheckedButton()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbuttongroupprivate.html#detectCheckedButton
    """
    #  void QButtonGroupPrivate::detectCheckedButton()
    self.uglySide.call(
        'ritual_ZN19QButtonGroupPrivate19detectCheckedButtonEv',
    )
