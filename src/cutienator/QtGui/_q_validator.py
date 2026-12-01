"""
QValidator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QLocale, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLocale = WAIT['QLocale']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QValidator(QObject):
  """
  The cute side of Qt's QValidator: a plain Python object standing in front
  of one C++ QValidator.

  It is built on the cute 'QObject', as Qt's QValidator is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QValidator that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'tr', 'setLocale', 'locale',
  'validate', 'fixup', 'changed', 'd_func'. None can be made from Python: one
  comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QValidator::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QValidator::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QValidator::~QValidator()': the destructor: Python never removes a
    C++ QValidator.
  - Qt's 'const QValidatorPrivate *QValidator::d_func() const': takes in
    Python what 'QValidatorPrivate *QValidator::d_func()' takes.

  What has no ritual
  ------------------

  7 of the 19 functions Qt declares: 3 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QValidator is created at the first use, not by 'QValidator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QValidator.
  - Qt tells when it has removed the C++ QValidator. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QValidator that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QValidator, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QValidator::State' of Qt, with the 3 names Qt gives in it.
    """

    Invalid = Kee[int](0)
    Intermediate = Kee[int](1)
    Acceptable = Kee[int](2)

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
    Calls Qt's 'QString QValidator::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#tr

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
    #  QString QValidator::tr(const char *s, const char *c, int n)
    return Rituals.call(
        'ritual_ZN10QValidator2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QValidator'
  #  The signals Qt declares in QValidator, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('changed',)

  #  A C++ QValidator Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QValidator'

  #  The functions Qt calls itself that QValidator is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'validate': (
          'State QValidator::validate(QString &, int &) const',
      ),
      'fixup': (
          'void QValidator::fixup(QString &) const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QValidator::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QValidator::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QValidator10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QValidator::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QValidator::locale() const
    address = self.uglySide.call('ritual_ZNK10QValidator6localeEv')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  @overload(str, int)
  def validate(self, input: str, pos: int) -> Tuple[State, str, int]:
    """
    Calls Qt's 'State QValidator::validate(QString &a0, int &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#validate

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

    Tuple[State, str, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
      Then what Qt left in 'input' and 'pos'.
    """
    #  State QValidator::validate(QString &a0, int &a1) const
    input = Rituals.holdText(input)
    pos = ctypes.c_int(pos)
    given = QValidator.State(self.uglySide.call(
        'ritual_ZNK10QValidator8validateER7QStringRi',
        input, ctypes.addressof(pos),
    ))
    return given, Rituals.releaseText(input), pos.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QValidator::setLocale(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QValidator::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN10QValidator9setLocaleERK7QLocale', self._valueOf(locale),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QValidator::QValidator(QObject *parent)': the class is abstract,
      so C++ cannot make one, and the C++ class of ours does not fill in
      every function it leaves open.
    - Qt's 'QValidator::QValidator(QObjectPrivate &d, QObject *parent)': the
      class is abstract, so C++ cannot make one, and the C++ class of ours
      does not fill in every function it leaves open.
    - Qt's 'QValidator::QValidator(QValidatorPrivate &d, QObject *parent)':
      the class is abstract, so C++ cannot make one, and the C++ class of
      ours does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QValidator.__init__' has no cute function yet. Qt's "
        "'QValidator::QValidator(QObject *parent)': the class is abstract, "
        "so C++ cannot make one, and the C++ class of ours does not fill in "
        "every function it leaves open. Qt's "
        "'QValidator::QValidator(QObjectPrivate &d, QObject *parent)': the "
        "class is abstract, so C++ cannot make one, and the C++ class of "
        "ours does not fill in every function it leaves open. Qt's "
        "'QValidator::QValidator(QValidatorPrivate &d, QObject *parent)': "
        "the class is abstract, so C++ cannot make one, and the C++ class "
        "of ours does not fill in every function it leaves open.")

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
  def fixup(self, a0: str) -> str:
    """
    Calls Qt's 'void QValidator::fixup(QString &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#fixup

    Parameters
    ----------

    a0 : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    str
      What Qt left in 'a0', in that order.
    """
    #  void QValidator::fixup(QString &a0) const
    a0 = Rituals.holdText(a0)
    self.uglySide.call('ritual_ZNK10QValidator5fixupER7QString', a0)
    return Rituals.releaseText(a0)

  def changed(self) -> None:
    """
    Calls Qt's 'void QValidator::changed()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#changed
    """
    #  void QValidator::changed()
    self.uglySide.call('ritual_ZN10QValidator7changedEv')

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QValidatorPrivate *QValidator::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QValidatorPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QValidatorPrivate *QValidator::d_func()
    return self.uglySide.call('ritual_ZN10QValidator6d_funcEv')
