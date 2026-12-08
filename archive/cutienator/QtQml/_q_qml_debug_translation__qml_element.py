"""
QQmlDebugTranslation::QmlElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDebugTranslation::QmlElement to be private: it declares the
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


class QmlElement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDebugTranslation::QmlElement: a plain Python
  object standing in front of one C++ QQmlDebugTranslation::QmlElement.

  C++ hands a QQmlDebugTranslation::QmlElement around as a copy, so every C++
  QQmlDebugTranslation::QmlElement behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlDebugTranslation::QmlElement that has a ritual
  and that Python can call so far, 1 name in all: '__rlshift__'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlDebugTranslation::QmlElement that Python can read are attributes, 13 in
  all: 'codeMarker', 'propertyName', 'translationId', 'translatedText',
  'fontFamily', 'fontStyleName', 'elementId', 'elementType', 'fontPointSize',
  'stateName', 'fontPixelSize', 'horizontalAlignment', 'verticalAlignment';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &stream, QmlElement
    &qmlElement)': an operator between other classes, written inside this
    one.
  - Qt's 'QQmlDebugTranslation::QmlElement::~QmlElement()': the destructor:
    Python removes its C++ QQmlDebugTranslation::QmlElement by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QQmlDebugTranslation::QmlElement is created at the first use, not
    by 'QQmlDebugTranslation::QmlElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDebugTranslation::QmlElement back gives a copy
    the ritual made for Python, in a new cute
    QQmlDebugTranslation::QmlElement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDebugTranslation::QmlElement'

  #  Qt's '~QQmlDebugTranslation::QmlElement()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlDebugTranslation::QmlElement behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlDebugTranslation10QmlElementD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDebugTranslation::QmlElement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  codeMarker = Field()
  propertyName = Field()
  translationId = Field()
  translatedText = Field()
  fontFamily = Field()
  fontStyleName = Field()
  elementId = Field()
  elementType = Field()
  fontPointSize = Field()
  stateName = Field()
  fontPixelSize = Field()
  horizontalAlignment = Field()
  verticalAlignment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @codeMarker.GET
  def _getCodeMarker(self) -> QQmlDebugTranslation.CodeMarker:
    """
    Reads Qt's data member 'QQmlDebugTranslation::CodeMarker
    QQmlDebugTranslation::QmlElement::codeMarker' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlDebugTranslation::QmlElement. It keeps this object alive while it is
    held.
    """
    #  reads the data member CodeMarker
    #      QQmlDebugTranslation::QmlElement::codeMarker
    address = self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement10codeMarker',
    )
    return QQmlDebugTranslation.CodeMarker._cuteInside(address, self)

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::propertyName'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::propertyName
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement12propertyName',
    )

  @translationId.GET
  def _getTranslationId(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::translationId'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::translationId
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement13translationId',
    )

  @translatedText.GET
  def _getTranslatedText(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::translatedText'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::translatedText
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement14translatedText',
    )

  @fontFamily.GET
  def _getFontFamily(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::fontFamily'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::fontFamily
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement10fontFamily',
    )

  @fontStyleName.GET
  def _getFontStyleName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::fontStyleName'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::fontStyleName
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement13fontStyleName',
    )

  @elementId.GET
  def _getElementId(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::elementId'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::elementId
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement9elementId',
    )

  @elementType.GET
  def _getElementType(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::elementType'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::elementType
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement11elementType',
    )

  @fontPointSize.GET
  def _getFontPointSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQmlDebugTranslation::QmlElement::fontPointSize'.
    """
    #  reads the data member qreal
    #      QQmlDebugTranslation::QmlElement::fontPointSize
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement13fontPointSize',
    )

  @stateName.GET
  def _getStateName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::stateName'.
    """
    #  reads the data member QString
    #      QQmlDebugTranslation::QmlElement::stateName
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement9stateName',
    )

  @fontPixelSize.GET
  def _getFontPixelSize(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlDebugTranslation::QmlElement::fontPixelSize'.
    """
    #  reads the data member int
    #      QQmlDebugTranslation::QmlElement::fontPixelSize
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement13fontPixelSize',
    )

  @horizontalAlignment.GET
  def _getHorizontalAlignment(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlDebugTranslation::QmlElement::horizontalAlignment'.
    """
    #  reads the data member int
    #      QQmlDebugTranslation::QmlElement::horizontalAlignment
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement19horizontalAlignment',
    )

  @verticalAlignment.GET
  def _getVerticalAlignment(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlDebugTranslation::QmlElement::verticalAlignment'.
    """
    #  reads the data member int
    #      QQmlDebugTranslation::QmlElement::verticalAlignment
    return self.uglySide.call(
        'ritual_get_20QQmlDebugTranslation10QmlElement17verticalAlignment',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @codeMarker.SET
  def _setCodeMarker(self, value: QQmlDebugTranslation.CodeMarker) -> None:
    """
    Writes Qt's data member 'QQmlDebugTranslation::CodeMarker
    QQmlDebugTranslation::QmlElement::codeMarker'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDebugTranslation.CodeMarker):
      raise TypeException(
          'codeMarker', value, QQmlDebugTranslation.CodeMarker)
    #  writes the data member CodeMarker
    #      QQmlDebugTranslation::QmlElement::codeMarker
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement10codeMarker',
        self._valueOf(value),
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::propertyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::propertyName
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement12propertyName', value,
    )

  @translationId.SET
  def _setTranslationId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::translationId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('translationId', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::translationId
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement13translationId',
        value,
    )

  @translatedText.SET
  def _setTranslatedText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::translatedText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('translatedText', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::translatedText
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement14translatedText',
        value,
    )

  @fontFamily.SET
  def _setFontFamily(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::fontFamily'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fontFamily', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::fontFamily
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement10fontFamily', value,
    )

  @fontStyleName.SET
  def _setFontStyleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::fontStyleName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fontStyleName', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::fontStyleName
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement13fontStyleName',
        value,
    )

  @elementId.SET
  def _setElementId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::elementId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('elementId', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::elementId
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement9elementId', value,
    )

  @elementType.SET
  def _setElementType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::elementType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('elementType', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::elementType
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement11elementType', value,
    )

  @fontPointSize.SET
  def _setFontPointSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQmlDebugTranslation::QmlElement::fontPointSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fontPointSize', value, int, float)
    #  writes the data member qreal
    #      QQmlDebugTranslation::QmlElement::fontPointSize
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement13fontPointSize',
        value,
    )

  @stateName.SET
  def _setStateName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDebugTranslation::QmlElement::stateName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('stateName', value, str)
    #  writes the data member QString
    #      QQmlDebugTranslation::QmlElement::stateName
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement9stateName', value,
    )

  @fontPixelSize.SET
  def _setFontPixelSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlDebugTranslation::QmlElement::fontPixelSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fontPixelSize', value, int)
    #  writes the data member int
    #      QQmlDebugTranslation::QmlElement::fontPixelSize
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement13fontPixelSize',
        value,
    )

  @horizontalAlignment.SET
  def _setHorizontalAlignment(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlDebugTranslation::QmlElement::horizontalAlignment'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('horizontalAlignment', value, int)
    #  writes the data member int
    #      QQmlDebugTranslation::QmlElement::horizontalAlignment
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement19horizontalAlignment',
        value,
    )

  @verticalAlignment.SET
  def _setVerticalAlignment(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlDebugTranslation::QmlElement::verticalAlignment'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('verticalAlignment', value, int)
    #  writes the data member int
    #      QQmlDebugTranslation::QmlElement::verticalAlignment
    self.uglySide.call(
        'ritual_set_20QQmlDebugTranslation10QmlElement17verticalAlignment',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QmlElement:
    """
    Gives a new QQmlDebugTranslation::QmlElement made by Qt's copy
    constructor: a C++ QQmlDebugTranslation::QmlElement of its own, which
    Python owns, holding what this one holds.
    """
    return QmlElement(self)

  def __deepcopy__(self, memo: dict) -> QmlElement:
    """As '__copy__': C++ copies a QQmlDebugTranslation::QmlElement whole."""
    return QmlElement(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const QmlElement
    &qmlElement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlelement.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &stream, const QmlElement
    #      &qmlElement)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_10QmlElementE',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::QmlElement::QmlElement()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlelement.html#QmlElement
    """
    #  QQmlDebugTranslation::QmlElement::QmlElement()
    self._noteCreation(QmlElement, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation10QmlElementC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QmlElement) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDebugTranslation::QmlElement::QmlElement(const
    QQmlDebugTranslation::QmlElement &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugtranslation-qmlelement.html#QmlElement

    Parameters
    ----------

    other : QmlElement
      Passed on as a value: Qt reads the C++
      QQmlDebugTranslation::QmlElement, which stays Python's own.
    """
    #  QQmlDebugTranslation::QmlElement::QmlElement(const
    #      QQmlDebugTranslation::QmlElement &other)
    self._noteCreation(QmlElement, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlDebugTranslation10QmlElementC1ERKS0_',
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
