"""
QSvgHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvghandler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgHandler to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QGuiSvg
from . import QtSvg

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QXmlStreamAttributes
  from ..QtCore import QXmlStreamReader
  from ..QtGui import QColor, QPen
  from . import QSvgCssHandler, QSvgDocument, QSvgStyleProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QIODevice = WAIT['QIODevice']
  QSvgStyleProperty = WAIT['QSvgStyleProperty']
  QXmlStreamAttributes = WAIT['QXmlStreamAttributes']
  QXmlStreamReader = WAIT['QXmlStreamReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgHandler: a plain Python object standing in front
  of one C++ QSvgHandler.

  What exists
  -----------

  Every function of Qt's QSvgHandler that has a ritual and that Python can
  call so far, 31 names in all: 'device', 'document', 'takeDocument', 'ok',
  'errorString', 'lineNumber', 'setDefaultCoordinateSystem',
  'defaultCoordinateSystem', 'pushColor', 'pushColorCopy', 'popColor',
  'currentColor', 'pushUnresolvedStyle', 'setCurrentSvgFontFamily',
  'setInStyle', 'inStyle', 'cssHandler', 'setAnimPeriod',
  'animationDuration', 'defaultPen', 'options', 'animatorType',
  'trustedSourceMode', 'startElement', 'endElement', 'characters',
  'processingInstruction', 'init', 'parse', 'resolvePaintServers',
  'resolveNodes'. It can be made from Python, in 3 ways; see '__init__'. The
  data members of Qt's QSvgHandler that Python can read are attributes, 12 in
  all: 'm_toBeResolved', 'm_unresolvedStyles', 'm_paintServer',
  'm_defaultCoords', 'm_animEnd', 'xml', 'm_inStyle', 'm_cssHandler',
  'm_defaultPen', 'm_ownsReader', 'm_options', 'm_animatorType'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgHandler::~QSvgHandler()': the destructor: Python never removes
    a C++ QSvgHandler.
  - Qt's 'writes the data member QSvgPaintServerSharedPtr
    QSvgHandler::m_paintServer': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QSvgHandler is created at the first use, not by
    'QSvgHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgHandler.
  """

  #  The enums Qt writes inside QSvgHandler, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class CurrentNode(CuteNum):
    """
    The enum 'QSvgHandler::CurrentNode' of Qt, with the 4 names Qt gives in
    it.
    """

    Unknown = Kee[int](0)
    Graphics = Kee[int](1)
    Style = Kee[int](2)
    Doc = Kee[int](3)

  #  The classes Qt writes inside QSvgHandler, each a class in here as in
  #  C++.

  class SvgFontData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSvgHandler::SvgFontData: a plain Python object
    standing in front of one C++ QSvgHandler::SvgFontData.

    What exists
    -----------

    Every function of Qt's QSvgHandler::SvgFontData that has a ritual and
    that Python can call so far, 2 names in all: 'isEmpty', 'reset'. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QSvgHandler::SvgFontData that Python can read are attributes, 1 in all:
    'fontFamily'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QSvgHandler::SvgFontData is created at the first use, not by
      'QSvgHandler::SvgFontData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QSvgHandler::SvgFontData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSvgHandler::SvgFontData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSvgHandler::SvgFontData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    fontFamily = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fontFamily.GET
    def _getFontFamily(self) -> str:
      """
      Reads Qt's data member 'QString QSvgHandler::SvgFontData::fontFamily'.
      """
      #  reads the data member QString QSvgHandler::SvgFontData::fontFamily
      return self.uglySide.call(
          'ritual_get_11QSvgHandler11SvgFontData10fontFamily',
      )

    def isEmpty(self) -> bool:
      """
      Calls Qt's 'bool QSvgHandler::SvgFontData::isEmpty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsvghandler-svgfontdata.html#isEmpty
      """
      #  bool QSvgHandler::SvgFontData::isEmpty() const
      return self.uglySide.call(
          'ritual_ZNK11QSvgHandler11SvgFontData7isEmptyEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fontFamily.SET
    def _setFontFamily(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QSvgHandler::SvgFontData::fontFamily'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fontFamily', value, str)
      #  writes the data member QString QSvgHandler::SvgFontData::fontFamily
      self.uglySide.call(
          'ritual_set_11QSvgHandler11SvgFontData10fontFamily', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSvgHandler::SvgFontData::SvgFontData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsvghandler-svgfontdata.html#SvgFontData
      """
      #  QSvgHandler::SvgFontData::SvgFontData()
      self._noteCreation(QSvgHandler.SvgFontData, lambda: Rituals.callFrom(
          'QtSvg', 'ritual_ZN11QSvgHandler11SvgFontDataC1Ev',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def reset(self) -> None:
      """
      Calls Qt's 'void QSvgHandler::SvgFontData::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsvghandler-svgfontdata.html#reset
      """
      #  void QSvgHandler::SvgFontData::reset()
      self.uglySide.call('ritual_ZN11QSvgHandler11SvgFontData5resetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgHandler'

  #  What C++ makes a QSvgHandler of, unasked, where a QSvgHandler is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QSvgHandler is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QIODevice', 'QByteArray', 'QXmlStreamReader',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgHandler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_toBeResolved = Field()
  m_unresolvedStyles = Field()
  m_paintServer = Field()
  m_defaultCoords = Field()
  m_animEnd = Field()
  xml = Field()
  m_inStyle = Field()
  m_cssHandler = Field()
  m_defaultPen = Field()
  m_ownsReader = Field()
  m_options = Field()
  m_animatorType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toBeResolved.GET
  def _getM_toBeResolved(self) -> QList[QSvgNode]:
    """
    Reads Qt's data member 'QList<QSvgNode *> QSvgHandler::m_toBeResolved' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgHandler. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QSvgNode *> QSvgHandler::m_toBeResolved
    address = self.uglySide.call('ritual_get_11QSvgHandler14m_toBeResolved')
    from . import QSvgNode
    return QList[QSvgNode]._cuteInside(address, self)

  @m_unresolvedStyles.GET
  def _getM_unresolvedStyles(self) -> QList[QSvgStyleProperty]:
    """
    Reads Qt's data member 'QList<QSvgStyleProperty *>
    QSvgHandler::m_unresolvedStyles' in place: what it gives stands for the
    member itself, and a change made through it changes this QSvgHandler. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QSvgStyleProperty *>
    #      QSvgHandler::m_unresolvedStyles
    address = self.uglySide.call(
        'ritual_get_11QSvgHandler18m_unresolvedStyles',
    )
    from . import QSvgStyleProperty
    return QList[QSvgStyleProperty]._cuteInside(address, self)

  @m_paintServer.GET
  def _getM_paintServer(self) -> Optional[QSvgPaintServer]:
    """
    Reads Qt's data member 'QSvgPaintServerSharedPtr
    QSvgHandler::m_paintServer'.
    """
    #  reads the data member QSvgPaintServerSharedPtr
    #      QSvgHandler::m_paintServer
    address = self.uglySide.call('ritual_get_11QSvgHandler13m_paintServer')
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteShared(
        address,
        'QtSvg',
        'QSvgHandler__ssp_QSvgPaintServer')

  @m_defaultCoords.GET
  def _getM_defaultCoords(self) -> QGuiSvg.LengthType:
    """
    Reads Qt's data member 'QGuiSvg::LengthType
    QSvgHandler::m_defaultCoords'.
    """
    #  reads the data member QGuiSvg::LengthType QSvgHandler::m_defaultCoords
    return QGuiSvg.LengthType(self.uglySide.call(
        'ritual_get_11QSvgHandler15m_defaultCoords',
    ))

  @m_animEnd.GET
  def _getM_animEnd(self) -> int:
    """
    Reads Qt's data member 'int QSvgHandler::m_animEnd'.
    """
    #  reads the data member int QSvgHandler::m_animEnd
    return self.uglySide.call('ritual_get_11QSvgHandler9m_animEnd')

  @xml.GET
  def _getXml(self) -> Optional[QXmlStreamReader]:
    """
    Reads Qt's data member 'QXmlStreamReader * QSvgHandler::xml'.
    """
    #  reads the data member QXmlStreamReader *const QSvgHandler::xml
    address = self.uglySide.call('ritual_get_11QSvgHandler3xml')
    from ..QtCore import QXmlStreamReader
    return QXmlStreamReader._cuteAt(address)

  @m_inStyle.GET
  def _getM_inStyle(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgHandler::m_inStyle'.
    """
    #  reads the data member bool QSvgHandler::m_inStyle
    return self.uglySide.call('ritual_get_11QSvgHandler9m_inStyle')

  @m_cssHandler.GET
  def _getM_cssHandler(self) -> QSvgCssHandler:
    """
    Reads Qt's data member 'QSvgCssHandler QSvgHandler::m_cssHandler' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgHandler. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSvgCssHandler QSvgHandler::m_cssHandler
    address = self.uglySide.call('ritual_get_11QSvgHandler12m_cssHandler')
    from . import QSvgCssHandler
    return QSvgCssHandler._cuteInside(address, self)

  @m_defaultPen.GET
  def _getM_defaultPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSvgHandler::m_defaultPen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QSvgHandler::m_defaultPen
    address = self.uglySide.call('ritual_get_11QSvgHandler12m_defaultPen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_ownsReader.GET
  def _getM_ownsReader(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgHandler::m_ownsReader'.
    """
    #  reads the data member const bool QSvgHandler::m_ownsReader
    return self.uglySide.call('ritual_get_11QSvgHandler12m_ownsReader')

  @m_options.GET
  def _getM_options(self) -> QtSvg.Options:
    """
    Reads Qt's data member 'QtSvg::Options QSvgHandler::m_options'.
    """
    #  reads the data member const QtSvg::Options QSvgHandler::m_options
    return QtSvg.Options(self.uglySide.call(
        'ritual_get_11QSvgHandler9m_options',
    ))

  @m_animatorType.GET
  def _getM_animatorType(self) -> QtSvg.AnimatorType:
    """
    Reads Qt's data member 'QtSvg::AnimatorType QSvgHandler::m_animatorType'.
    """
    #  reads the data member const QtSvg::AnimatorType
    #      QSvgHandler::m_animatorType
    return QtSvg.AnimatorType(self.uglySide.call(
        'ritual_get_11QSvgHandler14m_animatorType',
    ))

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QSvgHandler::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QSvgHandler::device() const
    address = self.uglySide.call('ritual_ZNK11QSvgHandler6deviceEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def document(self) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'QSvgDocument *QSvgHandler::document() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#document

    Returns
    -------

    Optional[QSvgDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgDocument *QSvgHandler::document() const
    address = self.uglySide.call('ritual_ZNK11QSvgHandler8documentEv')
    from . import QSvgDocument
    return QSvgDocument._cuteAt(address)

  def ok(self) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::ok() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#ok
    """
    #  bool QSvgHandler::ok() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler2okEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QSvgHandler::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgHandler::errorString() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler11errorStringEv')

  def lineNumber(self) -> int:
    """
    Calls Qt's 'int QSvgHandler::lineNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#lineNumber
    """
    #  int QSvgHandler::lineNumber() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler10lineNumberEv')

  def defaultCoordinateSystem(self) -> QGuiSvg.LengthType:
    """
    Calls Qt's 'QGuiSvg::LengthType QSvgHandler::defaultCoordinateSystem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#defaultCoordinateSystem

    Returns
    -------

    QGuiSvg.LengthType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGuiSvg.LengthType(number)' gives.
    """
    #  QGuiSvg::LengthType QSvgHandler::defaultCoordinateSystem() const
    return QGuiSvg.LengthType(self.uglySide.call(
        'ritual_ZNK11QSvgHandler23defaultCoordinateSystemEv',
    ))

  def currentColor(self) -> QColor:
    """
    Calls Qt's 'QColor QSvgHandler::currentColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#currentColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QSvgHandler::currentColor() const
    address = self.uglySide.call('ritual_ZNK11QSvgHandler12currentColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def inStyle(self) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::inStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#inStyle
    """
    #  bool QSvgHandler::inStyle() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler7inStyleEv')

  def animationDuration(self) -> int:
    """
    Calls Qt's 'int QSvgHandler::animationDuration() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#animationDuration
    """
    #  int QSvgHandler::animationDuration() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler17animationDurationEv')

  def defaultPen(self) -> QPen:
    """
    Calls Qt's 'QPen QSvgHandler::defaultPen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#defaultPen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QSvgHandler::defaultPen() const
    address = self.uglySide.call('ritual_ZNK11QSvgHandler10defaultPenEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def options(self) -> QtSvg.Options:
    """
    Calls Qt's 'QtSvg::Options QSvgHandler::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#options

    Returns
    -------

    QtSvg.Options
      The value standing for the combination Qt gave back.
    """
    #  QtSvg::Options QSvgHandler::options() const
    return QtSvg.Options(self.uglySide.call(
        'ritual_ZNK11QSvgHandler7optionsEv',
    ))

  def animatorType(self) -> QtSvg.AnimatorType:
    """
    Calls Qt's 'QtSvg::AnimatorType QSvgHandler::animatorType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#animatorType

    Returns
    -------

    QtSvg.AnimatorType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtSvg.AnimatorType(number)' gives.
    """
    #  QtSvg::AnimatorType QSvgHandler::animatorType() const
    return QtSvg.AnimatorType(self.uglySide.call(
        'ritual_ZNK11QSvgHandler12animatorTypeEv',
    ))

  def trustedSourceMode(self) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::trustedSourceMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#trustedSourceMode
    """
    #  bool QSvgHandler::trustedSourceMode() const
    return self.uglySide.call('ritual_ZNK11QSvgHandler17trustedSourceModeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toBeResolved.SET
  def _setM_toBeResolved(self, value: QList[QSvgNode]) -> None:
    """
    Writes Qt's data member 'QList<QSvgNode *> QSvgHandler::m_toBeResolved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgNode
    if isinstance(value, (list, tuple)):
      value = QList[QSvgNode](value)
    if not isinstance(value, QList[QSvgNode]):
      raise TypeException('m_toBeResolved', value, QList[QSvgNode])
    #  writes the data member QList<QSvgNode *> QSvgHandler::m_toBeResolved
    self.uglySide.call(
        'ritual_set_11QSvgHandler14m_toBeResolved', self._valueOf(value),
    )

  @m_unresolvedStyles.SET
  def _setM_unresolvedStyles(self, value: QList[QSvgStyleProperty]) -> None:
    """
    Writes Qt's data member 'QList<QSvgStyleProperty *>
    QSvgHandler::m_unresolvedStyles'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSvgStyleProperty
    if isinstance(value, (list, tuple)):
      value = QList[QSvgStyleProperty](value)
    if not isinstance(value, QList[QSvgStyleProperty]):
      raise TypeException(
          'm_unresolvedStyles', value, QList[QSvgStyleProperty])
    #  writes the data member QList<QSvgStyleProperty *>
    #      QSvgHandler::m_unresolvedStyles
    self.uglySide.call(
        'ritual_set_11QSvgHandler18m_unresolvedStyles', self._valueOf(value),
    )

  @m_defaultCoords.SET
  def _setM_defaultCoords(self, value: QGuiSvg.LengthType) -> None:
    """
    Writes Qt's data member 'QGuiSvg::LengthType
    QSvgHandler::m_defaultCoords'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGuiSvg.LengthType):
      raise TypeException('m_defaultCoords', value, QGuiSvg.LengthType)
    #  writes the data member QGuiSvg::LengthType
    #      QSvgHandler::m_defaultCoords
    self.uglySide.call(
        'ritual_set_11QSvgHandler15m_defaultCoords', value.value,
    )

  @m_animEnd.SET
  def _setM_animEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgHandler::m_animEnd'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_animEnd', value, int)
    #  writes the data member int QSvgHandler::m_animEnd
    self.uglySide.call('ritual_set_11QSvgHandler9m_animEnd', value)

  @m_inStyle.SET
  def _setM_inStyle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgHandler::m_inStyle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inStyle', value, bool)
    #  writes the data member bool QSvgHandler::m_inStyle
    self.uglySide.call('ritual_set_11QSvgHandler9m_inStyle', value)

  @m_cssHandler.SET
  def _setM_cssHandler(self, value: QSvgCssHandler) -> None:
    """
    Writes Qt's data member 'QSvgCssHandler QSvgHandler::m_cssHandler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgCssHandler
    if not isinstance(value, QSvgCssHandler):
      raise TypeException('m_cssHandler', value, QSvgCssHandler)
    #  writes the data member QSvgCssHandler QSvgHandler::m_cssHandler
    self.uglySide.call(
        'ritual_set_11QSvgHandler12m_cssHandler', self._valueOf(value),
    )

  @m_defaultPen.SET
  def _setM_defaultPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSvgHandler::m_defaultPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_defaultPen', value, QPen)
    #  writes the data member QPen QSvgHandler::m_defaultPen
    self.uglySide.call(
        'ritual_set_11QSvgHandler12m_defaultPen', self._valueOf(value),
    )

  @overload(QGuiSvg.LengthType)
  def setDefaultCoordinateSystem(self, type: QGuiSvg.LengthType) -> None:
    """
    Calls Qt's 'void
    QSvgHandler::setDefaultCoordinateSystem(QGuiSvg::LengthType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#setDefaultCoordinateSystem

    Parameters
    ----------

    type : QGuiSvg.LengthType
      Passed on as its number.
    """
    #  void QSvgHandler::setDefaultCoordinateSystem(QGuiSvg::LengthType type)
    self.uglySide.call(
        'ritual_ZN11QSvgHandler26setDefaultCoordinateSystemEN7QGuiSvg10Leng'
        'thTypeE',
        type.value,
    )

  @overload(str)
  def setCurrentSvgFontFamily(self, family: str) -> None:
    """
    Calls Qt's 'void QSvgHandler::setCurrentSvgFontFamily(QStringView
    family)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#setCurrentSvgFontFamily

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgHandler::setCurrentSvgFontFamily(QStringView family)
    self.uglySide.call(
        'ritual_ZN11QSvgHandler23setCurrentSvgFontFamilyE11QStringView',
        family,
    )

  @overload(bool)
  def setInStyle(self, b: bool) -> None:
    """
    Calls Qt's 'void QSvgHandler::setInStyle(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#setInStyle

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QSvgHandler::setInStyle(bool b)
    self.uglySide.call('ritual_ZN11QSvgHandler10setInStyleEb', b)

  @overload(int, int)
  def setAnimPeriod(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QSvgHandler::setAnimPeriod(int start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#setAnimPeriod

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QSvgHandler::setAnimPeriod(int start, int end)
    self.uglySide.call(
        'ritual_ZN11QSvgHandler13setAnimPeriodEii', start, end,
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

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QtSvg.Options)
  @overload(NoneType, QtSvg.Options)
  @overload(QIODevice, QtSvg.Options, QtSvg.AnimatorType)
  @overload(NoneType, QtSvg.Options, QtSvg.AnimatorType)
  def __init__(
      self,
      device: Optional[QIODevice],
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgHandler::QSvgHandler(QIODevice
    *device, QtSvg::Options options, QtSvg::AnimatorType type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#QSvgHandler

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.
    """
    #  QSvgHandler::QSvgHandler(QIODevice *device, QtSvg::Options options,
    #      QtSvg::AnimatorType type)
    self._noteCreation(QSvgHandler, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN11QSvgHandlerC1EP9QIODevice6QFlagsIN5QtSvg6OptionEENS3_12'
        'AnimatorTypeE',
        self._addressOf(device), options.value, type.value,
    ))

  @overload(QByteArray)
  @overload(QByteArray, QtSvg.Options)
  @overload(QByteArray, QtSvg.Options, QtSvg.AnimatorType)
  def __init__(
      self,
      data: QByteArray,
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgHandler::QSvgHandler(const QByteArray
    &data, QtSvg::Options options, QtSvg::AnimatorType type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#QSvgHandler

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.
    """
    #  QSvgHandler::QSvgHandler(const QByteArray &data, QtSvg::Options
    #      options, QtSvg::AnimatorType type)
    self._noteCreation(QSvgHandler, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN11QSvgHandlerC1ERK10QByteArray6QFlagsIN5QtSvg6OptionEENS4'
        '_12AnimatorTypeE',
        self._valueOf(data), options.value, type.value,
    ))

  @overload(QXmlStreamReader)
  @overload(QXmlStreamReader, QtSvg.Options)
  @overload(QXmlStreamReader, QtSvg.Options, QtSvg.AnimatorType)
  def __init__(
      self,
      data: Optional[QXmlStreamReader],
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgHandler::QSvgHandler(QXmlStreamReader
    *const data, QtSvg::Options options, QtSvg::AnimatorType type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#QSvgHandler

    Parameters
    ----------

    data : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.
    """
    #  QSvgHandler::QSvgHandler(QXmlStreamReader *const data, QtSvg::Options
    #      options, QtSvg::AnimatorType type)
    self._noteCreation(QSvgHandler, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN11QSvgHandlerC1EP16QXmlStreamReader6QFlagsIN5QtSvg6Option'
        'EENS3_12AnimatorTypeE',
        self._addressOf(data), options.value, type.value,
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

  def takeDocument(self) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'std::unique_ptr<QSvgDocument> QSvgHandler::takeDocument()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#takeDocument

    Returns
    -------

    Optional[QSvgDocument]
      The object Qt gave out of its std::unique_ptr<QSvgDocument>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSvgDocument> QSvgHandler::takeDocument()
    address = self.uglySide.call('ritual_ZN11QSvgHandler12takeDocumentEv')
    from . import QSvgDocument
    return QSvgDocument._cuteTaken(address)

  @overload(QColor)
  def pushColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSvgHandler::pushColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#pushColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSvgHandler::pushColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN11QSvgHandler9pushColorERK6QColor', self._valueOf(color),
    )

  def pushColorCopy(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::pushColorCopy()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#pushColorCopy
    """
    #  void QSvgHandler::pushColorCopy()
    self.uglySide.call('ritual_ZN11QSvgHandler13pushColorCopyEv')

  def popColor(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::popColor()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#popColor
    """
    #  void QSvgHandler::popColor()
    self.uglySide.call('ritual_ZN11QSvgHandler8popColorEv')

  @overload(QSvgStyleProperty)
  @overload(NoneType)
  def pushUnresolvedStyle(self, prop: Optional[QSvgStyleProperty]) -> None:
    """
    Calls Qt's 'void QSvgHandler::pushUnresolvedStyle(QSvgStyleProperty
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#pushUnresolvedStyle

    Parameters
    ----------

    prop : Optional[QSvgStyleProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgHandler::pushUnresolvedStyle(QSvgStyleProperty *prop)
    self.uglySide.call(
        'ritual_ZN11QSvgHandler19pushUnresolvedStyleEP17QSvgStyleProperty',
        self._addressOf(prop),
    )

  def cssHandler(self) -> Optional[QSvgCssHandler]:
    """
    Calls Qt's 'QSvgCssHandler &QSvgHandler::cssHandler()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#cssHandler

    Returns
    -------

    Optional[QSvgCssHandler]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSvgCssHandler &QSvgHandler::cssHandler()
    address = self.uglySide.call('ritual_ZN11QSvgHandler10cssHandlerEv')
    from . import QSvgCssHandler
    return QSvgCssHandler._cuteAt(address)

  @overload(str, QXmlStreamAttributes)
  def startElement(
      self,
      localName: str,
      attributes: QXmlStreamAttributes,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::startElement(const QStringView localName,
    const QXmlStreamAttributes &attributes)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#startElement

    Parameters
    ----------

    localName : str
      Passed on as it is: a QString is made of it for the call.

    attributes : QXmlStreamAttributes
      Passed on as a value: Qt reads the C++ QXmlStreamAttributes, which
      stays Python's own.
    """
    #  bool QSvgHandler::startElement(const QStringView localName, const
    #      QXmlStreamAttributes &attributes)
    return self.uglySide.call(
        'ritual_ZN11QSvgHandler12startElementE11QStringViewRK20QXmlStreamAt'
        'tributes',
        localName, self._valueOf(attributes),
    )

  @overload(str)
  def endElement(self, localName: str) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::endElement(const QStringView localName)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#endElement

    Parameters
    ----------

    localName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSvgHandler::endElement(const QStringView localName)
    return self.uglySide.call(
        'ritual_ZN11QSvgHandler10endElementE11QStringView', localName,
    )

  @overload(str)
  def characters(self, str: str) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::characters(const QStringView str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#characters

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSvgHandler::characters(const QStringView str)
    return self.uglySide.call(
        'ritual_ZN11QSvgHandler10charactersE11QStringView', str,
    )

  @overload(str, str)
  def processingInstruction(self, target: str, data: str) -> bool:
    """
    Calls Qt's 'bool QSvgHandler::processingInstruction(const QStringView
    target, const QStringView data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#processingInstruction

    Parameters
    ----------

    target : str
      Passed on as it is: a QString is made of it for the call.

    data : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSvgHandler::processingInstruction(const QStringView target,
    #      const QStringView data)
    return self.uglySide.call(
        'ritual_ZN11QSvgHandler21processingInstructionE11QStringViewS0_',
        target, data,
    )

  def init(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#init
    """
    #  void QSvgHandler::init()
    self.uglySide.call('ritual_ZN11QSvgHandler4initEv')

  def parse(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::parse()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#parse
    """
    #  void QSvgHandler::parse()
    self.uglySide.call('ritual_ZN11QSvgHandler5parseEv')

  def resolvePaintServers(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::resolvePaintServers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvghandler.html#resolvePaintServers
    """
    #  void QSvgHandler::resolvePaintServers()
    self.uglySide.call('ritual_ZN11QSvgHandler19resolvePaintServersEv')

  def resolveNodes(self) -> None:
    """
    Calls Qt's 'void QSvgHandler::resolveNodes()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvghandler.html#resolveNodes
    """
    #  void QSvgHandler::resolveNodes()
    self.uglySide.call('ritual_ZN11QSvgHandler12resolveNodesEv')
