"""
QQmlJSFixSuggestion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSFixSuggestion to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQml import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlJSDocumentEdit
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSDocumentEdit = WAIT['QQmlJSDocumentEdit']


class QQmlJSFixSuggestion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSFixSuggestion: a plain Python object standing
  in front of one C++ QQmlJSFixSuggestion.

  C++ hands a QQmlJSFixSuggestion around as a copy, so every C++
  QQmlJSFixSuggestion behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSFixSuggestion that has a ritual and that
  Python can call so far, 11 names in all: 'description', 'location',
  'addDocumentEdit', 'setDocumentEdits', 'documentEdits', 'setFilename',
  'filename', 'setAutoApplicable', 'isAutoApplicable', '__eq__', '__ne__'. It
  can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QQmlJSFixSuggestion that Python can read are attributes, 5 in all:
  'm_description', 'm_filename', 'm_location', 'm_documentEdits',
  'm_autoApplicable'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSFixSuggestion::~QQmlJSFixSuggestion()': the destructor:
    Python removes its C++ QQmlJSFixSuggestion by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlJSFixSuggestion is created at the first use, not by
    'QQmlJSFixSuggestion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSFixSuggestion back gives a copy the ritual made
    for Python, in a new cute QQmlJSFixSuggestion.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSFixSuggestion'

  #  Qt's '~QQmlJSFixSuggestion()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJSFixSuggestion behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQmlJSFixSuggestionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSFixSuggestion, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_description = Field()
  m_filename = Field()
  m_location = Field()
  m_documentEdits = Field()
  m_autoApplicable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_description.GET
  def _getM_description(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSFixSuggestion::m_description'.
    """
    #  reads the data member QString QQmlJSFixSuggestion::m_description
    return self.uglySide.call(
        'ritual_get_19QQmlJSFixSuggestion13m_description',
    )

  @m_filename.GET
  def _getM_filename(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSFixSuggestion::m_filename'.
    """
    #  reads the data member QString QQmlJSFixSuggestion::m_filename
    return self.uglySide.call('ritual_get_19QQmlJSFixSuggestion10m_filename')

  @m_location.GET
  def _getM_location(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSFixSuggestion::m_location' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSFixSuggestion. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSFixSuggestion::m_location
    address = self.uglySide.call(
        'ritual_get_19QQmlJSFixSuggestion10m_location',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_documentEdits.GET
  def _getM_documentEdits(self) -> QList[QQmlJSDocumentEdit]:
    """
    Reads Qt's data member 'QList<QQmlJSDocumentEdit>
    QQmlJSFixSuggestion::m_documentEdits' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJSFixSuggestion. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSDocumentEdit>
    #      QQmlJSFixSuggestion::m_documentEdits
    address = self.uglySide.call(
        'ritual_get_19QQmlJSFixSuggestion15m_documentEdits',
    )
    from . import QQmlJSDocumentEdit
    return QList[QQmlJSDocumentEdit]._cuteInside(address, self)

  @m_autoApplicable.GET
  def _getM_autoApplicable(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSFixSuggestion::m_autoApplicable'.
    """
    #  reads the data member bool QQmlJSFixSuggestion::m_autoApplicable
    return self.uglySide.call(
        'ritual_get_19QQmlJSFixSuggestion16m_autoApplicable',
    )

  def description(self) -> str:
    """
    Calls Qt's 'QString QQmlJSFixSuggestion::description() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#description

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSFixSuggestion::description() const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestion11descriptionEv',
    )

  def location(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation QQmlJSFixSuggestion::location()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#location

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSFixSuggestion::location() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestion8locationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def documentEdits(self) -> QList[QQmlJSDocumentEdit]:
    """
    Calls Qt's 'QList<QQmlJSDocumentEdit>
    QQmlJSFixSuggestion::documentEdits() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#documentEdits

    Returns
    -------

    QList[QQmlJSDocumentEdit]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSDocumentEdit> QQmlJSFixSuggestion::documentEdits() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestion13documentEditsEv',
    )
    from . import QQmlJSDocumentEdit
    return QList[QQmlJSDocumentEdit]._cuteOwning(address)

  def filename(self) -> str:
    """
    Calls Qt's 'QString QQmlJSFixSuggestion::filename() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#filename

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSFixSuggestion::filename() const
    return self.uglySide.call('ritual_ZNK19QQmlJSFixSuggestion8filenameEv')

  def isAutoApplicable(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSFixSuggestion::isAutoApplicable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#isAutoApplicable
    """
    #  bool QQmlJSFixSuggestion::isAutoApplicable() const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestion16isAutoApplicableEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_description.SET
  def _setM_description(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSFixSuggestion::m_description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_description', value, str)
    #  writes the data member QString QQmlJSFixSuggestion::m_description
    self.uglySide.call(
        'ritual_set_19QQmlJSFixSuggestion13m_description', value,
    )

  @m_filename.SET
  def _setM_filename(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSFixSuggestion::m_filename'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filename', value, str)
    #  writes the data member QString QQmlJSFixSuggestion::m_filename
    self.uglySide.call('ritual_set_19QQmlJSFixSuggestion10m_filename', value)

  @m_location.SET
  def _setM_location(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSFixSuggestion::m_location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_location', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSFixSuggestion::m_location
    self.uglySide.call(
        'ritual_set_19QQmlJSFixSuggestion10m_location', self._valueOf(value),
    )

  @m_documentEdits.SET
  def _setM_documentEdits(self, value: QList[QQmlJSDocumentEdit]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSDocumentEdit>
    QQmlJSFixSuggestion::m_documentEdits'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlJSDocumentEdit
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSDocumentEdit](value)
    if not isinstance(value, QList[QQmlJSDocumentEdit]):
      raise TypeException(
          'm_documentEdits', value, QList[QQmlJSDocumentEdit])
    #  writes the data member QList<QQmlJSDocumentEdit>
    #      QQmlJSFixSuggestion::m_documentEdits
    self.uglySide.call(
        'ritual_set_19QQmlJSFixSuggestion15m_documentEdits',
        self._valueOf(value),
    )

  @m_autoApplicable.SET
  def _setM_autoApplicable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSFixSuggestion::m_autoApplicable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoApplicable', value, bool)
    #  writes the data member bool QQmlJSFixSuggestion::m_autoApplicable
    self.uglySide.call(
        'ritual_set_19QQmlJSFixSuggestion16m_autoApplicable', value,
    )

  @overload(QList[QQmlJSDocumentEdit])
  def setDocumentEdits(
      self,
      documentEdits: QList[QQmlJSDocumentEdit],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSFixSuggestion::setDocumentEdits(const
    QList<QQmlJSDocumentEdit> &documentEdits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#setDocumentEdits

    Parameters
    ----------

    documentEdits : QList[QQmlJSDocumentEdit]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSFixSuggestion::setDocumentEdits(const
    #      QList<QQmlJSDocumentEdit> &documentEdits)
    self.uglySide.call(
        'ritual_ZN19QQmlJSFixSuggestion16setDocumentEditsERK5QListI18QQmlJS'
        'DocumentEditE',
        self._valueOf(documentEdits),
    )

  @overload(str)
  def setFilename(self, filename: str) -> None:
    """
    Calls Qt's 'void QQmlJSFixSuggestion::setFilename(const QString
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#setFilename

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSFixSuggestion::setFilename(const QString &filename)
    self.uglySide.call(
        'ritual_ZN19QQmlJSFixSuggestion11setFilenameERK7QString', filename,
    )

  @overload()
  @overload(bool)
  def setAutoApplicable(self, autoApply: bool = True) -> None:
    """
    Calls Qt's 'void QQmlJSFixSuggestion::setAutoApplicable(bool autoApply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#setAutoApplicable

    Parameters
    ----------

    autoApply : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlJSFixSuggestion::setAutoApplicable(bool autoApply)
    self.uglySide.call(
        'ritual_ZN19QQmlJSFixSuggestion17setAutoApplicableEb', autoApply,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSFixSuggestion:
    """
    Gives a new QQmlJSFixSuggestion made by Qt's copy constructor: a C++
    QQmlJSFixSuggestion of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSFixSuggestion(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSFixSuggestion:
    """As '__copy__': C++ copies a QQmlJSFixSuggestion whole."""
    return QQmlJSFixSuggestion(self)

  @overload(THIS)
  def __eq__(self, other: QQmlJSFixSuggestion) -> bool:
    """
    Calls Qt's 'bool QQmlJSFixSuggestion::operator==(const
    QQmlJSFixSuggestion &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#operator==

    Parameters
    ----------

    other : QQmlJSFixSuggestion
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own.
    """
    #  bool QQmlJSFixSuggestion::operator==(const QQmlJSFixSuggestion &a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestioneqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QQmlJSFixSuggestion) -> bool:
    """
    Calls Qt's 'bool QQmlJSFixSuggestion::operator!=(const
    QQmlJSFixSuggestion &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#operator!=

    Parameters
    ----------

    other : QQmlJSFixSuggestion
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own.
    """
    #  bool QQmlJSFixSuggestion::operator!=(const QQmlJSFixSuggestion &a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSFixSuggestionneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSFixSuggestion::QQmlJSFixSuggestion()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#QQmlJSFixSuggestion
    """
    #  QQmlJSFixSuggestion::QQmlJSFixSuggestion()
    self._noteCreation(QQmlJSFixSuggestion, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN19QQmlJSFixSuggestionC1Ev',
    ))

  @overload(str, WAIT['QQmlJS.SourceLocation'], QQmlJSDocumentEdit)
  def __init__(
      self,
      description: str,
      location: QQmlJS.SourceLocation,
      a2: QQmlJSDocumentEdit,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
    const QQmlJS::SourceLocation &location, const QQmlJSDocumentEdit &a2)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#QQmlJSFixSuggestion

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    a2 : QQmlJSDocumentEdit
      Passed on as a value: Qt reads the C++ QQmlJSDocumentEdit, which stays
      Python's own.
    """
    #  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
    #      const QQmlJS::SourceLocation &location, const QQmlJSDocumentEdit
    #      &a2)
    self._noteCreation(QQmlJSFixSuggestion, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN19QQmlJSFixSuggestionC1ERK7QStringRKN6QQmlJS14SourceLocat'
        'ionERK18QQmlJSDocumentEdit',
        description, self._valueOf(location), self._valueOf(a2),
    ))

  @overload(str, WAIT['QQmlJS.SourceLocation'])
  @overload(str, WAIT['QQmlJS.SourceLocation'], QList[QQmlJSDocumentEdit])
  def __init__(
      self,
      description: str,
      location: QQmlJS.SourceLocation,
      a2: Optional[QList[QQmlJSDocumentEdit]] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
    const QQmlJS::SourceLocation &location, const QList<QQmlJSDocumentEdit>
    &a2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#QQmlJSFixSuggestion

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    a2 : Optional[QList[QQmlJSDocumentEdit]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QQmlJSDocumentEdit]()' is then passed on.
    """
    #  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
    #      const QQmlJS::SourceLocation &location, const
    #      QList<QQmlJSDocumentEdit> &a2)
    if a2 is None:
      from . import QQmlJSDocumentEdit
      a2 = QList[QQmlJSDocumentEdit]()
    self._noteCreation(QQmlJSFixSuggestion, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN19QQmlJSFixSuggestionC1ERK7QStringRKN6QQmlJS14SourceLocat'
        'ionERK5QListI18QQmlJSDocumentEditE',
        description, self._valueOf(location), self._valueOf(a2),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSFixSuggestion) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QQmlJSFixSuggestion
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#QQmlJSFixSuggestion

    Parameters
    ----------

    other : QQmlJSFixSuggestion
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own.
    """
    #  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QQmlJSFixSuggestion
    #      &other)
    self._noteCreation(QQmlJSFixSuggestion, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN19QQmlJSFixSuggestionC1ERKS_',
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

  @overload(QQmlJSDocumentEdit)
  def addDocumentEdit(self, documentEdit: QQmlJSDocumentEdit) -> None:
    """
    Calls Qt's 'void QQmlJSFixSuggestion::addDocumentEdit(const
    QQmlJSDocumentEdit &documentEdit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsfixsuggestion.html#addDocumentEdit

    Parameters
    ----------

    documentEdit : QQmlJSDocumentEdit
      Passed on as a value: Qt reads the C++ QQmlJSDocumentEdit, which stays
      Python's own.
    """
    #  void QQmlJSFixSuggestion::addDocumentEdit(const QQmlJSDocumentEdit
    #      &documentEdit)
    self.uglySide.call(
        'ritual_ZN19QQmlJSFixSuggestion15addDocumentEditERK18QQmlJSDocument'
        'Edit',
        self._valueOf(documentEdit),
    )
