"""
QSpinBoxValidator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractspinbox_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSpinBoxValidator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QValidator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QAbstractSpinBox, QAbstractSpinBoxPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractSpinBox = WAIT['QAbstractSpinBox']
  QAbstractSpinBoxPrivate = WAIT['QAbstractSpinBoxPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSpinBoxValidator(QValidator):
  """
  The cute side of Qt's QSpinBoxValidator: a plain Python object standing in
  front of one C++ QSpinBoxValidator.

  It is built on the cute 'QValidator', as Qt's QSpinBoxValidator is built on
  Qt's QValidator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSpinBoxValidator that has a ritual and that Python
  can call so far, 2 names in all: 'validate', 'fixup'. It can be made from
  Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QSpinBoxValidator is created at the first use, not by
    'QSpinBoxValidator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSpinBoxValidator.
  - Qt tells when it has removed the C++ QSpinBoxValidator. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpinBoxValidator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, int)
  def validate(
      self,
      input: str,
      pos: int,
  ) -> Tuple[QValidator.State, str, int]:
    """
    Calls Qt's 'QValidator::State QSpinBoxValidator::validate(QString &input,
    int &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qspinboxvalidator.html#validate

    Parameters
    ----------

    input : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    pos : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QValidator.State, str, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QValidator.State(number)'
      gives. Then what Qt left in 'input' and 'pos'.
    """
    #  QValidator::State QSpinBoxValidator::validate(QString &input, int &a1)
    #      const
    input = Rituals.holdText(input)
    pos = ctypes.c_int(pos)
    given = QValidator.State(self.uglySide.call(
        'ritual_ZNK17QSpinBoxValidator8validateER7QStringRi',
        input, ctypes.addressof(pos),
    ))
    return given, Rituals.releaseText(input), pos.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractSpinBox, QAbstractSpinBoxPrivate)
  @overload(QAbstractSpinBox, NoneType)
  @overload(NoneType, QAbstractSpinBoxPrivate)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      qptr: Optional[QAbstractSpinBox],
      dptr: Optional[QAbstractSpinBoxPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSpinBoxValidator::QSpinBoxValidator(QAbstractSpinBox *qptr,
    QAbstractSpinBoxPrivate *dptr)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspinboxvalidator.html#QSpinBoxValidator

    Parameters
    ----------

    qptr : Optional[QAbstractSpinBox]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dptr : Optional[QAbstractSpinBoxPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSpinBoxValidator::QSpinBoxValidator(QAbstractSpinBox *qptr,
    #      QAbstractSpinBoxPrivate *dptr)
    self._noteCreation(QSpinBoxValidator, lambda: Rituals.call(
        'ritual_ZN17QSpinBoxValidatorC1EP16QAbstractSpinBoxP23QAbstractSpin'
        'BoxPrivate',
        self._addressOf(qptr), self._addressOf(dptr),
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

  @overload(str)
  def fixup(self, input: str) -> str:
    """
    Calls Qt's 'void QSpinBoxValidator::fixup(QString &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qspinboxvalidator.html#fixup

    Parameters
    ----------

    input : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    str
      What Qt left in 'input', in that order.
    """
    #  void QSpinBoxValidator::fixup(QString &a0) const
    input = Rituals.holdText(input)
    self.uglySide.call(
        'ritual_ZNK17QSpinBoxValidator5fixupER7QString', input,
    )
    return Rituals.releaseText(input)
