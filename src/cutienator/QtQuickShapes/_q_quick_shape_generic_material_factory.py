"""
QQuickShapeGenericMaterialFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeGenericMaterialFactory to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickShapeGenericStrokeFillNode
  from ..QtQuick import QQuickWindow, QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickShapeGenericStrokeFillNode = WAIT['QQuickShapeGenericStrokeFillNode']
  QQuickWindow = WAIT['QQuickWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeGenericMaterialFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeGenericMaterialFactory: a plain Python
  object standing in front of one C++ QQuickShapeGenericMaterialFactory.

  C++ hands a QQuickShapeGenericMaterialFactory around as a copy, so every
  C++ QQuickShapeGenericMaterialFactory behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QQuickShapeGenericMaterialFactory that has a ritual
  and that Python can call so far, 5 names in all: 'createVertexColor',
  'createLinearGradient', 'createRadialGradient', 'createConicalGradient',
  'createTextureFill'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQuickShapeGenericMaterialFactory::~QQuickShapeGenericMaterialFactory(
    )': the destructor: Python removes its C++
    QQuickShapeGenericMaterialFactory by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickShapeGenericMaterialFactory is created at the first use,
    not by 'QQuickShapeGenericMaterialFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapeGenericMaterialFactory back gives a copy
    the ritual made for Python, in a new cute
    QQuickShapeGenericMaterialFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickWindow)
  @overload(NoneType)
  def createVertexColor(
      window: Optional[QQuickWindow],
  ) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial
    *QQuickShapeGenericMaterialFactory::createVertexColor(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial
    #      *QQuickShapeGenericMaterialFactory::createVertexColor(QQuickWindow
    #      *window)
    address = Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN33QQuickShapeGenericMaterialFactory17createVertexColorEP1'
        '2QQuickWindow',
        CuteMixin._addressOf(window),
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @staticmethod
  @overload(QQuickWindow, QQuickShapeGenericStrokeFillNode)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QQuickShapeGenericStrokeFillNode)
  @overload(NoneType, NoneType)
  def createLinearGradient(
      window: Optional[QQuickWindow],
      node: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial
    *QQuickShapeGenericMaterialFactory::createLinearGradient(QQuickWindow
    *window, QQuickShapeGenericStrokeFillNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QQuickShapeGenericMaterialFactory::createLinearGradient(
    #      QQuickWindow *window, QQuickShapeGenericStrokeFillNode *node)
    address = Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN33QQuickShapeGenericMaterialFactory20createLinearGradient'
        'EP12QQuickWindowP32QQuickShapeGenericStrokeFillNode',
        CuteMixin._addressOf(window), CuteMixin._addressOf(node),
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @staticmethod
  @overload(QQuickWindow, QQuickShapeGenericStrokeFillNode)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QQuickShapeGenericStrokeFillNode)
  @overload(NoneType, NoneType)
  def createRadialGradient(
      window: Optional[QQuickWindow],
      node: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial
    *QQuickShapeGenericMaterialFactory::createRadialGradient(QQuickWindow
    *window, QQuickShapeGenericStrokeFillNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QQuickShapeGenericMaterialFactory::createRadialGradient(
    #      QQuickWindow *window, QQuickShapeGenericStrokeFillNode *node)
    address = Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN33QQuickShapeGenericMaterialFactory20createRadialGradient'
        'EP12QQuickWindowP32QQuickShapeGenericStrokeFillNode',
        CuteMixin._addressOf(window), CuteMixin._addressOf(node),
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @staticmethod
  @overload(QQuickWindow, QQuickShapeGenericStrokeFillNode)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QQuickShapeGenericStrokeFillNode)
  @overload(NoneType, NoneType)
  def createConicalGradient(
      window: Optional[QQuickWindow],
      node: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial
    *QQuickShapeGenericMaterialFactory::createConicalGradient(QQuickWindow
    *window, QQuickShapeGenericStrokeFillNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QQuickShapeGenericMaterialFactory::createConicalGradient(
    #      QQuickWindow *window, QQuickShapeGenericStrokeFillNode *node)
    address = Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN33QQuickShapeGenericMaterialFactory21createConicalGradien'
        'tEP12QQuickWindowP32QQuickShapeGenericStrokeFillNode',
        CuteMixin._addressOf(window), CuteMixin._addressOf(node),
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @staticmethod
  @overload(QQuickWindow, QQuickShapeGenericStrokeFillNode)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QQuickShapeGenericStrokeFillNode)
  @overload(NoneType, NoneType)
  def createTextureFill(
      window: Optional[QQuickWindow],
      node: Optional[QQuickShapeGenericStrokeFillNode],
  ) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial
    *QQuickShapeGenericMaterialFactory::createTextureFill(QQuickWindow
    *window, QQuickShapeGenericStrokeFillNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QQuickShapeGenericStrokeFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial
    #      *QQuickShapeGenericMaterialFactory::createTextureFill(QQuickWindow
    #      *window, QQuickShapeGenericStrokeFillNode *node)
    address = Rituals.callFrom(
        'QtQuickShapes',
        'ritual_ZN33QQuickShapeGenericMaterialFactory17createTextureFillEP1'
        '2QQuickWindowP32QQuickShapeGenericStrokeFillNode',
        CuteMixin._addressOf(window), CuteMixin._addressOf(node),
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeGenericMaterialFactory'

  #  Qt's '~QQuickShapeGenericMaterialFactory()'. Naming it makes this a
  #  value class: Python owns every C++ QQuickShapeGenericMaterialFactory
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QQuickShapeGenericMaterialFactoryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickShapeGenericMaterialFactory:
    """
    Gives a new QQuickShapeGenericMaterialFactory made by Qt's copy
    constructor: a C++ QQuickShapeGenericMaterialFactory of its own, which
    Python owns, holding what this one holds.
    """
    return QQuickShapeGenericMaterialFactory(self)

  def __deepcopy__(self, memo: dict) -> QQuickShapeGenericMaterialFactory:
    """As '__copy__': C++ copies a QQuickShapeGenericMaterialFactory whole."""
    return QQuickShapeGenericMaterialFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeGenericMaterialFactory::QQuickShapeGenericMaterialFactory()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html
    """
    #  QQuickShapeGenericMaterialFactory::QQuickShapeGenericMaterialFactory()
    self._noteCreation(
        QQuickShapeGenericMaterialFactory, lambda: Rituals.callFrom(
            'QtQuickShapes',
            'ritual_ZN33QQuickShapeGenericMaterialFactoryC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuickShapeGenericMaterialFactory) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeGenericMaterialFactory::QQuickShapeGenericMaterialFactory(
    const QQuickShapeGenericMaterialFactory &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericmaterialfactory.html

    Parameters
    ----------

    other : QQuickShapeGenericMaterialFactory
      Passed on as a value: Qt reads the C++
      QQuickShapeGenericMaterialFactory, which stays Python's own.
    """
    #  QQuickShapeGenericMaterialFactory::
    #      QQuickShapeGenericMaterialFactory(const
    #      QQuickShapeGenericMaterialFactory &other)
    self._noteCreation(
        QQuickShapeGenericMaterialFactory, lambda: Rituals.callFrom(
            'QtQuickShapes',
            'ritual_ZN33QQuickShapeGenericMaterialFactoryC1ERKS_',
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
