"""
QQmlSA::FixSuggestionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::FixSuggestionPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlJSFixSuggestion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSFixSuggestion = WAIT['QQmlJSFixSuggestion']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FixSuggestionPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::FixSuggestionPrivate: a plain Python object
  standing in front of one C++ QQmlSA::FixSuggestionPrivate.

  C++ hands a QQmlSA::FixSuggestionPrivate around as a copy, so every C++
  QQmlSA::FixSuggestionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::FixSuggestionPrivate that has a ritual and
  that Python can call so far, 11 names in all: 'q_func', 'location',
  'description', 'addDocumentEdit', 'documentEdits', 'setFileName',
  'fileName', 'setAutoApplicable', 'isAutoApplicable', 'fixSuggestion',
  'createQQmlSAFixSuggestion'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QQmlSA::FixSuggestionPrivate that
  Python can read are attributes, 2 in all: 'm_fixSuggestion', 'q_ptr'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const FixSuggestion *QQmlSA::FixSuggestionPrivate::q_func() const':
    takes in Python what 'FixSuggestion
    *QQmlSA::FixSuggestionPrivate::q_func()' takes.
  - Qt's 'QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion
    *a0, FixSuggestionPrivate &&a1)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QQmlSA::FixSuggestionPrivate::~FixSuggestionPrivate()': the
    destructor: Python removes its C++ QQmlSA::FixSuggestionPrivate by it,
    and has no other use for it.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 leans on 'QQmlSA.

  What to expect
  --------------

  - The C++ QQmlSA::FixSuggestionPrivate is created at the first use, not by
    'QQmlSA::FixSuggestionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::FixSuggestionPrivate back gives a copy the
    ritual made for Python, in a new cute QQmlSA::FixSuggestionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QQmlSA.FixSuggestion'])
  def fixSuggestion(
      saFixSuggestion: QQmlSA.FixSuggestion,
  ) -> Optional[QQmlJSFixSuggestion]:
    """
    Calls Qt's 'QQmlJSFixSuggestion
    &QQmlSA::FixSuggestionPrivate::fixSuggestion(QQmlSA::FixSuggestion &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#fixSuggestion

    Parameters
    ----------

    saFixSuggestion : QQmlSA.FixSuggestion
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QQmlJSFixSuggestion]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlJSFixSuggestion
    #      &QQmlSA::FixSuggestionPrivate::fixSuggestion(QQmlSA::FixSuggestion
    #      &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA20FixSuggestionPrivate13fixSuggestionERNS_13FixSug'
        'gestionE',
        CuteMixin._addressOf(saFixSuggestion),
    )
    from . import QQmlJSFixSuggestion
    return QQmlJSFixSuggestion._cuteAt(address)

  @staticmethod
  @overload(QQmlJSFixSuggestion)
  def createQQmlSAFixSuggestion(
      jsFix: QQmlJSFixSuggestion,
  ) -> QQmlSA.FixSuggestion:
    """
    Calls Qt's 'FixSuggestion
    QQmlSA::FixSuggestionPrivate::createQQmlSAFixSuggestion(const
    QQmlJSFixSuggestion &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html

    Parameters
    ----------

    jsFix : QQmlJSFixSuggestion
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own.

    Returns
    -------

    QQmlSA.FixSuggestion
      A new cute QQmlSA::FixSuggestion around the copy Qt gave back. Python
      owns it.
    """
    #  FixSuggestion
    #      QQmlSA::FixSuggestionPrivate::createQQmlSAFixSuggestion(const
    #      QQmlJSFixSuggestion &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA20FixSuggestionPrivate25createQQmlSAFixSuggestionE'
        'RK19QQmlJSFixSuggestion',
        CuteMixin._valueOf(jsFix),
    )
    return QQmlSA.FixSuggestion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::FixSuggestionPrivate'

  #  Qt's '~QQmlSA::FixSuggestionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlSA::FixSuggestionPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA20FixSuggestionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::FixSuggestionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fixSuggestion = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fixSuggestion.GET
  def _getM_fixSuggestion(self) -> QQmlJSFixSuggestion:
    """
    Reads Qt's data member 'QQmlJSFixSuggestion
    QQmlSA::FixSuggestionPrivate::m_fixSuggestion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlSA::FixSuggestionPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQmlJSFixSuggestion
    #      QQmlSA::FixSuggestionPrivate::m_fixSuggestion
    address = self.uglySide.call(
        'ritual_get_6QQmlSA20FixSuggestionPrivate15m_fixSuggestion',
    )
    from . import QQmlJSFixSuggestion
    return QQmlJSFixSuggestion._cuteInside(address, self)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QQmlSA.FixSuggestion]:
    """
    Reads Qt's data member 'QQmlSA::FixSuggestion *
    QQmlSA::FixSuggestionPrivate::q_ptr'.
    """
    #  reads the data member QQmlSA::FixSuggestion *
    #      QQmlSA::FixSuggestionPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_6QQmlSA20FixSuggestionPrivate5q_ptr',
    )
    return QQmlSA.FixSuggestion._cuteAt(address)

  def location(self) -> QQmlSA.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlSA::FixSuggestionPrivate::location()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#location

    Returns
    -------

    QQmlSA.SourceLocation
      A new cute QQmlSA::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlSA::FixSuggestionPrivate::location() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA20FixSuggestionPrivate8locationEv',
    )
    return QQmlSA.SourceLocation._cuteOwning(address)

  def description(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::FixSuggestionPrivate::description() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#description

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::FixSuggestionPrivate::description() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA20FixSuggestionPrivate11descriptionEv',
    )

  def documentEdits(self) -> QList[QQmlSA.DocumentEdit]:
    """
    Calls Qt's 'QList<DocumentEdit>
    QQmlSA::FixSuggestionPrivate::documentEdits() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#documentEdits

    Returns
    -------

    QList[QQmlSA.DocumentEdit]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DocumentEdit> QQmlSA::FixSuggestionPrivate::documentEdits()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA20FixSuggestionPrivate13documentEditsEv',
    )
    return QList[QQmlSA.DocumentEdit]._cuteOwning(address)

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::FixSuggestionPrivate::fileName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::FixSuggestionPrivate::fileName() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA20FixSuggestionPrivate8fileNameEv',
    )

  def isAutoApplicable(self) -> bool:
    """
    Calls Qt's 'bool QQmlSA::FixSuggestionPrivate::isAutoApplicable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#isAutoApplicable
    """
    #  bool QQmlSA::FixSuggestionPrivate::isAutoApplicable() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA20FixSuggestionPrivate16isAutoApplicableEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fixSuggestion.SET
  def _setM_fixSuggestion(self, value: QQmlJSFixSuggestion) -> None:
    """
    Writes Qt's data member 'QQmlJSFixSuggestion
    QQmlSA::FixSuggestionPrivate::m_fixSuggestion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlJSFixSuggestion
    if not isinstance(value, QQmlJSFixSuggestion):
      raise TypeException('m_fixSuggestion', value, QQmlJSFixSuggestion)
    #  writes the data member QQmlJSFixSuggestion
    #      QQmlSA::FixSuggestionPrivate::m_fixSuggestion
    self.uglySide.call(
        'ritual_set_6QQmlSA20FixSuggestionPrivate15m_fixSuggestion',
        self._valueOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QQmlSA.FixSuggestion) -> None:
    """
    Writes Qt's data member 'QQmlSA::FixSuggestion *
    QQmlSA::FixSuggestionPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlSA.FixSuggestion, NoneType)):
      raise TypeException('q_ptr', value, QQmlSA.FixSuggestion, NoneType)
    #  writes the data member QQmlSA::FixSuggestion *
    #      QQmlSA::FixSuggestionPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_6QQmlSA20FixSuggestionPrivate5q_ptr',
        self._addressOf(value),
    )

  @overload(str)
  def setFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QQmlSA::FixSuggestionPrivate::setFileName(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlSA::FixSuggestionPrivate::setFileName(const QString &a0)
    self.uglySide.call(
        'ritual_ZN6QQmlSA20FixSuggestionPrivate11setFileNameERK7QString',
        fileName,
    )

  @overload()
  @overload(bool)
  def setAutoApplicable(self, autoApplicable: bool = True) -> None:
    """
    Calls Qt's 'void QQmlSA::FixSuggestionPrivate::setAutoApplicable(bool
    autoApplicable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#setAutoApplicable

    Parameters
    ----------

    autoApplicable : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlSA::FixSuggestionPrivate::setAutoApplicable(bool
    #      autoApplicable)
    self.uglySide.call(
        'ritual_ZN6QQmlSA20FixSuggestionPrivate17setAutoApplicableEb',
        autoApplicable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FixSuggestionPrivate:
    """
    Gives a new QQmlSA::FixSuggestionPrivate made by Qt's copy constructor: a
    C++ QQmlSA::FixSuggestionPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return FixSuggestionPrivate(self)

  def __deepcopy__(self, memo: dict) -> FixSuggestionPrivate:
    """As '__copy__': C++ copies a QQmlSA::FixSuggestionPrivate whole."""
    return FixSuggestionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QQmlSA.FixSuggestion'])
  @overload(NoneType)
  def __init__(self, iface: Optional[QQmlSA.FixSuggestion]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html

    Parameters
    ----------

    iface : Optional[QQmlSA.FixSuggestion]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0)
    self._noteCreation(FixSuggestionPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA20FixSuggestionPrivateC1EPNS_13FixSuggestionE',
        self._addressOf(iface),
    ))

  @overload(WAIT['QQmlSA.FixSuggestion'], str, WAIT['QQmlSA.SourceLocation'])
  @overload(NoneType, str, WAIT['QQmlSA.SourceLocation'])
  @overload(
      WAIT['QQmlSA.FixSuggestion'], str, WAIT['QQmlSA.SourceLocation'],
      QList[WAIT['QQmlSA.DocumentEdit']],
  )
  @overload(
      NoneType, str, WAIT['QQmlSA.SourceLocation'],
      QList[WAIT['QQmlSA.DocumentEdit']],
  )
  def __init__(
      self,
      iface: Optional[QQmlSA.FixSuggestion],
      description: str,
      location: QQmlSA.SourceLocation,
      documentEdits: Optional[QList[QQmlSA.DocumentEdit]] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0,
    const QString &description, const SourceLocation &location, const
    QList<DocumentEdit> &documentEdits)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html

    Parameters
    ----------

    iface : Optional[QQmlSA.FixSuggestion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    description : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlSA.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlSA::SourceLocation, which
      stays Python's own.

    documentEdits : Optional[QList[QQmlSA.DocumentEdit]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QQmlSA.DocumentEdit]()' is then passed on.
    """
    #  QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0,
    #      const QString &description, const SourceLocation &location, const
    #      QList<DocumentEdit> &documentEdits)
    if documentEdits is None:
      documentEdits = QList[QQmlSA.DocumentEdit]()
    self._noteCreation(FixSuggestionPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA20FixSuggestionPrivateC1EPNS_13FixSuggestionERK7QS'
        'tringRKNS_14SourceLocationERK5QListINS_12DocumentEditEE',
        self._addressOf(iface), description, self._valueOf(location),
        self._valueOf(documentEdits),
    ))

  @overload(WAIT['QQmlSA.FixSuggestion'], THIS)
  @overload(NoneType, THIS)
  def __init__(
      self,
      iface: Optional[QQmlSA.FixSuggestion],
      other: FixSuggestionPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0,
    const FixSuggestionPrivate &a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html

    Parameters
    ----------

    iface : Optional[QQmlSA.FixSuggestion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    other : FixSuggestionPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::FixSuggestionPrivate,
      which stays Python's own.
    """
    #  QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(FixSuggestion *a0,
    #      const FixSuggestionPrivate &a1)
    self._noteCreation(FixSuggestionPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA20FixSuggestionPrivateC1EPNS_13FixSuggestionERKS0_',
        self._addressOf(iface), self._valueOf(other),
    ))

  @overload(THIS)
  def __init__(self, other: FixSuggestionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(const
    QQmlSA::FixSuggestionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html

    Parameters
    ----------

    other : FixSuggestionPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::FixSuggestionPrivate,
      which stays Python's own.
    """
    #  QQmlSA::FixSuggestionPrivate::FixSuggestionPrivate(const
    #      QQmlSA::FixSuggestionPrivate &other)
    self._noteCreation(FixSuggestionPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA20FixSuggestionPrivateC1ERKS0_',
        self._valueOf(other),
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

  def q_func(self) -> Optional[QQmlSA.FixSuggestion]:
    """
    Calls Qt's 'FixSuggestion *QQmlSA::FixSuggestionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#q_func

    Returns
    -------

    Optional[QQmlSA.FixSuggestion]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FixSuggestion *QQmlSA::FixSuggestionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA20FixSuggestionPrivate6q_funcEv',
    )
    return QQmlSA.FixSuggestion._cuteAt(address)

  @overload(WAIT['QQmlSA.DocumentEdit'])
  def addDocumentEdit(self, editSA: QQmlSA.DocumentEdit) -> None:
    """
    Calls Qt's 'void QQmlSA::FixSuggestionPrivate::addDocumentEdit(const
    DocumentEdit &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-fixsuggestionprivate.html#addDocumentEdit

    Parameters
    ----------

    editSA : QQmlSA.DocumentEdit
      Passed on as a value: Qt reads the C++ QQmlSA::DocumentEdit, which
      stays Python's own.
    """
    #  void QQmlSA::FixSuggestionPrivate::addDocumentEdit(const DocumentEdit
    #      &a0)
    self.uglySide.call(
        'ritual_ZN6QQmlSA20FixSuggestionPrivate15addDocumentEditERKNS_12Doc'
        'umentEditE',
        self._valueOf(editSA),
    )
