"""
QIntValidator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QValidator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIntValidator(QValidator):
  """
  The cute side of Qt's QIntValidator: a plain Python object standing in
  front of one C++ QIntValidator.

  It is built on the cute 'QValidator', as Qt's QIntValidator is built on
  Qt's QValidator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIntValidator that has a ritual and that Python can
  call so far, 11 names in all: 'metaObject', 'tr', 'validate', 'fixup',
  'setBottom', 'setTop', 'setRange', 'bottom', 'top', 'bottomChanged',
  'topChanged'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QIntValidator that Python can read are attributes, 2
  in all: 'b', 't'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QIntValidator::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QIntValidator::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QIntValidator::~QIntValidator()': the destructor: Python never
    removes a C++ QIntValidator.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QIntValidator is created at the first use, not by
    'QIntValidator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIntValidator.
  - Qt tells when it has removed the C++ QIntValidator. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QIntValidator::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIntValidator::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QIntValidator2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIntValidator'
  #  The signals Qt declares in QIntValidator, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('bottomChanged', 'topChanged')

  #  A C++ QIntValidator Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIntValidator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIntValidator, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  b = Field()
  t = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @b.GET
  def _getB(self) -> int:
    """
    Reads Qt's data member 'int QIntValidator::b'.
    """
    #  reads the data member int QIntValidator::b
    return self.uglySide.call('ritual_get_13QIntValidator1b')

  @t.GET
  def _getT(self) -> int:
    """
    Reads Qt's data member 'int QIntValidator::t'.
    """
    #  reads the data member int QIntValidator::t
    return self.uglySide.call('ritual_get_13QIntValidator1t')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QIntValidator::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QIntValidator::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QIntValidator10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str, int)
  def validate(
      self,
      input: str,
      a1: int,
  ) -> Tuple[QValidator.State, str, int]:
    """
    Calls Qt's 'QValidator::State QIntValidator::validate(QString &a0, int
    &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#validate

    Parameters
    ----------

    input : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    a1 : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QValidator.State, str, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QValidator.State(number)'
      gives. Then what Qt left in 'input' and 'a1'.
    """
    #  QValidator::State QIntValidator::validate(QString &a0, int &a1) const
    input = Rituals.holdText(input)
    a1 = ctypes.c_int(a1)
    ritual = 'ritual_ZNK13QIntValidator8validateER7QStringRi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QIntValidator8validateER7QStringRi'
    given = QValidator.State(self.uglySide.call(
        ritual, input, ctypes.addressof(a1),
    ))
    return given, Rituals.releaseText(input), a1.value

  def bottom(self) -> int:
    """
    Calls Qt's 'int QIntValidator::bottom() const'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#bottom
    """
    #  int QIntValidator::bottom() const
    return self.uglySide.call('ritual_ZNK13QIntValidator6bottomEv')

  def top(self) -> int:
    """
    Calls Qt's 'int QIntValidator::top() const'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#top
    """
    #  int QIntValidator::top() const
    return self.uglySide.call('ritual_ZNK13QIntValidator3topEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @b.SET
  def _setB(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIntValidator::b'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('b', value, int)
    #  writes the data member int QIntValidator::b
    self.uglySide.call('ritual_set_13QIntValidator1b', value)

  @t.SET
  def _setT(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIntValidator::t'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('t', value, int)
    #  writes the data member int QIntValidator::t
    self.uglySide.call('ritual_set_13QIntValidator1t', value)

  @overload(int)
  def setBottom(self, bottom: int) -> None:
    """
    Calls Qt's 'void QIntValidator::setBottom(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#setBottom

    Parameters
    ----------

    bottom : int
      Passed on as it is.
    """
    #  void QIntValidator::setBottom(int a0)
    self.uglySide.call('ritual_ZN13QIntValidator9setBottomEi', bottom)

  @overload(int)
  def setTop(self, top: int) -> None:
    """
    Calls Qt's 'void QIntValidator::setTop(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#setTop

    Parameters
    ----------

    top : int
      Passed on as it is.
    """
    #  void QIntValidator::setTop(int a0)
    self.uglySide.call('ritual_ZN13QIntValidator6setTopEi', top)

  @overload(int, int)
  def setRange(self, bottom: int, top: int) -> None:
    """
    Calls Qt's 'void QIntValidator::setRange(int bottom, int top)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#setRange

    Parameters
    ----------

    bottom : int
      Passed on as it is.

    top : int
      Passed on as it is.
    """
    #  void QIntValidator::setRange(int bottom, int top)
    self.uglySide.call('ritual_ZN13QIntValidator8setRangeEii', bottom, top)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QIntValidator::QIntValidator(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#QIntValidator

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QIntValidator::QIntValidator(QObject *parent)
    self._noteCreation(QIntValidator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QIntValidatorC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(int, int)
  @overload(int, int, QObject)
  @overload(int, int, NoneType)
  def __init__(
      self,
      bottom: int,
      top: int,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QIntValidator::QIntValidator(int bottom,
    int top, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#QIntValidator

    Parameters
    ----------

    bottom : int
      Passed on as it is.

    top : int
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QIntValidator::QIntValidator(int bottom, int top, QObject *parent)
    self._noteCreation(QIntValidator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QIntValidatorC1EiiP7QObject',
        bottom, top, self._addressOf(parent, 'QObject'),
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
    Calls Qt's 'void QIntValidator::fixup(QString &input) const'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#fixup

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
    #  void QIntValidator::fixup(QString &input) const
    input = Rituals.holdText(input)
    ritual = 'ritual_ZNK13QIntValidator5fixupER7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QIntValidator5fixupER7QString'
    self.uglySide.call(ritual, input)
    return Rituals.releaseText(input)

  @overload(int)
  def bottomChanged(self, bottom: int) -> None:
    """
    Calls Qt's 'void QIntValidator::bottomChanged(int bottom)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#bottomChanged

    Parameters
    ----------

    bottom : int
      Passed on as it is.
    """
    #  void QIntValidator::bottomChanged(int bottom)
    self.uglySide.call('ritual_ZN13QIntValidator13bottomChangedEi', bottom)

  @overload(int)
  def topChanged(self, top: int) -> None:
    """
    Calls Qt's 'void QIntValidator::topChanged(int top)'.

    Qt's own words: https://doc.qt.io/qt-6/qintvalidator.html#topChanged

    Parameters
    ----------

    top : int
      Passed on as it is.
    """
    #  void QIntValidator::topChanged(int top)
    self.uglySide.call('ritual_ZN13QIntValidator10topChangedEi', top)
