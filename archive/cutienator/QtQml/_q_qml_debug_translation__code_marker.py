"""
QQmlDebugTranslation::CodeMarker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDebugTranslation::CodeMarker to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class CodeMarker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDebugTranslation::CodeMarker: a plain Python
  object standing in front of one C++ QQmlDebugTranslation::CodeMarker.

  C++ hands a QQmlDebugTranslation::CodeMarker around as a copy, so every C++
  QQmlDebugTranslation::CodeMarker behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlDebugTranslation::CodeMarker that has a ritual
  and that Python can call so far, 3 names in all: '__rlshift__', '__lt__',
  '__eq__'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QQmlDebugTranslation::CodeMarker that Python can read are
  attributes, 3 in all: 'url', 'line', 'column'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &stream, CodeMarker
    &codeMarker)': an operator between other classes, written inside this
    one.
  - Qt's 'QQmlDebugTranslation::CodeMarker::~CodeMarker()': the destructor:
    Python removes its C++ QQmlDebugTranslation::CodeMarker by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QQmlDebugTranslation::CodeMarker is created at the first use, not
    by 'QQmlDebugTranslation::CodeMarker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDebugTranslation::CodeMarker back gives a copy
    the ritual made for Python, in a new cute
    QQmlDebugTranslation::CodeMarker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDebugTranslation::CodeMarker'

  #  Qt's '~QQmlDebugTranslation::CodeMarker()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlDebugTranslation::CodeMarker behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlDebugTranslation10CodeMarkerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDebugTranslation::CodeMarker, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  url = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlDebugTranslation::CodeMarker::url' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlDebugTranslation::CodeMarker. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QQmlDebugTranslation::CodeMarker::url
    address = self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10CodeMarker3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QQmlDebugTranslation::CodeMarker::line'.
    """
    #  reads the data member int QQmlDebugTranslation::CodeMarker::line
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10CodeMarker4line',
    )

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QQmlDebugTranslation::CodeMarker::column'.
    """
    #  reads the data member int QQmlDebugTranslation::CodeMarker::column
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10CodeMarker6column',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlDebugTranslation::CodeMarker::url'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQmlDebugTranslation::CodeMarker::url
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10CodeMarker3url',
        self._valueOf(value),
    )

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDebugTranslation::CodeMarker::line'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QQmlDebugTranslation::CodeMarker::line
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10CodeMarker4line', value,
    )

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDebugTranslation::CodeMarker::column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QQmlDebugTranslation::CodeMarker::column
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10CodeMarker6column', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CodeMarker:
    """
    Gives a new QQmlDebugTranslation::CodeMarker made by Qt's copy
    constructor: a C++ QQmlDebugTranslation::CodeMarker of its own, which
    Python owns, holding what this one holds.
    """
    return CodeMarker(self)

  def __deepcopy__(self, memo: dict) -> CodeMarker:
    """As '__copy__': C++ copies a QQmlDebugTranslation::CodeMarker whole."""
    return CodeMarker(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const CodeMarker
    &codeMarker)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-codemarker.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &stream, const CodeMarker
    #      &codeMarker)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_10CodeMarkerE',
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
  def __lt__(self, second: CodeMarker) -> bool:
    """
    Calls Qt's 'bool operator<(const CodeMarker &first, const CodeMarker
    &second)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-codemarker.html#operator<

    Parameters
    ----------

    second : CodeMarker
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::CodeMarker, which stays Python's own.
    """
    #  bool operator<(const CodeMarker &first, const CodeMarker &second)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslationltERKNS_10CodeMarkerES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(second),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, second: CodeMarker) -> bool:
    """
    Calls Qt's 'bool operator==(const CodeMarker &first, const CodeMarker
    &second)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-codemarker.html#operator==

    Parameters
    ----------

    second : CodeMarker
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::CodeMarker, which stays Python's own.
    """
    #  bool operator==(const CodeMarker &first, const CodeMarker &second)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslationeqERKNS_10CodeMarkerES2_',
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
    'QQmlDebugTranslation::CodeMarker::CodeMarker()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-codemarker.html#CodeMarker
    """
    #  QQmlDebugTranslation::CodeMarker::CodeMarker()
    self._noteCreation(CodeMarker, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation10CodeMarkerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CodeMarker) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::CodeMarker::CodeMarker(const
    QQmlDebugTranslation::CodeMarker &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-codemarker.html#CodeMarker

    Parameters
    ----------

    other : CodeMarker
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::CodeMarker, which stays Python's own.
    """
    #  QQmlDebugTranslation::CodeMarker::CodeMarker(const
    #      QQmlDebugTranslation::CodeMarker &other)
    self._noteCreation(CodeMarker, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation10CodeMarkerC1ERKS0_',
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
