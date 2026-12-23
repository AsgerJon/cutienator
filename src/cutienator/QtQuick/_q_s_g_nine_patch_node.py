"""
QSGNinePatchNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgninepatchnode.h, Qt 6.12.0. Changes made here are lost, save
#  'rebuildGeometry', 'update', written by hand on 2026-12-22, and
#  'setTexture', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals, SceneUgly
from . import QSGGeometryNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QVector4D
  from . import QSGGeometry, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QSGGeometry = WAIT['QSGGeometry']
  QSGTexture = WAIT['QSGTexture']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGNinePatchNode(QSGGeometryNode):
  """
  The cute side of Qt's QSGNinePatchNode: a plain Python object standing in
  front of one C++ QSGNinePatchNode.

  It is built on the cute 'QSGGeometryNode', as Qt's QSGNinePatchNode is
  built on Qt's QSGGeometryNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGNinePatchNode that has a ritual and that Python
  can call so far, 6 names in all: 'setTexture', 'setBounds',
  'setDevicePixelRatio', 'setPadding', 'update', 'rebuildGeometry'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGNinePatchNode::~QSGNinePatchNode()': the destructor: Python
    never removes a C++ QSGNinePatchNode.

  What to expect
  --------------

  - The C++ QSGNinePatchNode is created at the first use, not by
    'QSGNinePatchNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGNinePatchNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSGTexture, QSGGeometry, QVector4D, QRectF, float)
  def rebuildGeometry(
      texture: QSGTexture,
      geometry: QSGGeometry,
      padding: QVector4D,
      bounds: QRectF,
      dpr: float,
  ) -> None:
    """
    Calls Qt's 'void QSGNinePatchNode::rebuildGeometry(QSGTexture *texture,
    QSGGeometry *geometry, const QVector4D &padding, const QRectF &bounds,
    qreal dpr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgninepatchnode.html#rebuildGeometry

    Parameters
    ----------

    texture : QSGTexture
      Passed on as the address of its C++ object, which Qt reads.

    geometry : QSGGeometry
      Passed on as the address of its C++ object, which stays Python's own:
      Qt gives it memory for 4 vertices, or for 16 and 28 indexes, writes
      them and lets go of it. What was read of its vertices before is of no
      use any more, as after 'QSGGeometry.allocate'.

    padding : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    dpr : float
      Passed on as it is.

    Raises
    ------

    ValueError
      The vertices are not of the form of
      'QSGGeometry.defaultAttributes_TexturedPoint2D', or the indexes not of
      'UnsignedShortType': Qt looks at neither.

    BufferError
      An array of numpy, or the like, still uses the memory of 'geometry'.
    """
    function = 'QSGNinePatchNode::rebuildGeometry'
    geometry._cuteLookAtForm('TexturedPoint2D', function)
    geometry._cuteLookAtIndexes('UnsignedShortType')
    geometry._cuteMoves(function)
    #  void QSGNinePatchNode::rebuildGeometry(QSGTexture *texture,
    #      QSGGeometry *geometry, const QVector4D &padding, const QRectF
    #      &bounds, qreal dpr)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGNinePatchNode15rebuildGeometryEP10QSGTextureP11QSGGe'
        'ometryRK9QVector4DRK6QRectFd',
        CuteMixin._addressOf(texture), CuteMixin._lentAddressOf(geometry),
        CuteMixin._valueOf(padding), CuteMixin._valueOf(bounds), dpr,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGNinePatchNode'

  #  A C++ QSGNinePatchNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGNinePatchNode'

  #  The functions Qt calls itself that QSGNinePatchNode is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setTexture': (
          ('_ZN16QSGNinePatchNode10setTextureEP10QSGTexture',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGTexture'),
           )),
      ),
      'setBounds': (
          ('_ZN16QSGNinePatchNode9setBoundsERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'setDevicePixelRatio': (
          ('_ZN16QSGNinePatchNode19setDevicePixelRatioEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'setPadding': (
          ('_ZN16QSGNinePatchNode10setPaddingEdddd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'update': (
          ('_ZN16QSGNinePatchNode6updateEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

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

  @overload(QSGTexture)
  @overload(NoneType)
  @AbstractCute
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Qt's 'void QSGNinePatchNode::setTexture(QSGTexture *texture)', an
    abstract method: a class built on QSGNinePatchNode writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgninepatchnode.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGNinePatchNode,
      as 'super().setTexture(texture)': Qt has no 'setTexture' of its own to
      run.

    ValueError
      This node or another has this texture already. Qt removes the texture
      a node has as it takes the next, and as the node goes, and would go on
      with one that is gone.
    """
    #  void QSGNinePatchNode::setTexture(QSGTexture *texture)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGNinePatchNode has no 'setTexture' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    if SceneUgly.isTextureHad(texture):
      infoSpec = """A QSGNinePatchNode has this very texture already, and Qt
      removes it with that node, or as that takes another: hand each texture
      over once."""
      raise ValueError(' '.join(infoSpec.split()))
    self.uglySide.call(
        'ritual_ZN16QSGNinePatchNode10setTextureEP10QSGTexture',
        self._addressOf(texture),
    )
    self.uglySide.noteTexture(texture)

  @overload(QRectF)
  @AbstractCute
  def setBounds(self, bounds: QRectF) -> None:
    """
    Qt's 'void QSGNinePatchNode::setBounds(const QRectF &bounds)', an
    abstract method: a class built on QSGNinePatchNode writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgninepatchnode.html#setBounds

    Parameters
    ----------

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGNinePatchNode,
      as 'super().setBounds(bounds)': Qt has no 'setBounds' of its own to
      run.
    """
    #  void QSGNinePatchNode::setBounds(const QRectF &bounds)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGNinePatchNode has no 'setBounds' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN16QSGNinePatchNode9setBoundsERK6QRectF',
        self._valueOf(bounds),
    )

  @overload(float)
  @AbstractCute
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Qt's 'void QSGNinePatchNode::setDevicePixelRatio(qreal ratio)', an
    abstract method: a class built on QSGNinePatchNode writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgninepatchnode.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGNinePatchNode,
      as 'super().setDevicePixelRatio(ratio)': Qt has no
      'setDevicePixelRatio' of its own to run.
    """
    #  void QSGNinePatchNode::setDevicePixelRatio(qreal ratio)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGNinePatchNode has no 'setDevicePixelRatio' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN16QSGNinePatchNode19setDevicePixelRatioEd', ratio,
    )

  @overload(float, float, float, float)
  @AbstractCute
  def setPadding(
      self,
      left: float,
      top: float,
      right: float,
      bottom: float,
  ) -> None:
    """
    Qt's 'void QSGNinePatchNode::setPadding(qreal left, qreal top, qreal
    right, qreal bottom)', an abstract method: a class built on
    QSGNinePatchNode writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgninepatchnode.html#setPadding

    Parameters
    ----------

    left : float
      Passed on as it is.

    top : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGNinePatchNode,
      as 'super().setPadding(left, top, right, bottom)': Qt has no
      'setPadding' of its own to run.
    """
    #  void QSGNinePatchNode::setPadding(qreal left, qreal top, qreal right,
    #      qreal bottom)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGNinePatchNode has no 'setPadding' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN16QSGNinePatchNode10setPaddingEdddd',
        left, top, right, bottom,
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
    Notes what was given, for Qt's 'QSGNinePatchNode::QSGNinePatchNode()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgninepatchnode.html#QSGNinePatchNode
    """
    #  QSGNinePatchNode::QSGNinePatchNode()
    self._noteCreation(QSGNinePatchNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGNinePatchNodeC1Ev',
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

  @AbstractCute
  def update(self) -> None:
    """
    Qt's 'void QSGNinePatchNode::update()', an abstract method: a class built
    on QSGNinePatchNode writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgninepatchnode.html#update

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGNinePatchNode,
      as 'super().update()': Qt has no 'update' of its own to run.

    ValueError
      The node has no texture: Qt reads it without a look. Call 'setTexture'
      first.

    RuntimeError
      Its texture has been removed since.
    """
    #  void QSGNinePatchNode::update()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGNinePatchNode has no 'update' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    #  Qt's own class gives its geometry other memory here.
    geometry = QSGGeometryNode.geometry(self)
    if geometry is not None:
      texture = self.uglySide.getTexture()
      if texture is None:
        infoSpec = """Qt's 'QSGNinePatchNode::update' reads the texture of
        the node, and this one has none: call 'setTexture' first."""
        raise ValueError(' '.join(infoSpec.split()))
      texture.uglySide.getAddress()
      geometry._cuteMoves('QSGNinePatchNode::update')
    self.uglySide.call('ritual_ZN16QSGNinePatchNode6updateEv')
