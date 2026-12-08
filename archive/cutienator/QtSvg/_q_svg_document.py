"""
QSvgDocument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgdocument_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgDocument to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QtSvg, QSvgNode, QSvgStructureNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QIODevice, QRectF, QSize, QXmlStreamReader
  from ..QtGui import QPainter, QTransform
  from . import QSvgAbstractAnimator, QSvgExtraStates, QSvgFont
  from . import QSvgPaintServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgFont = WAIT['QSvgFont']
  QSvgPaintServer = WAIT['QSvgPaintServer']
  QXmlStreamReader = WAIT['QXmlStreamReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgDocument(QSvgStructureNode):
  """
  The cute side of Qt's QSvgDocument: a plain Python object standing in front
  of one C++ QSvgDocument.

  It is built on the cute 'QSvgStructureNode', as Qt's QSvgDocument is built
  on Qt's QSvgStructureNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgDocument that has a ritual and that Python can
  call so far, 37 names in all: 'load', 'isLikelySvg', 'type', 'size',
  'setWidth', 'setHeight', 'width', 'height', 'widthPercent',
  'heightPercent', 'preserveAspectRatio', 'setPreserveAspectRatio',
  'viewBox', 'setViewBox', 'isCalculatingImplicitViewBox', 'options',
  'drawCommand', 'draw', 'transformForElement', 'boundsOnElement',
  'elementExists', 'addSvgFont', 'svgFont', 'addNamedNode', 'namedNode',
  'addPaintServer', 'paintServer', 'restartAnimation', 'currentElapsed',
  'animated', 'setAnimated', 'animationDuration', 'currentFrame',
  'setCurrentFrame', 'setFramesPerSecond', 'animator', 'mapSourceToTarget'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QSvgDocument that Python can read are attributes, 13 in all: 'm_size',
  'm_widthPercent', 'm_heightPercent', 'm_calculatingImplicitViewBox',
  'm_implicitViewBox', 'm_viewBox', 'm_preserveAspectRatio', 'm_namedNodes',
  'm_animated', 'm_fps', 'm_states', 'm_options', 'm_animator'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgDocument::~QSvgDocument()': the destructor: Python never
    removes a C++ QSvgDocument.
  - Qt's 'writes the data member QSharedPointer<QSvgAbstractAnimator>
    QSvgDocument::m_animator': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QSvgDocument is created at the first use, not by
    'QSvgDocument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgDocument.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(str, QtSvg.Options)
  @overload(str, QtSvg.Options, QtSvg.AnimatorType)
  def load(
      file: str,
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'std::unique_ptr<QSvgDocument> QSvgDocument::load(const
    QString &file, QtSvg::Options options, QtSvg::AnimatorType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#load

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.

    Returns
    -------

    Optional[QSvgDocument]
      The object Qt gave out of its std::unique_ptr<QSvgDocument>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSvgDocument> QSvgDocument::load(const QString &file,
    #      QtSvg::Options options, QtSvg::AnimatorType type)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN12QSvgDocument4loadERK7QString6QFlagsIN5QtSvg6OptionEENS4'
        '_12AnimatorTypeE',
        file, options.value, type.value,
    )
    return QSvgDocument._cuteTaken(address)

  @staticmethod
  @overload(QByteArray)
  @overload(QByteArray, QtSvg.Options)
  @overload(QByteArray, QtSvg.Options, QtSvg.AnimatorType)
  def load(
      contents: QByteArray,
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'std::unique_ptr<QSvgDocument> QSvgDocument::load(const
    QByteArray &contents, QtSvg::Options options, QtSvg::AnimatorType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#load

    Parameters
    ----------

    contents : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.

    Returns
    -------

    Optional[QSvgDocument]
      The object Qt gave out of its std::unique_ptr<QSvgDocument>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSvgDocument> QSvgDocument::load(const QByteArray
    #      &contents, QtSvg::Options options, QtSvg::AnimatorType type)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN12QSvgDocument4loadERK10QByteArray6QFlagsIN5QtSvg6OptionE'
        'ENS4_12AnimatorTypeE',
        CuteMixin._valueOf(contents), options.value, type.value,
    )
    return QSvgDocument._cuteTaken(address)

  @staticmethod
  @overload(QXmlStreamReader)
  @overload(NoneType)
  @overload(QXmlStreamReader, QtSvg.Options)
  @overload(NoneType, QtSvg.Options)
  @overload(QXmlStreamReader, QtSvg.Options, QtSvg.AnimatorType)
  @overload(NoneType, QtSvg.Options, QtSvg.AnimatorType)
  def load(
      contents: Optional[QXmlStreamReader],
      options: QtSvg.Options = QtSvg.Options(),
      type: QtSvg.AnimatorType = QtSvg.AnimatorType.Automatic,
  ) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'std::unique_ptr<QSvgDocument>
    QSvgDocument::load(QXmlStreamReader *contents, QtSvg::Options options,
    QtSvg::AnimatorType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#load

    Parameters
    ----------

    contents : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QtSvg.Options
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.Options().

    type : QtSvg.AnimatorType
      Passed on as its number. May be left out, as in Qt: it is then
      QtSvg.AnimatorType.Automatic.

    Returns
    -------

    Optional[QSvgDocument]
      The object Qt gave out of its std::unique_ptr<QSvgDocument>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSvgDocument> QSvgDocument::load(QXmlStreamReader
    #      *contents, QtSvg::Options options, QtSvg::AnimatorType type)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN12QSvgDocument4loadEP16QXmlStreamReader6QFlagsIN5QtSvg6Op'
        'tionEENS3_12AnimatorTypeE',
        CuteMixin._addressOf(contents), options.value, type.value,
    )
    return QSvgDocument._cuteTaken(address)

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  def isLikelySvg(device: Optional[QIODevice]) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QSvgDocument::isLikelySvg(QIODevice *device, bool
    *isCompressed)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#isLikelySvg

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'isCompressed'.
    """
    #  bool QSvgDocument::isLikelySvg(QIODevice *device, bool *isCompressed)
    isCompressed = ctypes.c_bool()
    given = Rituals.callFrom(
        'QtSvg', 'ritual_ZN12QSvgDocument11isLikelySvgEP9QIODevicePb',
        CuteMixin._addressOf(device), ctypes.addressof(isCompressed),
    )
    return given, isCompressed.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgDocument'

  #  A C++ QSvgDocument Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgDocument'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgDocument, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_size = Field()
  m_widthPercent = Field()
  m_heightPercent = Field()
  m_calculatingImplicitViewBox = Field()
  m_implicitViewBox = Field()
  m_viewBox = Field()
  m_preserveAspectRatio = Field()
  m_namedNodes = Field()
  m_animated = Field()
  m_fps = Field()
  m_states = Field()
  m_options = Field()
  m_animator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSvgDocument::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgDocument. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QSvgDocument::m_size
    address = self.uglySide.call('ritual_get_12QSvgDocument6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_widthPercent.GET
  def _getM_widthPercent(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_widthPercent'.
    """
    #  reads the data member bool QSvgDocument::m_widthPercent
    return self.uglySide.call('ritual_get_12QSvgDocument14m_widthPercent')

  @m_heightPercent.GET
  def _getM_heightPercent(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_heightPercent'.
    """
    #  reads the data member bool QSvgDocument::m_heightPercent
    return self.uglySide.call('ritual_get_12QSvgDocument15m_heightPercent')

  @m_calculatingImplicitViewBox.GET
  def _getM_calculatingImplicitViewBox(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_calculatingImplicitViewBox'.
    """
    #  reads the data member bool QSvgDocument::m_calculatingImplicitViewBox
    return self.uglySide.call(
        'ritual_get_12QSvgDocument28m_calculatingImplicitViewBox',
    )

  @m_implicitViewBox.GET
  def _getM_implicitViewBox(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_implicitViewBox'.
    """
    #  reads the data member bool QSvgDocument::m_implicitViewBox
    return self.uglySide.call('ritual_get_12QSvgDocument17m_implicitViewBox')

  @m_viewBox.GET
  def _getM_viewBox(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgDocument::m_viewBox' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgDocument. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgDocument::m_viewBox
    address = self.uglySide.call('ritual_get_12QSvgDocument9m_viewBox')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_preserveAspectRatio.GET
  def _getM_preserveAspectRatio(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_preserveAspectRatio'.
    """
    #  reads the data member bool QSvgDocument::m_preserveAspectRatio
    return self.uglySide.call(
        'ritual_get_12QSvgDocument21m_preserveAspectRatio',
    )

  @m_namedNodes.GET
  def _getM_namedNodes(self) -> QHash[str, QSvgNode]:
    """
    Reads Qt's data member 'QHash<QString, QSvgNode *>
    QSvgDocument::m_namedNodes' in place: what it gives stands for the member
    itself, and a change made through it changes this QSvgDocument. It keeps
    this object alive while it is held.
    """
    #  reads the data member QHash<QString, QSvgNode *>
    #      QSvgDocument::m_namedNodes
    address = self.uglySide.call('ritual_get_12QSvgDocument12m_namedNodes')
    return QHash[str, QSvgNode]._cuteInside(address, self)

  @m_animated.GET
  def _getM_animated(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgDocument::m_animated'.
    """
    #  reads the data member bool QSvgDocument::m_animated
    return self.uglySide.call('ritual_get_12QSvgDocument10m_animated')

  @m_fps.GET
  def _getM_fps(self) -> int:
    """
    Reads Qt's data member 'int QSvgDocument::m_fps'.
    """
    #  reads the data member int QSvgDocument::m_fps
    return self.uglySide.call('ritual_get_12QSvgDocument5m_fps')

  @m_states.GET
  def _getM_states(self) -> QSvgExtraStates:
    """
    Reads Qt's data member 'QSvgExtraStates QSvgDocument::m_states' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgDocument. It keeps this object alive while it is held.
    """
    #  reads the data member QSvgExtraStates QSvgDocument::m_states
    address = self.uglySide.call('ritual_get_12QSvgDocument8m_states')
    from . import QSvgExtraStates
    return QSvgExtraStates._cuteInside(address, self)

  @m_options.GET
  def _getM_options(self) -> QtSvg.Options:
    """
    Reads Qt's data member 'QtSvg::Options QSvgDocument::m_options'.
    """
    #  reads the data member const QtSvg::Options QSvgDocument::m_options
    return QtSvg.Options(self.uglySide.call(
        'ritual_get_12QSvgDocument9m_options',
    ))

  @m_animator.GET
  def _getM_animator(self) -> Optional[QSvgAbstractAnimator]:
    """
    Reads Qt's data member 'QSharedPointer<QSvgAbstractAnimator>
    QSvgDocument::m_animator'.
    """
    #  reads the data member QSharedPointer<QSvgAbstractAnimator>
    #      QSvgDocument::m_animator
    address = self.uglySide.call('ritual_get_12QSvgDocument10m_animator')
    from . import QSvgAbstractAnimator
    return QSvgAbstractAnimator._cuteShared(
        address,
        'QtSvg',
        'QSvgDocument__qsp_QSvgAbstractAnimator')

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgDocument::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgDocument::type() const
    ritual = 'ritual_ZNK12QSvgDocument4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QSvgDocument4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QSvgDocument::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSvgDocument::size() const
    address = self.uglySide.call('ritual_ZNK12QSvgDocument4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def width(self) -> int:
    """
    Calls Qt's 'int QSvgDocument::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#width
    """
    #  int QSvgDocument::width() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QSvgDocument::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#height
    """
    #  int QSvgDocument::height() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument6heightEv')

  def widthPercent(self) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::widthPercent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#widthPercent
    """
    #  bool QSvgDocument::widthPercent() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument12widthPercentEv')

  def heightPercent(self) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::heightPercent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#heightPercent
    """
    #  bool QSvgDocument::heightPercent() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument13heightPercentEv')

  def preserveAspectRatio(self) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::preserveAspectRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#preserveAspectRatio
    """
    #  bool QSvgDocument::preserveAspectRatio() const
    return self.uglySide.call(
        'ritual_ZNK12QSvgDocument19preserveAspectRatioEv',
    )

  def viewBox(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgDocument::viewBox() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#viewBox

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgDocument::viewBox() const
    address = self.uglySide.call('ritual_ZNK12QSvgDocument7viewBoxEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def isCalculatingImplicitViewBox(self) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::isCalculatingImplicitViewBox() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#isCalculatingImplicitViewBox
    """
    #  bool QSvgDocument::isCalculatingImplicitViewBox() const
    return self.uglySide.call(
        'ritual_ZNK12QSvgDocument28isCalculatingImplicitViewBoxEv',
    )

  def options(self) -> QtSvg.Options:
    """
    Calls Qt's 'QtSvg::Options QSvgDocument::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#options

    Returns
    -------

    QtSvg.Options
      The value standing for the combination Qt gave back.
    """
    #  QtSvg::Options QSvgDocument::options() const
    return QtSvg.Options(self.uglySide.call(
        'ritual_ZNK12QSvgDocument7optionsEv',
    ))

  @overload(str)
  def transformForElement(self, id: str) -> QTransform:
    """
    Calls Qt's 'QTransform QSvgDocument::transformForElement(const QString
    &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#transformForElement

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QSvgDocument::transformForElement(const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgDocument19transformForElementERK7QString', id,
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  @overload(str)
  def boundsOnElement(self, id: str) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgDocument::boundsOnElement(const QString &id)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#boundsOnElement

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgDocument::boundsOnElement(const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgDocument15boundsOnElementERK7QString', id,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(str)
  def elementExists(self, id: str) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::elementExists(const QString &id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#elementExists

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSvgDocument::elementExists(const QString &id) const
    return self.uglySide.call(
        'ritual_ZNK12QSvgDocument13elementExistsERK7QString', id,
    )

  @overload(str)
  def svgFont(self, family: str) -> Optional[QSvgFont]:
    """
    Calls Qt's 'QSvgFont *QSvgDocument::svgFont(const QString &family)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#svgFont

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSvgFont]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgFont *QSvgDocument::svgFont(const QString &family) const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgDocument7svgFontERK7QString', family,
    )
    from . import QSvgFont
    return QSvgFont._cuteAt(address)

  @overload(str)
  def namedNode(self, id: str) -> Optional[QSvgNode]:
    """
    Calls Qt's 'QSvgNode *QSvgDocument::namedNode(const QString &id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#namedNode

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSvgNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgNode *QSvgDocument::namedNode(const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgDocument9namedNodeERK7QString', id,
    )
    return QSvgNode._cuteAt(address)

  @overload(str)
  def paintServer(self, id: str) -> Optional[QSvgPaintServer]:
    """
    Calls Qt's 'QSvgPaintServerSharedPtr
    QSvgDocument::paintServer(QStringView id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#paintServer

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSvgPaintServer]
      The cute object the std::shared_ptr<QSvgPaintServer> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSvgPaintServerSharedPtr QSvgDocument::paintServer(QStringView id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12QSvgDocument11paintServerE11QStringView', id,
    )
    from . import QSvgPaintServer
    return QSvgPaintServer._cuteShared(
        address,
        'QtSvg',
        'QSvgDocument__ssp_QSvgPaintServer')

  def currentElapsed(self) -> int:
    """
    Calls Qt's 'qint64 QSvgDocument::currentElapsed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#currentElapsed
    """
    #  qint64 QSvgDocument::currentElapsed() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument14currentElapsedEv')

  def animated(self) -> bool:
    """
    Calls Qt's 'bool QSvgDocument::animated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#animated
    """
    #  bool QSvgDocument::animated() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument8animatedEv')

  def animationDuration(self) -> int:
    """
    Calls Qt's 'int QSvgDocument::animationDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#animationDuration
    """
    #  int QSvgDocument::animationDuration() const
    return self.uglySide.call(
        'ritual_ZNK12QSvgDocument17animationDurationEv',
    )

  def currentFrame(self) -> int:
    """
    Calls Qt's 'int QSvgDocument::currentFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#currentFrame
    """
    #  int QSvgDocument::currentFrame() const
    return self.uglySide.call('ritual_ZNK12QSvgDocument12currentFrameEv')

  def animator(self) -> Optional[QSvgAbstractAnimator]:
    """
    Calls Qt's 'QSharedPointer<QSvgAbstractAnimator> QSvgDocument::animator()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#animator

    Returns
    -------

    Optional[QSvgAbstractAnimator]
      The cute object the QSharedPointer<QSvgAbstractAnimator> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSvgAbstractAnimator> QSvgDocument::animator() const
    address = self.uglySide.call('ritual_ZNK12QSvgDocument8animatorEv')
    from . import QSvgAbstractAnimator
    return QSvgAbstractAnimator._cuteShared(
        address,
        'QtSvg',
        'QSvgDocument__qsp_QSvgAbstractAnimator')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSvgDocument::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSvgDocument::m_size
    self.uglySide.call(
        'ritual_set_12QSvgDocument6m_size', self._valueOf(value),
    )

  @m_widthPercent.SET
  def _setM_widthPercent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgDocument::m_widthPercent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_widthPercent', value, bool)
    #  writes the data member bool QSvgDocument::m_widthPercent
    self.uglySide.call('ritual_set_12QSvgDocument14m_widthPercent', value)

  @m_heightPercent.SET
  def _setM_heightPercent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgDocument::m_heightPercent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_heightPercent', value, bool)
    #  writes the data member bool QSvgDocument::m_heightPercent
    self.uglySide.call('ritual_set_12QSvgDocument15m_heightPercent', value)

  @m_calculatingImplicitViewBox.SET
  def _setM_calculatingImplicitViewBox(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSvgDocument::m_calculatingImplicitViewBox'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_calculatingImplicitViewBox', value, bool)
    #  writes the data member bool QSvgDocument::m_calculatingImplicitViewBox
    self.uglySide.call(
        'ritual_set_12QSvgDocument28m_calculatingImplicitViewBox', value,
    )

  @m_implicitViewBox.SET
  def _setM_implicitViewBox(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgDocument::m_implicitViewBox'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_implicitViewBox', value, bool)
    #  writes the data member bool QSvgDocument::m_implicitViewBox
    self.uglySide.call('ritual_set_12QSvgDocument17m_implicitViewBox', value)

  @m_viewBox.SET
  def _setM_viewBox(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgDocument::m_viewBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_viewBox', value, QRectF)
    #  writes the data member QRectF QSvgDocument::m_viewBox
    self.uglySide.call(
        'ritual_set_12QSvgDocument9m_viewBox', self._valueOf(value),
    )

  @m_preserveAspectRatio.SET
  def _setM_preserveAspectRatio(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgDocument::m_preserveAspectRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_preserveAspectRatio', value, bool)
    #  writes the data member bool QSvgDocument::m_preserveAspectRatio
    self.uglySide.call(
        'ritual_set_12QSvgDocument21m_preserveAspectRatio', value,
    )

  @m_namedNodes.SET
  def _setM_namedNodes(self, value: QHash[str, QSvgNode]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QSvgNode *>
    QSvgDocument::m_namedNodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[str, QSvgNode](value)
    if not isinstance(value, QHash[str, QSvgNode]):
      raise TypeException('m_namedNodes', value, QHash[str, QSvgNode])
    #  writes the data member QHash<QString, QSvgNode *>
    #      QSvgDocument::m_namedNodes
    self.uglySide.call(
        'ritual_set_12QSvgDocument12m_namedNodes', self._valueOf(value),
    )

  @m_animated.SET
  def _setM_animated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgDocument::m_animated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_animated', value, bool)
    #  writes the data member bool QSvgDocument::m_animated
    self.uglySide.call('ritual_set_12QSvgDocument10m_animated', value)

  @m_fps.SET
  def _setM_fps(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgDocument::m_fps'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fps', value, int)
    #  writes the data member int QSvgDocument::m_fps
    self.uglySide.call('ritual_set_12QSvgDocument5m_fps', value)

  @m_states.SET
  def _setM_states(self, value: QSvgExtraStates) -> None:
    """
    Writes Qt's data member 'QSvgExtraStates QSvgDocument::m_states'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgExtraStates
    if not isinstance(value, QSvgExtraStates):
      raise TypeException('m_states', value, QSvgExtraStates)
    #  writes the data member QSvgExtraStates QSvgDocument::m_states
    self.uglySide.call(
        'ritual_set_12QSvgDocument8m_states', self._valueOf(value),
    )

  @overload(int, bool)
  def setWidth(self, len: int, percent: bool) -> None:
    """
    Calls Qt's 'void QSvgDocument::setWidth(int len, bool percent)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#setWidth

    Parameters
    ----------

    len : int
      Passed on as it is.

    percent : bool
      Passed on as it is.
    """
    #  void QSvgDocument::setWidth(int len, bool percent)
    self.uglySide.call('ritual_ZN12QSvgDocument8setWidthEib', len, percent)

  @overload(int, bool)
  def setHeight(self, len: int, percent: bool) -> None:
    """
    Calls Qt's 'void QSvgDocument::setHeight(int len, bool percent)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#setHeight

    Parameters
    ----------

    len : int
      Passed on as it is.

    percent : bool
      Passed on as it is.
    """
    #  void QSvgDocument::setHeight(int len, bool percent)
    self.uglySide.call('ritual_ZN12QSvgDocument9setHeightEib', len, percent)

  @overload(bool)
  def setPreserveAspectRatio(self, on: bool) -> None:
    """
    Calls Qt's 'void QSvgDocument::setPreserveAspectRatio(bool on)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#setPreserveAspectRatio

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QSvgDocument::setPreserveAspectRatio(bool on)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument22setPreserveAspectRatioEb', on,
    )

  @overload(QRectF)
  def setViewBox(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSvgDocument::setViewBox(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#setViewBox

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSvgDocument::setViewBox(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument10setViewBoxERK6QRectF', self._valueOf(rect),
    )

  @overload(bool)
  def setAnimated(self, a: bool) -> None:
    """
    Calls Qt's 'void QSvgDocument::setAnimated(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#setAnimated

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void QSvgDocument::setAnimated(bool a)
    self.uglySide.call('ritual_ZN12QSvgDocument11setAnimatedEb', a)

  @overload(int)
  def setCurrentFrame(self, frame: int) -> None:
    """
    Calls Qt's 'void QSvgDocument::setCurrentFrame(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#setCurrentFrame

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QSvgDocument::setCurrentFrame(int a0)
    self.uglySide.call('ritual_ZN12QSvgDocument15setCurrentFrameEi', frame)

  @overload(int)
  def setFramesPerSecond(self, num: int) -> None:
    """
    Calls Qt's 'void QSvgDocument::setFramesPerSecond(int num)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#setFramesPerSecond

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QSvgDocument::setFramesPerSecond(int num)
    self.uglySide.call('ritual_ZN12QSvgDocument18setFramesPerSecondEi', num)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QtSvg.Options, QtSvg.AnimatorType)
  def __init__(
      self,
      options: QtSvg.Options,
      type: QtSvg.AnimatorType,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgDocument::QSvgDocument(QtSvg::Options
    options, QtSvg::AnimatorType type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#QSvgDocument

    Parameters
    ----------

    options : QtSvg.Options
      Passed on as its number.

    type : QtSvg.AnimatorType
      Passed on as its number.
    """
    #  QSvgDocument::QSvgDocument(QtSvg::Options options, QtSvg::AnimatorType
    #      type)
    self._noteCreation(QSvgDocument, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN12QSvgDocumentC1E6QFlagsIN5QtSvg6OptionEENS1_12AnimatorTy'
        'peE',
        options.value, type.value,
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def drawCommand(self, a0: Optional[QPainter], a1: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgDocument::drawCommand(QPainter *a0, QSvgExtraStates
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#drawCommand

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgDocument::drawCommand(QPainter *a0, QSvgExtraStates &a1)
    ritual = (
        'ritual_ZN12QSvgDocument11drawCommandEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QSvgDocument11drawCommandEP8QPainterR15QSvgExtraS'
          'tates')
    self.uglySide.call(ritual, self._addressOf(a0), self._addressOf(a1))

  @overload(QPainter)
  @overload(NoneType)
  def draw(self, p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSvgDocument::draw(QPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#draw

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgDocument::draw(QPainter *p)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument4drawEP8QPainter', self._addressOf(p),
    )

  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  def draw(self, p: Optional[QPainter], bounds: QRectF) -> None:
    """
    Calls Qt's 'void QSvgDocument::draw(QPainter *p, const QRectF &bounds)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#draw

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSvgDocument::draw(QPainter *p, const QRectF &bounds)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument4drawEP8QPainterRK6QRectF',
        self._addressOf(p), self._valueOf(bounds),
    )

  @overload(QPainter, str)
  @overload(NoneType, str)
  @overload(QPainter, str, QRectF)
  @overload(NoneType, str, QRectF)
  def draw(
      self,
      p: Optional[QPainter],
      id: str,
      bounds: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QSvgDocument::draw(QPainter *p, const QString &id, const
    QRectF &bounds)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#draw

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : str
      Passed on as it is: a QString is made of it for the call.

    bounds : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QSvgDocument::draw(QPainter *p, const QString &id, const QRectF
    #      &bounds)
    if bounds is None:
      from ..QtCore import QRectF
      bounds = QRectF()
    self.uglySide.call(
        'ritual_ZN12QSvgDocument4drawEP8QPainterRK7QStringRK6QRectF',
        self._addressOf(p), id, self._valueOf(bounds),
    )

  @overload(str, QSvgFont)
  @overload(str, NoneType)
  def addSvgFont(self, name: str, font: Optional[QSvgFont]) -> None:
    """
    Calls Qt's 'void QSvgDocument::addSvgFont(const QString &name,
    QSvgFontPtr font)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#addSvgFont

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    font : Optional[QSvgFont]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSvgFont> of C++; Python must have owned it alone. None
      is passed on as no object.
    """
    #  void QSvgDocument::addSvgFont(const QString &name, QSvgFontPtr font)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument10addSvgFontERK7QStringSt10unique_ptrI8QSvg'
        'FontSt14default_deleteIS4_EE',
        name, self._addressOf(font),
    )

  @overload(str, QSvgNode)
  @overload(str, NoneType)
  def addNamedNode(self, id: str, node: Optional[QSvgNode]) -> None:
    """
    Calls Qt's 'void QSvgDocument::addNamedNode(const QString &id, QSvgNode
    *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#addNamedNode

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgDocument::addNamedNode(const QString &id, QSvgNode *node)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument12addNamedNodeERK7QStringP8QSvgNode',
        id, self._addressOf(node),
    )

  @overload(QSvgPaintServer, str)
  @overload(NoneType, str)
  def addPaintServer(
      self,
      paintServer: Optional[QSvgPaintServer],
      id: str,
  ) -> None:
    """
    Calls Qt's 'void QSvgDocument::addPaintServer(QSvgPaintServerSharedPtr
    paintServer, const QString &id)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#addPaintServer

    Parameters
    ----------

    paintServer : Optional[QSvgPaintServer]
      Passed on as a std::shared_ptr<QSvgPaintServer> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgDocument::addPaintServer(QSvgPaintServerSharedPtr
    #      paintServer, const QString &id)
    self.uglySide.call(
        'ritual_ZN12QSvgDocument14addPaintServerESt10shared_ptrI15QSvgPaint'
        'ServerERK7QString',
        self._sharedOf(paintServer, 'QtSvg',
        'QSvgDocument__ssp_QSvgPaintServer'), id,
    )

  def restartAnimation(self) -> None:
    """
    Calls Qt's 'void QSvgDocument::restartAnimation()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgdocument.html#restartAnimation
    """
    #  void QSvgDocument::restartAnimation()
    self.uglySide.call('ritual_ZN12QSvgDocument16restartAnimationEv')

  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  @overload(QPainter, QRectF, QRectF)
  @overload(NoneType, QRectF, QRectF)
  def mapSourceToTarget(
      self,
      p: Optional[QPainter],
      targetRect: QRectF,
      sourceRect: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QSvgDocument::mapSourceToTarget(QPainter *p, const
    QRectF &targetRect, const QRectF &sourceRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgdocument.html#mapSourceToTarget

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    targetRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    sourceRect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QSvgDocument::mapSourceToTarget(QPainter *p, const QRectF
    #      &targetRect, const QRectF &sourceRect)
    if sourceRect is None:
      from ..QtCore import QRectF
      sourceRect = QRectF()
    self.uglySide.call(
        'ritual_ZN12QSvgDocument17mapSourceToTargetEP8QPainterRK6QRectFS4_',
        self._addressOf(p), self._valueOf(targetRect),
        self._valueOf(sourceRect),
    )
