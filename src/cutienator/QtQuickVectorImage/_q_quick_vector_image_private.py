"""
QQuickVectorImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickVectorImage/6.12.0/QtQuickVectorImage/private/qquickvectorimage_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickVectorImagePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QQuickVectorImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickVectorImagePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickVectorImagePrivate: a plain Python object
  standing in front of one C++ QQuickVectorImagePrivate.

  What exists
  -----------

  Every function of Qt's QQuickVectorImagePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickVectorImagePrivate that Python can read are attributes, 10 in all:
  'sourceFile', 'rootItem', 'fillMode', 'preferredRendererType',
  'assumeTrustedSource', 'm_asyncShapes', 'asynchronous',
  'retainWhileLoading', 'animations', 'incubator'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickVectorImage *QQuickVectorImagePrivate::q_func() const':
    takes in Python what 'QQuickVectorImage
    *QQuickVectorImagePrivate::q_func()' takes.
  - Qt's 'writes the data member QQuickVectorImageIncubator *
    QQuickVectorImagePrivate::incubator': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QQuickVectorImagePrivate.

  What to expect
  --------------

  - The C++ QQuickVectorImagePrivate is created at the first use, not by
    'QQuickVectorImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickVectorImagePrivate.
  - Each name of Qt's QQuickVectorImagePrivate that has no cute function yet,
    'loadFile', 'setSource', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickVectorImage)
  @overload(NoneType)
  def get(
      q: Optional[QQuickVectorImage],
  ) -> Optional[QQuickVectorImagePrivate]:
    """
    Calls Qt's 'QQuickVectorImagePrivate
    *QQuickVectorImagePrivate::get(QQuickVectorImage *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickvectorimageprivate.html#get

    Parameters
    ----------

    q : Optional[QQuickVectorImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickVectorImagePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickVectorImagePrivate
    #      *QQuickVectorImagePrivate::get(QQuickVectorImage *q)
    address = Rituals.callFrom(
        'QtQuickVectorImage',
        'ritual_ZN24QQuickVectorImagePrivate3getEP17QQuickVectorImage',
        CuteMixin._addressOf(q),
    )
    return QQuickVectorImagePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickVectorImagePrivate'

  #  A C++ QQuickVectorImagePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickVectorImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickVectorImagePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sourceFile = Field()
  rootItem = Field()
  fillMode = Field()
  preferredRendererType = Field()
  assumeTrustedSource = Field()
  m_asyncShapes = Field()
  asynchronous = Field()
  retainWhileLoading = Field()
  animations = Field()
  incubator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceFile.GET
  def _getSourceFile(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickVectorImagePrivate::sourceFile' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickVectorImagePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQuickVectorImagePrivate::sourceFile
    address = self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate10sourceFile',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @rootItem.GET
  def _getRootItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickVectorImagePrivate::rootItem'.
    """
    #  reads the data member QQuickItem * QQuickVectorImagePrivate::rootItem
    address = self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate8rootItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @fillMode.GET
  def _getFillMode(self) -> QQuickVectorImage.FillMode:
    """
    Reads Qt's data member 'QQuickVectorImage::FillMode
    QQuickVectorImagePrivate::fillMode'.
    """
    #  reads the data member QQuickVectorImage::FillMode
    #      QQuickVectorImagePrivate::fillMode
    return QQuickVectorImage.FillMode(self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate8fillMode',
    ))

  @preferredRendererType.GET
  def _getPreferredRendererType(self) -> QQuickVectorImage.RendererType:
    """
    Reads Qt's data member 'QQuickVectorImage::RendererType
    QQuickVectorImagePrivate::preferredRendererType'.
    """
    #  reads the data member QQuickVectorImage::RendererType
    #      QQuickVectorImagePrivate::preferredRendererType
    return QQuickVectorImage.RendererType(self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate21preferredRendererType',
    ))

  @assumeTrustedSource.GET
  def _getAssumeTrustedSource(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickVectorImagePrivate::assumeTrustedSource'.
    """
    #  reads the data member bool
    #      QQuickVectorImagePrivate::assumeTrustedSource
    return self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate19assumeTrustedSource',
    )

  @m_asyncShapes.GET
  def _getM_asyncShapes(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickVectorImagePrivate::m_asyncShapes'.
    """
    #  reads the data member bool QQuickVectorImagePrivate::m_asyncShapes
    return self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate13m_asyncShapes',
    )

  @asynchronous.GET
  def _getAsynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickVectorImagePrivate::asynchronous'.
    """
    #  reads the data member bool QQuickVectorImagePrivate::asynchronous
    return self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate12asynchronous',
    )

  @retainWhileLoading.GET
  def _getRetainWhileLoading(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickVectorImagePrivate::retainWhileLoading'.
    """
    #  reads the data member bool
    #      QQuickVectorImagePrivate::retainWhileLoading
    return self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate18retainWhileLoading',
    )

  @animations.GET
  def _getAnimations(self) -> Optional[QQuickVectorImageAnimations]:
    """
    Reads Qt's data member 'QQuickVectorImageAnimations *
    QQuickVectorImagePrivate::animations'.
    """
    #  reads the data member QQuickVectorImageAnimations *
    #      QQuickVectorImagePrivate::animations
    address = self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate10animations',
    )
    from . import QQuickVectorImageAnimations
    return QQuickVectorImageAnimations._cuteAt(address)

  @incubator.GET
  def _getIncubator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickVectorImageIncubator *
    QQuickVectorImagePrivate::incubator'.
    """
    #  reads the data member QQuickVectorImageIncubator *
    #      QQuickVectorImagePrivate::incubator
    return self.uglySide.call(
        'ritual_get_24QQuickVectorImagePrivate9incubator',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceFile.SET
  def _setSourceFile(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickVectorImagePrivate::sourceFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('sourceFile', value, QUrl)
    #  writes the data member QUrl QQuickVectorImagePrivate::sourceFile
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate10sourceFile',
        self._valueOf(value),
    )

  @rootItem.SET
  def _setRootItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickVectorImagePrivate::rootItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('rootItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickVectorImagePrivate::rootItem
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate8rootItem',
        self._addressOf(value),
    )

  @fillMode.SET
  def _setFillMode(self, value: QQuickVectorImage.FillMode) -> None:
    """
    Writes Qt's data member 'QQuickVectorImage::FillMode
    QQuickVectorImagePrivate::fillMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickVectorImage.FillMode):
      raise TypeException('fillMode', value, QQuickVectorImage.FillMode)
    #  writes the data member QQuickVectorImage::FillMode
    #      QQuickVectorImagePrivate::fillMode
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate8fillMode', value.value,
    )

  @preferredRendererType.SET
  def _setPreferredRendererType(
      self,
      value: QQuickVectorImage.RendererType,
  ) -> None:
    """
    Writes Qt's data member 'QQuickVectorImage::RendererType
    QQuickVectorImagePrivate::preferredRendererType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickVectorImage.RendererType):
      raise TypeException(
          'preferredRendererType', value, QQuickVectorImage.RendererType)
    #  writes the data member QQuickVectorImage::RendererType
    #      QQuickVectorImagePrivate::preferredRendererType
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate21preferredRendererType',
        value.value,
    )

  @assumeTrustedSource.SET
  def _setAssumeTrustedSource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickVectorImagePrivate::assumeTrustedSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('assumeTrustedSource', value, bool)
    #  writes the data member bool
    #      QQuickVectorImagePrivate::assumeTrustedSource
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate19assumeTrustedSource', value,
    )

  @m_asyncShapes.SET
  def _setM_asyncShapes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickVectorImagePrivate::m_asyncShapes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asyncShapes', value, bool)
    #  writes the data member bool QQuickVectorImagePrivate::m_asyncShapes
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate13m_asyncShapes', value,
    )

  @asynchronous.SET
  def _setAsynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickVectorImagePrivate::asynchronous'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('asynchronous', value, bool)
    #  writes the data member bool QQuickVectorImagePrivate::asynchronous
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate12asynchronous', value,
    )

  @retainWhileLoading.SET
  def _setRetainWhileLoading(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickVectorImagePrivate::retainWhileLoading'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('retainWhileLoading', value, bool)
    #  writes the data member bool
    #      QQuickVectorImagePrivate::retainWhileLoading
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate18retainWhileLoading', value,
    )

  @animations.SET
  def _setAnimations(self, value: QQuickVectorImageAnimations) -> None:
    """
    Writes Qt's data member 'QQuickVectorImageAnimations *
    QQuickVectorImagePrivate::animations'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickVectorImageAnimations
    if not isinstance(value, (QQuickVectorImageAnimations, NoneType)):
      raise TypeException(
          'animations', value, QQuickVectorImageAnimations, NoneType)
    #  writes the data member QQuickVectorImageAnimations *
    #      QQuickVectorImagePrivate::animations
    self.uglySide.call(
        'ritual_set_24QQuickVectorImagePrivate10animations',
        self._addressOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickVectorImagePrivate::QQuickVectorImagePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvectorimageprivate.html
    """
    #  QQuickVectorImagePrivate::QQuickVectorImagePrivate()
    self._noteCreation(QQuickVectorImagePrivate, lambda: Rituals.callFrom(
        'QtQuickVectorImage', 'ritual_ZN24QQuickVectorImagePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickVectorImage]:
    """
    Calls Qt's 'QQuickVectorImage *QQuickVectorImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvectorimageprivate.html#q_func

    Returns
    -------

    Optional[QQuickVectorImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickVectorImage *QQuickVectorImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QQuickVectorImagePrivate6q_funcEv',
    )
    return QQuickVectorImage._cuteAt(address)

  @staticmethod
  def loadFile(*__, **_) -> Never:
    """
    Qt's 'void QQuickVectorImagePrivate::loadFile()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QQuickVectorImageIncubator'.
    """
    raise NotImplementedError(
        "'QQuickVectorImagePrivate.loadFile' has no cute function yet. Qt's "
        "'void QQuickVectorImagePrivate::loadFile()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type "
        "'QQuickVectorImageIncubator'.")

  @staticmethod
  def setSource(*__, **_) -> Never:
    """
    Qt's 'void QQuickVectorImagePrivate::setSource(const QUrl &source)':
    leans on 'QQuickVectorImagePrivate::loadFile()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickVectorImagePrivate.setSource' has no cute function yet. "
        "Qt's 'void QQuickVectorImagePrivate::setSource(const QUrl "
        "&source)': leans on 'QQuickVectorImagePrivate::loadFile()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
