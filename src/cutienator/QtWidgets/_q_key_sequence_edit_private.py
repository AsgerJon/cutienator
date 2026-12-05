"""
QKeySequenceEditPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qkeysequenceedit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QKeySequenceEditPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QKeySequenceEdit

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QKeySequenceEditPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QKeySequenceEditPrivate: a plain Python object
  standing in front of one C++ QKeySequenceEditPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QKeySequenceEditPrivate
  is built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QKeySequenceEditPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'q_func', 'init',
  'translateModifiers', 'resetState', 'finishEditing', 'rebuildKeySequence'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QKeySequenceEditPrivate that Python can read are attributes, 6 in all:
  'lineEdit', 'keySequence', 'keyNum', 'maximumSequenceLength', 'prevKey',
  'finishingKeyCombinations'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QKeySequenceEdit *QKeySequenceEditPrivate::q_func() const':
    takes in Python what 'QKeySequenceEdit
    *QKeySequenceEditPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QKeySequenceEditPrivate is created at the first use, not by
    'QKeySequenceEditPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QKeySequenceEditPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QKeySequenceEditPrivate'

  #  A C++ QKeySequenceEditPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QKeySequenceEditPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QKeySequenceEditPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lineEdit = Field()
  keySequence = Field()
  keyNum = Field()
  maximumSequenceLength = Field()
  prevKey = Field()
  finishingKeyCombinations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineEdit.GET
  def _getLineEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QKeySequenceEditPrivate::lineEdit'.
    """
    #  reads the data member QLineEdit * QKeySequenceEditPrivate::lineEdit
    address = self.uglySide.call(
        'ritual_get_23QKeySequenceEditPrivate8lineEdit',
    )
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @keySequence.GET
  def _getKeySequence(self) -> QKeySequence:
    """
    Reads Qt's data member 'QKeySequence
    QKeySequenceEditPrivate::keySequence' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QKeySequenceEditPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QKeySequence
    #      QKeySequenceEditPrivate::keySequence
    address = self.uglySide.call(
        'ritual_get_23QKeySequenceEditPrivate11keySequence',
    )
    from ..QtGui import QKeySequence
    return QKeySequence._cuteInside(address, self)

  @keyNum.GET
  def _getKeyNum(self) -> int:
    """
    Reads Qt's data member 'int QKeySequenceEditPrivate::keyNum'.
    """
    #  reads the data member int QKeySequenceEditPrivate::keyNum
    return self.uglySide.call('ritual_get_23QKeySequenceEditPrivate6keyNum')

  @maximumSequenceLength.GET
  def _getMaximumSequenceLength(self) -> int:
    """
    Reads Qt's data member 'int
    QKeySequenceEditPrivate::maximumSequenceLength'.
    """
    #  reads the data member int
    #      QKeySequenceEditPrivate::maximumSequenceLength
    return self.uglySide.call(
        'ritual_get_23QKeySequenceEditPrivate21maximumSequenceLength',
    )

  @prevKey.GET
  def _getPrevKey(self) -> int:
    """
    Reads Qt's data member 'int QKeySequenceEditPrivate::prevKey'.
    """
    #  reads the data member int QKeySequenceEditPrivate::prevKey
    return self.uglySide.call('ritual_get_23QKeySequenceEditPrivate7prevKey')

  @finishingKeyCombinations.GET
  def _getFinishingKeyCombinations(self) -> QList[QKeyCombination]:
    """
    Reads Qt's data member 'QList<QKeyCombination>
    QKeySequenceEditPrivate::finishingKeyCombinations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QKeySequenceEditPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QKeyCombination>
    #      QKeySequenceEditPrivate::finishingKeyCombinations
    address = self.uglySide.call(
        'ritual_get_23QKeySequenceEditPrivate24finishingKeyCombinations',
    )
    from ..QtCore import QKeyCombination
    return QList[QKeyCombination]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineEdit.SET
  def _setLineEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QKeySequenceEditPrivate::lineEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('lineEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QKeySequenceEditPrivate::lineEdit
    self.uglySide.call(
        'ritual_set_23QKeySequenceEditPrivate8lineEdit',
        self._addressOf(value),
    )

  @keySequence.SET
  def _setKeySequence(self, value: QKeySequence) -> None:
    """
    Writes Qt's data member 'QKeySequence
    QKeySequenceEditPrivate::keySequence'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QKeySequence
    if not isinstance(value, QKeySequence):
      raise TypeException('keySequence', value, QKeySequence)
    #  writes the data member QKeySequence
    #      QKeySequenceEditPrivate::keySequence
    self.uglySide.call(
        'ritual_set_23QKeySequenceEditPrivate11keySequence',
        self._valueOf(value),
    )

  @keyNum.SET
  def _setKeyNum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QKeySequenceEditPrivate::keyNum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyNum', value, int)
    #  writes the data member int QKeySequenceEditPrivate::keyNum
    self.uglySide.call('ritual_set_23QKeySequenceEditPrivate6keyNum', value)

  @maximumSequenceLength.SET
  def _setMaximumSequenceLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QKeySequenceEditPrivate::maximumSequenceLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumSequenceLength', value, int)
    #  writes the data member int
    #      QKeySequenceEditPrivate::maximumSequenceLength
    self.uglySide.call(
        'ritual_set_23QKeySequenceEditPrivate21maximumSequenceLength', value,
    )

  @prevKey.SET
  def _setPrevKey(self, value: int) -> None:
    """
    Writes Qt's data member 'int QKeySequenceEditPrivate::prevKey'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('prevKey', value, int)
    #  writes the data member int QKeySequenceEditPrivate::prevKey
    self.uglySide.call('ritual_set_23QKeySequenceEditPrivate7prevKey', value)

  @finishingKeyCombinations.SET
  def _setFinishingKeyCombinations(
      self,
      value: QList[QKeyCombination],
  ) -> None:
    """
    Writes Qt's data member 'QList<QKeyCombination>
    QKeySequenceEditPrivate::finishingKeyCombinations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QKeyCombination
    if isinstance(value, (list, tuple)):
      value = QList[QKeyCombination](value)
    if not isinstance(value, QList[QKeyCombination]):
      raise TypeException(
          'finishingKeyCombinations', value, QList[QKeyCombination])
    #  writes the data member QList<QKeyCombination>
    #      QKeySequenceEditPrivate::finishingKeyCombinations
    self.uglySide.call(
        'ritual_set_23QKeySequenceEditPrivate24finishingKeyCombinations',
        self._valueOf(value),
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
    'QKeySequenceEditPrivate::QKeySequenceEditPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html
    """
    #  QKeySequenceEditPrivate::QKeySequenceEditPrivate()
    self._noteCreation(QKeySequenceEditPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QKeySequenceEditPrivateC1Ev',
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

  def q_func(self) -> Optional[QKeySequenceEdit]:
    """
    Calls Qt's 'QKeySequenceEdit *QKeySequenceEditPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#q_func

    Returns
    -------

    Optional[QKeySequenceEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QKeySequenceEdit *QKeySequenceEditPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QKeySequenceEditPrivate6q_funcEv',
    )
    from . import QKeySequenceEdit
    return QKeySequenceEdit._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QKeySequenceEditPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#init
    """
    #  void QKeySequenceEditPrivate::init()
    self.uglySide.call('ritual_ZN23QKeySequenceEditPrivate4initEv')

  @overload(Qt.KeyboardModifiers, str)
  def translateModifiers(
      self,
      state: Qt.KeyboardModifiers,
      text: str,
  ) -> int:
    """
    Calls Qt's 'int
    QKeySequenceEditPrivate::translateModifiers(Qt::KeyboardModifiers state,
    const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#translateModifiers

    Parameters
    ----------

    state : Qt.KeyboardModifiers
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QKeySequenceEditPrivate::translateModifiers(Qt::KeyboardModifiers
    #      state, const QString &text)
    return self.uglySide.call(
        'ritual_ZN23QKeySequenceEditPrivate18translateModifiersE6QFlagsIN2Q'
        't16KeyboardModifierEERK7QString',
        state.value, text,
    )

  def resetState(self) -> None:
    """
    Calls Qt's 'void QKeySequenceEditPrivate::resetState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#resetState
    """
    #  void QKeySequenceEditPrivate::resetState()
    self.uglySide.call('ritual_ZN23QKeySequenceEditPrivate10resetStateEv')

  def finishEditing(self) -> None:
    """
    Calls Qt's 'void QKeySequenceEditPrivate::finishEditing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#finishEditing
    """
    #  void QKeySequenceEditPrivate::finishEditing()
    self.uglySide.call('ritual_ZN23QKeySequenceEditPrivate13finishEditingEv')

  def rebuildKeySequence(self) -> None:
    """
    Calls Qt's 'void QKeySequenceEditPrivate::rebuildKeySequence()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequenceeditprivate.html#rebuildKeySequence
    """
    #  void QKeySequenceEditPrivate::rebuildKeySequence()
    self.uglySide.call(
        'ritual_ZN23QKeySequenceEditPrivate18rebuildKeySequenceEv',
    )
