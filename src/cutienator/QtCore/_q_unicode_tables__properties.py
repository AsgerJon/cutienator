"""
QUnicodeTables::Properties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qunicodetables_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUnicodeTables::Properties to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Properties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUnicodeTables::Properties: a plain Python object
  standing in front of one C++ QUnicodeTables::Properties.

  C++ hands a QUnicodeTables::Properties around as a copy, so every C++
  QUnicodeTables::Properties behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QUnicodeTables::Properties yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QUnicodeTables::Properties that Python can read are attributes, 18 in all:
  'category', 'direction', 'emojiFlags', 'combiningClass', 'joining',
  'digitValue', 'mirrorDiff', 'unicodeVersion', 'eastAsianWidth',
  'nfQuickCheck', 'caseIndex', 'graphemeBreakClass', 'wordBreakClass',
  'lineBreakClass', 'sentenceBreakClass', 'idnaStatus', 'script', 'reserved';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUnicodeTables::Properties::~Properties()': the destructor: Python
    removes its C++ QUnicodeTables::Properties by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QUnicodeTables::Properties is created at the first use, not by
    'QUnicodeTables::Properties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUnicodeTables::Properties back gives a copy the
    ritual made for Python, in a new cute QUnicodeTables::Properties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUnicodeTables::Properties'

  #  Qt's '~QUnicodeTables::Properties()'. Naming it makes this a value
  #  class: Python owns every C++ QUnicodeTables::Properties behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN14QUnicodeTables10PropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUnicodeTables::Properties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  category = Field()
  direction = Field()
  emojiFlags = Field()
  combiningClass = Field()
  joining = Field()
  digitValue = Field()
  mirrorDiff = Field()
  unicodeVersion = Field()
  eastAsianWidth = Field()
  nfQuickCheck = Field()
  caseIndex = Field()
  graphemeBreakClass = Field()
  wordBreakClass = Field()
  lineBreakClass = Field()
  sentenceBreakClass = Field()
  idnaStatus = Field()
  script = Field()
  reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @category.GET
  def _getCategory(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::category'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::category
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties8category',
    )

  @direction.GET
  def _getDirection(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::direction'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::direction
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties9direction',
    )

  @emojiFlags.GET
  def _getEmojiFlags(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::emojiFlags'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::emojiFlags
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties10emojiFlags',
    )

  @combiningClass.GET
  def _getCombiningClass(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::combiningClass'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::combiningClass
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties14combiningClass',
    )

  @joining.GET
  def _getJoining(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::joining'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::joining
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties7joining',
    )

  @digitValue.GET
  def _getDigitValue(self) -> int:
    """
    Reads Qt's data member 'short QUnicodeTables::Properties::digitValue'.
    """
    #  reads the data member short QUnicodeTables::Properties::digitValue
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties10digitValue',
    )

  @mirrorDiff.GET
  def _getMirrorDiff(self) -> int:
    """
    Reads Qt's data member 'short QUnicodeTables::Properties::mirrorDiff'.
    """
    #  reads the data member short QUnicodeTables::Properties::mirrorDiff
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties10mirrorDiff',
    )

  @unicodeVersion.GET
  def _getUnicodeVersion(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::unicodeVersion'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::unicodeVersion
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties14unicodeVersion',
    )

  @eastAsianWidth.GET
  def _getEastAsianWidth(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::eastAsianWidth'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::eastAsianWidth
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties14eastAsianWidth',
    )

  @nfQuickCheck.GET
  def _getNfQuickCheck(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::nfQuickCheck'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::nfQuickCheck
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties12nfQuickCheck',
    )

  @caseIndex.GET
  def _getCaseIndex(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::caseIndex'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::caseIndex
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties9caseIndex',
    )

  @graphemeBreakClass.GET
  def _getGraphemeBreakClass(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::graphemeBreakClass'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::graphemeBreakClass
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties18graphemeBreakClass',
    )

  @wordBreakClass.GET
  def _getWordBreakClass(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::wordBreakClass'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::wordBreakClass
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties14wordBreakClass',
    )

  @lineBreakClass.GET
  def _getLineBreakClass(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::lineBreakClass'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::lineBreakClass
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties14lineBreakClass',
    )

  @sentenceBreakClass.GET
  def _getSentenceBreakClass(self) -> int:
    """
    Reads Qt's data member 'ushort
    QUnicodeTables::Properties::sentenceBreakClass'.
    """
    #  reads the data member ushort
    #      QUnicodeTables::Properties::sentenceBreakClass
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties18sentenceBreakClass',
    )

  @idnaStatus.GET
  def _getIdnaStatus(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::idnaStatus'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::idnaStatus
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties10idnaStatus',
    )

  @script.GET
  def _getScript(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::script'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::script
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties6script',
    )

  @reserved.GET
  def _getReserved(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::Properties::reserved'.
    """
    #  reads the data member ushort QUnicodeTables::Properties::reserved
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables10Properties8reserved',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @category.SET
  def _setCategory(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::category'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('category', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::category
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties8category', value,
    )

  @direction.SET
  def _setDirection(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::direction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('direction', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::direction
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties9direction', value,
    )

  @emojiFlags.SET
  def _setEmojiFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::emojiFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('emojiFlags', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::emojiFlags
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties10emojiFlags', value,
    )

  @combiningClass.SET
  def _setCombiningClass(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::combiningClass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('combiningClass', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::combiningClass
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties14combiningClass', value,
    )

  @joining.SET
  def _setJoining(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::joining'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('joining', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::joining
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties7joining', value,
    )

  @digitValue.SET
  def _setDigitValue(self, value: int) -> None:
    """
    Writes Qt's data member 'short QUnicodeTables::Properties::digitValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('digitValue', value, int)
    #  writes the data member short QUnicodeTables::Properties::digitValue
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties10digitValue', value,
    )

  @mirrorDiff.SET
  def _setMirrorDiff(self, value: int) -> None:
    """
    Writes Qt's data member 'short QUnicodeTables::Properties::mirrorDiff'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mirrorDiff', value, int)
    #  writes the data member short QUnicodeTables::Properties::mirrorDiff
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties10mirrorDiff', value,
    )

  @unicodeVersion.SET
  def _setUnicodeVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::unicodeVersion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unicodeVersion', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::unicodeVersion
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties14unicodeVersion', value,
    )

  @eastAsianWidth.SET
  def _setEastAsianWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::eastAsianWidth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eastAsianWidth', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::eastAsianWidth
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties14eastAsianWidth', value,
    )

  @nfQuickCheck.SET
  def _setNfQuickCheck(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::nfQuickCheck'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nfQuickCheck', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::nfQuickCheck
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties12nfQuickCheck', value,
    )

  @caseIndex.SET
  def _setCaseIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::caseIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('caseIndex', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::caseIndex
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties9caseIndex', value,
    )

  @graphemeBreakClass.SET
  def _setGraphemeBreakClass(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::graphemeBreakClass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('graphemeBreakClass', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::graphemeBreakClass
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties18graphemeBreakClass', value,
    )

  @wordBreakClass.SET
  def _setWordBreakClass(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::wordBreakClass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wordBreakClass', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::wordBreakClass
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties14wordBreakClass', value,
    )

  @lineBreakClass.SET
  def _setLineBreakClass(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::lineBreakClass'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineBreakClass', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::lineBreakClass
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties14lineBreakClass', value,
    )

  @sentenceBreakClass.SET
  def _setSentenceBreakClass(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QUnicodeTables::Properties::sentenceBreakClass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sentenceBreakClass', value, int)
    #  writes the data member ushort
    #      QUnicodeTables::Properties::sentenceBreakClass
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties18sentenceBreakClass', value,
    )

  @idnaStatus.SET
  def _setIdnaStatus(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::idnaStatus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idnaStatus', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::idnaStatus
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties10idnaStatus', value,
    )

  @script.SET
  def _setScript(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::script'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('script', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::script
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties6script', value,
    )

  @reserved.SET
  def _setReserved(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::Properties::reserved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reserved', value, int)
    #  writes the data member ushort QUnicodeTables::Properties::reserved
    self.uglySide.call(
        'ritual_set_14QUnicodeTables10Properties8reserved', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Properties:
    """
    Gives a new QUnicodeTables::Properties made by Qt's copy constructor: a
    C++ QUnicodeTables::Properties of its own, which Python owns, holding
    what this one holds.
    """
    return Properties(self)

  def __deepcopy__(self, memo: dict) -> Properties:
    """As '__copy__': C++ copies a QUnicodeTables::Properties whole."""
    return Properties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QUnicodeTables::Properties::Properties()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetables-properties.html#Properties
    """
    #  QUnicodeTables::Properties::Properties()
    self._noteCreation(Properties, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QUnicodeTables10PropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Properties) -> None:
    """
    Notes what was given, for Qt's
    'QUnicodeTables::Properties::Properties(const QUnicodeTables::Properties
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetables-properties.html#Properties

    Parameters
    ----------

    other : Properties
      Passed on as a value: Qt reads the C++ QUnicodeTables::Properties,
      which stays Python's own.
    """
    #  QUnicodeTables::Properties::Properties(const
    #      QUnicodeTables::Properties &other)
    self._noteCreation(Properties, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QUnicodeTables10PropertiesC1ERKS0_',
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
