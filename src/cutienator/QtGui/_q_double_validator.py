"""
QDoubleValidator binding of the Qt C++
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
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject
from . import QValidator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDoubleValidator(QValidator):
  """
  The cute side of Qt's QDoubleValidator: a plain Python object standing in
  front of one C++ QDoubleValidator.

  It is built on the cute 'QValidator', as Qt's QDoubleValidator is built on
  Qt's QValidator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDoubleValidator that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'tr', 'validate', 'fixup',
  'setRange', 'setBottom', 'setTop', 'setDecimals', 'setNotation', 'bottom',
  'top', 'decimals', 'notation', 'bottomChanged', 'topChanged',
  'decimalsChanged', 'notationChanged', 'd_func'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QDoubleValidator that
  Python can read are attributes, 3 in all: 'b', 't', 'dec'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDoubleValidator::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QDoubleValidator::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QDoubleValidator::~QDoubleValidator()': the destructor: Python
    never removes a C++ QDoubleValidator.
  - Qt's 'const QDoubleValidatorPrivate *QDoubleValidator::d_func() const':
    takes in Python what 'QDoubleValidatorPrivate
    *QDoubleValidator::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 29 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDoubleValidator is created at the first use, not by
    'QDoubleValidator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDoubleValidator.
  - Qt tells when it has removed the C++ QDoubleValidator. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QDoubleValidator, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Notation(CuteNum):
    """
    The enum 'QDoubleValidator::Notation' of Qt, with the 2 names Qt gives in
    it.
    """

    StandardNotation = Kee[int](0)
    ScientificNotation = Kee[int](1)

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
    Calls Qt's 'QString QDoubleValidator::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#tr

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
    #  QString QDoubleValidator::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDoubleValidator2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDoubleValidator'
  #  The signals Qt declares in QDoubleValidator, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'bottomChanged', 'topChanged', 'decimalsChanged', 'notationChanged',
  )

  #  A C++ QDoubleValidator Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDoubleValidator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDoubleValidator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  b = Field()
  t = Field()
  dec = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @b.GET
  def _getB(self) -> float:
    """
    Reads Qt's data member 'double QDoubleValidator::b'.
    """
    #  reads the data member double QDoubleValidator::b
    return self.uglySide.call('ritual_get_16QDoubleValidator1b')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'double QDoubleValidator::t'.
    """
    #  reads the data member double QDoubleValidator::t
    return self.uglySide.call('ritual_get_16QDoubleValidator1t')

  @dec.GET
  def _getDec(self) -> int:
    """
    Reads Qt's data member 'int QDoubleValidator::dec'.
    """
    #  reads the data member int QDoubleValidator::dec
    return self.uglySide.call('ritual_get_16QDoubleValidator3dec')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDoubleValidator::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDoubleValidator::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QDoubleValidator10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str, int)
  def validate(
      self,
      input: str,
      a1: int,
  ) -> Tuple[QValidator.State, str, int]:
    """
    Calls Qt's 'QValidator::State QDoubleValidator::validate(QString &a0, int
    &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#validate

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
    #  QValidator::State QDoubleValidator::validate(QString &a0, int &a1)
    #      const
    input = Rituals.holdText(input)
    a1 = ctypes.c_int(a1)
    ritual = 'ritual_ZNK16QDoubleValidator8validateER7QStringRi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QDoubleValidator8validateER7QStringRi'
    given = QValidator.State(self.uglySide.call(
        ritual, input, ctypes.addressof(a1),
    ))
    return given, Rituals.releaseText(input), a1.value

  def bottom(self) -> float:
    """
    Calls Qt's 'double QDoubleValidator::bottom() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#bottom
    """
    #  double QDoubleValidator::bottom() const
    return self.uglySide.call('ritual_ZNK16QDoubleValidator6bottomEv')

  def top(self) -> float:
    """
    Calls Qt's 'double QDoubleValidator::top() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#top
    """
    #  double QDoubleValidator::top() const
    return self.uglySide.call('ritual_ZNK16QDoubleValidator3topEv')

  def decimals(self) -> int:
    """
    Calls Qt's 'int QDoubleValidator::decimals() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#decimals
    """
    #  int QDoubleValidator::decimals() const
    return self.uglySide.call('ritual_ZNK16QDoubleValidator8decimalsEv')

  def notation(self) -> Notation:
    """
    Calls Qt's 'Notation QDoubleValidator::notation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#notation

    Returns
    -------

    Notation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Notation(number)' gives.
    """
    #  Notation QDoubleValidator::notation() const
    return QDoubleValidator.Notation(self.uglySide.call(
        'ritual_ZNK16QDoubleValidator8notationEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @b.SET
  def _setB(self, value: float) -> None:
    """
    Writes Qt's data member 'double QDoubleValidator::b'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('b', value, int, float)
    #  writes the data member double QDoubleValidator::b
    self.uglySide.call('ritual_set_16QDoubleValidator1b', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'double QDoubleValidator::t'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member double QDoubleValidator::t
    self.uglySide.call('ritual_set_16QDoubleValidator1t', value)

  @dec.SET
  def _setDec(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDoubleValidator::dec'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dec', value, int)
    #  writes the data member int QDoubleValidator::dec
    self.uglySide.call('ritual_set_16QDoubleValidator3dec', value)

  @overload(float, float, int)
  def setRange(self, bottom: float, top: float, decimals: int) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setRange(double bottom, double top,
    int decimals)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setRange

    Parameters
    ----------

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    decimals : int
      Passed on as it is.
    """
    #  void QDoubleValidator::setRange(double bottom, double top, int
    #      decimals)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator8setRangeEddi', bottom, top, decimals,
    )

  @overload(float, float)
  def setRange(self, bottom: float, top: float) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setRange(double bottom, double top)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setRange

    Parameters
    ----------

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.
    """
    #  void QDoubleValidator::setRange(double bottom, double top)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator8setRangeEdd', bottom, top,
    )

  @overload(float)
  def setBottom(self, bottom: float) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setBottom(double a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setBottom

    Parameters
    ----------

    bottom : float
      Passed on as it is.
    """
    #  void QDoubleValidator::setBottom(double a0)
    self.uglySide.call('ritual_ZN16QDoubleValidator9setBottomEd', bottom)

  @overload(float)
  def setTop(self, top: float) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setTop(double a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setTop

    Parameters
    ----------

    top : float
      Passed on as it is.
    """
    #  void QDoubleValidator::setTop(double a0)
    self.uglySide.call('ritual_ZN16QDoubleValidator6setTopEd', top)

  @overload(int)
  def setDecimals(self, decimals: int) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setDecimals(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setDecimals

    Parameters
    ----------

    decimals : int
      Passed on as it is.
    """
    #  void QDoubleValidator::setDecimals(int a0)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator11setDecimalsEi', decimals,
    )

  @overload(Notation)
  def setNotation(self, newNotation: Notation) -> None:
    """
    Calls Qt's 'void QDoubleValidator::setNotation(Notation a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#setNotation

    Parameters
    ----------

    newNotation : Notation
      Passed on as its number.
    """
    #  void QDoubleValidator::setNotation(Notation a0)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator11setNotationENS_8NotationE',
        newNotation.value,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QDoubleValidator::QDoubleValidator(QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdoublevalidator.html#QDoubleValidator

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDoubleValidator::QDoubleValidator(QObject *parent)
    self._noteCreation(QDoubleValidator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDoubleValidatorC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(float, float, int)
  @overload(float, float, int, QObject)
  @overload(float, float, int, NoneType)
  def __init__(
      self,
      bottom: float,
      top: float,
      decimals: int,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDoubleValidator::QDoubleValidator(double
    bottom, double top, int decimals, QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdoublevalidator.html#QDoubleValidator

    Parameters
    ----------

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    decimals : int
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDoubleValidator::QDoubleValidator(double bottom, double top, int
    #      decimals, QObject *parent)
    self._noteCreation(QDoubleValidator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDoubleValidatorC1EddiP7QObject',
        bottom, top, decimals, self._addressOf(parent, 'QObject'),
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
    Calls Qt's 'void QDoubleValidator::fixup(QString &input) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#fixup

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
    #  void QDoubleValidator::fixup(QString &input) const
    input = Rituals.holdText(input)
    ritual = 'ritual_ZNK16QDoubleValidator5fixupER7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QDoubleValidator5fixupER7QString'
    self.uglySide.call(ritual, input)
    return Rituals.releaseText(input)

  @overload(float)
  def bottomChanged(self, bottom: float) -> None:
    """
    Calls Qt's 'void QDoubleValidator::bottomChanged(double bottom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdoublevalidator.html#bottomChanged

    Parameters
    ----------

    bottom : float
      Passed on as it is.
    """
    #  void QDoubleValidator::bottomChanged(double bottom)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator13bottomChangedEd', bottom,
    )

  @overload(float)
  def topChanged(self, top: float) -> None:
    """
    Calls Qt's 'void QDoubleValidator::topChanged(double top)'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#topChanged

    Parameters
    ----------

    top : float
      Passed on as it is.
    """
    #  void QDoubleValidator::topChanged(double top)
    self.uglySide.call('ritual_ZN16QDoubleValidator10topChangedEd', top)

  @overload(int)
  def decimalsChanged(self, decimals: int) -> None:
    """
    Calls Qt's 'void QDoubleValidator::decimalsChanged(int decimals)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdoublevalidator.html#decimalsChanged

    Parameters
    ----------

    decimals : int
      Passed on as it is.
    """
    #  void QDoubleValidator::decimalsChanged(int decimals)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator15decimalsChangedEi', decimals,
    )

  @overload(Notation)
  def notationChanged(self, notation: Notation) -> None:
    """
    Calls Qt's 'void
    QDoubleValidator::notationChanged(QDoubleValidator::Notation notation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdoublevalidator.html#notationChanged

    Parameters
    ----------

    notation : Notation
      Passed on as its number.
    """
    #  void QDoubleValidator::notationChanged(QDoubleValidator::Notation
    #      notation)
    self.uglySide.call(
        'ritual_ZN16QDoubleValidator15notationChangedENS_8NotationE',
        notation.value,
    )

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QDoubleValidatorPrivate *QDoubleValidator::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdoublevalidator.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QDoubleValidatorPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QDoubleValidatorPrivate *QDoubleValidator::d_func()
    return self.uglySide.call('ritual_ZN16QDoubleValidator6d_funcEv')
