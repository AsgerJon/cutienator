"""
QValidator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost, save
#  'validate', '__init__', written by hand on 2026-12-02 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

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
  call so far, 7 names in all: 'metaObject', 'tr', 'setLocale', 'locale',
  'validate', 'fixup', 'changed'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QValidator::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QValidator::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QValidator::~QValidator()': the destructor: Python never removes a
    C++ QValidator.
  - Qt's 'QValidator::QValidator(QValidatorPrivate &d, QObject *parent)':
    names 'QValidatorPrivate', which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 not a gap; 2 forbidden.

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
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN10QValidator2trEPKcS1_i',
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

  #  A C++ QValidator Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QValidator'

  #  The functions Qt calls itself that QValidator is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'validate': (
          ('_ZNK10QValidator8validateER7QStringRi',
           ('int', 'enum', 'QtGui:QValidator.State'),
           (
               ('address', 'text reference', ''),
               ('address', 'number reference', 'int'),
           )),
      ),
      'fixup': (
          ('_ZNK10QValidator5fixupER7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text reference', ''),
           )),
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
  @AbstractCute
  def validate(self, input: str, pos: int) -> Tuple[State, str, int]:
    """
    Qt's 'State QValidator::validate(QString &input, int &pos) const', an
    abstract method: every class built on QValidator writes it, and only an
    object of such a class is made, as worktoy's '@abstract' and 'ABCMeta'
    hold it. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#validate

    Qt calls it with the text being typed and the place of the cursor in
    it, and Qt may be handed both changed: it gives back the state and then
    the text and the place as they are to be, as
    '(QValidator.State.Acceptable, input, pos)'.

    Parameters
    ----------

    input : str
      The text.

    pos : int
      The place of the cursor in it.

    Returns
    -------

    Tuple[State, str, int]
      The state of the text, the text and the place of the cursor.
    """
    #  Written by hand on 2026-12-13 (the ledger's P64 and P79): the call
    #  to Qt, for a validator Qt made of a class of its own, as the one of
    #  a QSpinBox, in the shape ClassGenerator writes for QIntValidator.
    #  State QValidator::validate(QString &input, int &pos) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QValidator has no 'validate' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QValidator::QValidator(QObject
    *parent)', which is called at the first use. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#QValidator

    QValidator has an abstract method, 'validate', so worktoy refuses
    'QValidator(...)' itself with 'MissingImplementation': only an object
    of a class built on it that writes 'validate' is made, and the C++
    object of a Cute++ class calls that 'validate'.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QValidator::QValidator(QObject *parent)
    self._noteCreation(QValidator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QValidatorC1EP7QObject',
        self._addressOf(parent, 'QObject')))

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
    ritual = 'ritual_ZNK10QValidator5fixupER7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QValidator5fixupER7QString'
    self.uglySide.call(ritual, a0)
    return Rituals.releaseText(a0)

  def changed(self) -> None:
    """
    Calls Qt's 'void QValidator::changed()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalidator.html#changed
    """
    #  void QValidator::changed()
    self.uglySide.call('ritual_ZN10QValidator7changedEv')
