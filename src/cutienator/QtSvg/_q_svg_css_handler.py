"""
QSvgCssHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcsshandler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgCssHandler to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QCss
from . import QSvgCssValues

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QXmlStreamAttributes
  from . import QSvgCssAnimation, QSvgCssEasing, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSvgNode = WAIT['QSvgNode']
  QXmlStreamAttributes = WAIT['QXmlStreamAttributes']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgCssHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgCssHandler: a plain Python object standing in
  front of one C++ QSvgCssHandler.

  C++ hands a QSvgCssHandler around as a copy, so every C++ QSvgCssHandler
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgCssHandler that has a ritual and that Python can
  call so far, 8 names in all: 'createAnimation', 'collectAnimations',
  'parseStyleSheet', 'parseDecltoString', 'parseCSStoXMLAttrs',
  'styleLookup', 'createEasingFromKeyword', 'createStepsEasing'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSvgCssHandler that Python can read are attributes, 1 in all: 'm_selector';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCssHandler::~QSvgCssHandler()': the destructor: Python removes
    its C++ QSvgCssHandler by it, and has no other use for it.
  - Qt's 'QSvgCssEasingPtr
    QSvgCssHandler::createEasing(QSvgCssValues::EasingFunction
    easingFunction, const QSvgCssValues::EasingValues &values)': names
    'QSvgCssValues::EasingValues', which has no cute class yet.

  What to expect
  --------------

  - The C++ QSvgCssHandler is created at the first use, not by
    'QSvgCssHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgCssHandler back gives a copy the ritual made for
    Python, in a new cute QSvgCssHandler.
  - Each name of Qt's QSvgCssHandler that has no cute function yet,
    'createEasing', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QCss.Declaration'])
  def parseDecltoString(decl: QCss.Declaration) -> str:
    """
    Calls Qt's 'QString QSvgCssHandler::parseDecltoString(const
    QCss::Declaration &decl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#parseDecltoString

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgCssHandler::parseDecltoString(const QCss::Declaration
    #      &decl)
    return Rituals.callFrom(
        'QtSvg',
        'ritual_ZN14QSvgCssHandler17parseDecltoStringERKN4QCss11Declaration'
        'E',
        CuteMixin._valueOf(decl),
    )

  @staticmethod
  @overload(QSvgCssValues.EasingFunction)
  def createEasingFromKeyword(
      easingFunction: QSvgCssValues.EasingFunction,
  ) -> Optional[QSvgCssEasing]:
    """
    Calls Qt's 'QSvgCssEasingPtr
    QSvgCssHandler::createEasingFromKeyword(QSvgCssValues::EasingFunction
    easingFunction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#createEasingFromKeyword

    Parameters
    ----------

    easingFunction : QSvgCssValues.EasingFunction
      Passed on as its number.

    Returns
    -------

    Optional[QSvgCssEasing]
      The object Qt gave out of its std::unique_ptr<QSvgCssEasing>, which
      Python owns from here on; None when there was none.
    """
    #  QSvgCssEasingPtr
    #      QSvgCssHandler::createEasingFromKeyword(QSvgCssValues::
    #      EasingFunction easingFunction)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN14QSvgCssHandler23createEasingFromKeywordEN13QSvgCssValue'
        's14EasingFunctionE',
        easingFunction.value,
    )
    from . import QSvgCssEasing
    return QSvgCssEasing._cuteTaken(address)

  @staticmethod
  @overload(WAIT['QSvgCssValues.StepValues'])
  def createStepsEasing(
      values: QSvgCssValues.StepValues,
  ) -> Optional[QSvgCssEasing]:
    """
    Calls Qt's 'QSvgCssEasingPtr QSvgCssHandler::createStepsEasing(const
    QSvgCssValues::StepValues &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#createStepsEasing

    Parameters
    ----------

    values : QSvgCssValues.StepValues
      Passed on as a value: Qt reads the C++ QSvgCssValues::StepValues, which
      stays Python's own.

    Returns
    -------

    Optional[QSvgCssEasing]
      The object Qt gave out of its std::unique_ptr<QSvgCssEasing>, which
      Python owns from here on; None when there was none.
    """
    #  QSvgCssEasingPtr QSvgCssHandler::createStepsEasing(const
    #      QSvgCssValues::StepValues &values)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN14QSvgCssHandler17createStepsEasingERKN13QSvgCssValues10S'
        'tepValuesE',
        CuteMixin._valueOf(values),
    )
    from . import QSvgCssEasing
    return QSvgCssEasing._cuteTaken(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgCssHandler'

  #  Qt's '~QSvgCssHandler()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgCssHandler behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSvgCssHandlerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCssHandler, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selector = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selector.GET
  def _getM_selector(self) -> Optional[QSvgStyleSelector]:
    """
    Reads Qt's data member 'QSvgStyleSelector * QSvgCssHandler::m_selector'.
    """
    #  reads the data member QSvgStyleSelector * QSvgCssHandler::m_selector
    address = self.uglySide.call('ritual_get_14QSvgCssHandler10m_selector')
    from . import QSvgStyleSelector
    return QSvgStyleSelector._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selector.SET
  def _setM_selector(self, value: QSvgStyleSelector) -> None:
    """
    Writes Qt's data member 'QSvgStyleSelector * QSvgCssHandler::m_selector'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgStyleSelector
    if not isinstance(value, (QSvgStyleSelector, NoneType)):
      raise TypeException('m_selector', value, QSvgStyleSelector, NoneType)
    #  writes the data member QSvgStyleSelector * QSvgCssHandler::m_selector
    self.uglySide.call(
        'ritual_set_14QSvgCssHandler10m_selector', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgCssHandler:
    """
    Gives a new QSvgCssHandler made by Qt's copy constructor: a C++
    QSvgCssHandler of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgCssHandler(self)

  def __deepcopy__(self, memo: dict) -> QSvgCssHandler:
    """As '__copy__': C++ copies a QSvgCssHandler whole."""
    return QSvgCssHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgCssHandler::QSvgCssHandler()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcsshandler.html#QSvgCssHandler
    """
    #  QSvgCssHandler::QSvgCssHandler()
    self._noteCreation(QSvgCssHandler, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN14QSvgCssHandlerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgCssHandler) -> None:
    """
    Notes what was given, for Qt's 'QSvgCssHandler::QSvgCssHandler(const
    QSvgCssHandler &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcsshandler.html#QSvgCssHandler

    Parameters
    ----------

    other : QSvgCssHandler
      Passed on as a value: Qt reads the C++ QSvgCssHandler, which stays
      Python's own.
    """
    #  QSvgCssHandler::QSvgCssHandler(const QSvgCssHandler &other)
    self._noteCreation(QSvgCssHandler, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN14QSvgCssHandlerC1ERKS_', self._valueOf(other),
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
  def createAnimation(self, name: str) -> Optional[QSvgCssAnimation]:
    """
    Calls Qt's 'QSvgCssAnimation *QSvgCssHandler::createAnimation(QStringView
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#createAnimation

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSvgCssAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgCssAnimation *QSvgCssHandler::createAnimation(QStringView name)
    address = self.uglySide.call(
        'ritual_ZN14QSvgCssHandler15createAnimationE11QStringView', name,
    )
    from . import QSvgCssAnimation
    return QSvgCssAnimation._cuteAt(address)

  @overload(WAIT['QCss.StyleSheet'])
  def collectAnimations(self, sheet: QCss.StyleSheet) -> None:
    """
    Calls Qt's 'void QSvgCssHandler::collectAnimations(const QCss::StyleSheet
    &sheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#collectAnimations

    Parameters
    ----------

    sheet : QCss.StyleSheet
      Passed on as a value: Qt reads the C++ QCss::StyleSheet, which stays
      Python's own.
    """
    #  void QSvgCssHandler::collectAnimations(const QCss::StyleSheet &sheet)
    self.uglySide.call(
        'ritual_ZN14QSvgCssHandler17collectAnimationsERKN4QCss10StyleSheetE',
        self._valueOf(sheet),
    )

  @overload(str)
  def parseStyleSheet(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgCssHandler::parseStyleSheet(const QStringView str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#parseStyleSheet

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgCssHandler::parseStyleSheet(const QStringView str)
    self.uglySide.call(
        'ritual_ZN14QSvgCssHandler15parseStyleSheetE11QStringView', str,
    )

  @overload(QList[WAIT['QCss.Declaration']], QXmlStreamAttributes)
  def parseCSStoXMLAttrs(
      self,
      declarations: QList[QCss.Declaration],
      attributes: QXmlStreamAttributes,
  ) -> None:
    """
    Calls Qt's 'void QSvgCssHandler::parseCSStoXMLAttrs(const
    QList<QCss::Declaration> &declarations, QXmlStreamAttributes &attributes)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#parseCSStoXMLAttrs

    Parameters
    ----------

    declarations : QList[QCss.Declaration]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    attributes : QXmlStreamAttributes
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgCssHandler::parseCSStoXMLAttrs(const QList<QCss::Declaration>
    #      &declarations, QXmlStreamAttributes &attributes) const
    self.uglySide.call(
        'ritual_ZNK14QSvgCssHandler18parseCSStoXMLAttrsERK5QListIN4QCss11De'
        'clarationEER20QXmlStreamAttributes',
        self._valueOf(declarations), self._addressOf(attributes),
    )

  @overload(str, QXmlStreamAttributes)
  def parseCSStoXMLAttrs(
      self,
      css: str,
      attributes: QXmlStreamAttributes,
  ) -> None:
    """
    Calls Qt's 'void QSvgCssHandler::parseCSStoXMLAttrs(const QString &css,
    QXmlStreamAttributes &attributes) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsshandler.html#parseCSStoXMLAttrs

    Parameters
    ----------

    css : str
      Passed on as it is: a QString is made of it for the call.

    attributes : QXmlStreamAttributes
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgCssHandler::parseCSStoXMLAttrs(const QString &css,
    #      QXmlStreamAttributes &attributes) const
    self.uglySide.call(
        'ritual_ZNK14QSvgCssHandler18parseCSStoXMLAttrsERK7QStringR20QXmlSt'
        'reamAttributes',
        css, self._addressOf(attributes),
    )

  @overload(QSvgNode, QXmlStreamAttributes)
  @overload(NoneType, QXmlStreamAttributes)
  def styleLookup(
      self,
      node: Optional[QSvgNode],
      attributes: QXmlStreamAttributes,
  ) -> None:
    """
    Calls Qt's 'void QSvgCssHandler::styleLookup(QSvgNode *node,
    QXmlStreamAttributes &attributes) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcsshandler.html#styleLookup

    Parameters
    ----------

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    attributes : QXmlStreamAttributes
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgCssHandler::styleLookup(QSvgNode *node, QXmlStreamAttributes
    #      &attributes) const
    self.uglySide.call(
        'ritual_ZNK14QSvgCssHandler11styleLookupEP8QSvgNodeR20QXmlStreamAtt'
        'ributes',
        self._addressOf(node), self._addressOf(attributes),
    )

  @staticmethod
  def createEasing(*__, **_) -> Never:
    """
    Qt's 'QSvgCssEasingPtr
    QSvgCssHandler::createEasing(QSvgCssValues::EasingFunction
    easingFunction, const QSvgCssValues::EasingValues &values)': names
    'QSvgCssValues::EasingValues', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSvgCssHandler.createEasing' has no cute function yet. Qt's "
        "'QSvgCssEasingPtr "
        "QSvgCssHandler::createEasing(QSvgCssValues::EasingFunction "
        "easingFunction, const QSvgCssValues::EasingValues &values)': names "
        "'QSvgCssValues::EasingValues', which has no cute class yet.")
