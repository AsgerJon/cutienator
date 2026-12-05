"""
QQmlDebugTranslation::TranslationIssue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDebugTranslation::TranslationIssue to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class TranslationIssue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDebugTranslation::TranslationIssue: a plain
  Python object standing in front of one C++
  QQmlDebugTranslation::TranslationIssue.

  C++ hands a QQmlDebugTranslation::TranslationIssue around as a copy, so
  every C++ QQmlDebugTranslation::TranslationIssue behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlDebugTranslation::TranslationIssue that has a
  ritual and that Python can call so far, 3 names in all: '__rlshift__',
  '__eq__', 'toDebugString'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlDebugTranslation::TranslationIssue
  that Python can read are attributes, 3 in all: 'language', 'type',
  'codeMarker'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &stream, TranslationIssue
    &issue)': an operator between other classes, written inside this one.
  - Qt's 'QQmlDebugTranslation::TranslationIssue::~TranslationIssue()': the
    destructor: Python removes its C++ QQmlDebugTranslation::TranslationIssue
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlDebugTranslation::TranslationIssue is created at the first
    use, not by 'QQmlDebugTranslation::TranslationIssue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDebugTranslation::TranslationIssue back gives a
    copy the ritual made for Python, in a new cute
    QQmlDebugTranslation::TranslationIssue.
  """

  #  The enums Qt writes inside QQmlDebugTranslation::TranslationIssue, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QQmlDebugTranslation::TranslationIssue::Type' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Missing = Kee[int](0)
    Elided = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDebugTranslation::TranslationIssue'

  #  Qt's '~QQmlDebugTranslation::TranslationIssue()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QQmlDebugTranslation::TranslationIssue behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlDebugTranslation16TranslationIssueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDebugTranslation::TranslationIssue, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  language = Field()
  type = Field()
  codeMarker = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @language.GET
  def _getLanguage(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::TranslationIssue::language'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::TranslationIssue::language
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation16TranslationIssue8language',
    )

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QQmlDebugTranslation::TranslationIssue::Type
    QQmlDebugTranslation::TranslationIssue::type'.
    """
    #  reads the data member Type
    #      QQmlDebugTranslation::TranslationIssue::type
    return TranslationIssue.Type(self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation16TranslationIssue4type',
    ))

  @codeMarker.GET
  def _getCodeMarker(self) -> QQmlDebugTranslation.CodeMarker:
    """
    Reads Qt's data member 'QQmlDebugTranslation::CodeMarker
    QQmlDebugTranslation::TranslationIssue::codeMarker' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlDebugTranslation::TranslationIssue. It keeps this object alive
    while it is held.
    """
    #  reads the data member CodeMarker
    #      QQmlDebugTranslation::TranslationIssue::codeMarker
    address = self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation16TranslationIssue10codeMarker',
    )
    return QQmlDebugTranslation.CodeMarker._cuteInside(address, self)

  def toDebugString(self) -> str:
    """
    Calls Qt's 'QString
    QQmlDebugTranslation::TranslationIssue::toDebugString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-translationissue.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDebugTranslation::TranslationIssue::toDebugString() const
    return self.uglySide.call(
        'ritual_ZNK20QQmlDebugTranslation16TranslationIssue13toDebugStringE'
        'v',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @language.SET
  def _setLanguage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::TranslationIssue::language'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('language', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::TranslationIssue::language
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation16TranslationIssue8language',
        value,
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQmlDebugTranslation::TranslationIssue::Type
    QQmlDebugTranslation::TranslationIssue::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, TranslationIssue.Type):
      raise TypeException('type', value, TranslationIssue.Type)
    #  writes the data member Type
    #      QQmlDebugTranslation::TranslationIssue::type
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation16TranslationIssue4type',
        value.value,
    )

  @codeMarker.SET
  def _setCodeMarker(self, value: QQmlDebugTranslation.CodeMarker) -> None:
    """
    Writes Qt's data member 'QQmlDebugTranslation::CodeMarker
    QQmlDebugTranslation::TranslationIssue::codeMarker'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDebugTranslation.CodeMarker):
      raise TypeException(
          'codeMarker', value, QQmlDebugTranslation.CodeMarker)
    #  writes the data member CodeMarker
    #      QQmlDebugTranslation::TranslationIssue::codeMarker
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation16TranslationIssue10codeMarker',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TranslationIssue:
    """
    Gives a new QQmlDebugTranslation::TranslationIssue made by Qt's copy
    constructor: a C++ QQmlDebugTranslation::TranslationIssue of its own,
    which Python owns, holding what this one holds.
    """
    return TranslationIssue(self)

  def __deepcopy__(self, memo: dict) -> TranslationIssue:
    """As '__copy__': C++ copies a QQmlDebugTranslation::TranslationIssue whole."""
    return TranslationIssue(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const
    TranslationIssue &issue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-translationissue.html

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &stream, const TranslationIssue
    #      &issue)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_16Translation'
        'IssueE',
        CuteMixin._addressOf(stream), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, second: TranslationIssue) -> bool:
    """
    Calls Qt's 'bool operator==(const TranslationIssue &first, const
    TranslationIssue &second)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-translationissue.html

    Parameters
    ----------

    second : TranslationIssue
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::TranslationIssue, which stays Python's own.
    """
    #  bool operator==(const TranslationIssue &first, const TranslationIssue
    #      &second)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDebugTranslationeqERKNS_16TranslationIssueES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(second),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    'QQmlDebugTranslation::TranslationIssue::TranslationIssue()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-translationissue.html
    """
    #  QQmlDebugTranslation::TranslationIssue::TranslationIssue()
    self._noteCreation(TranslationIssue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation16TranslationIssueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TranslationIssue) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::TranslationIssue::TranslationIssue(const
    QQmlDebugTranslation::TranslationIssue &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-translationissue.html

    Parameters
    ----------

    other : TranslationIssue
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::TranslationIssue, which stays Python's own.
    """
    #  QQmlDebugTranslation::TranslationIssue::TranslationIssue(const
    #      QQmlDebugTranslation::TranslationIssue &other)
    self._noteCreation(TranslationIssue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation16TranslationIssueC1ERKS0_',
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
