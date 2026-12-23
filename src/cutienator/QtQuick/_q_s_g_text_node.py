"""
QSGTextNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtextnode.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__virtual_functions__', '__init__', 'doAddTextLayout',
#  'doAddTextDocument', written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__', which held 'doAddTextLayout' and
#  'doAddTextDocument', now among the virtual functions. So are, for the
#  ledger's P247: '_needText', 'addTextLayout' and 'addTextDocument', written
#  by hand on 2026-12-23.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteNum, WAIT
from ..occult import Rituals
from . import QSGTexture, QSGTransformNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QColor, QTextDocument, QTextLayout
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QTextDocument = WAIT['QTextDocument']
  QTextLayout = WAIT['QTextLayout']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGTextNode(QSGTransformNode):
  """
  The cute side of Qt's QSGTextNode: a plain Python object standing in front
  of one C++ QSGTextNode.

  It is built on the cute 'QSGTransformNode', as Qt's QSGTextNode is built on
  Qt's QSGTransformNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGTextNode that has a ritual and that Python can
  call so far, 23 names in all: 'setColor', 'color', 'setTextStyle',
  'textStyle', 'setStyleColor', 'styleColor', 'setLinkColor', 'linkColor',
  'setSelectionColor', 'selectionColor', 'setSelectionTextColor',
  'selectionTextColor', 'setRenderType', 'renderType',
  'setRenderTypeQuality', 'renderTypeQuality', 'setFiltering', 'filtering',
  'clear', 'setViewport', 'viewport', 'addTextLayout', 'addTextDocument'.
  It can be made from Python, in 1 way, as an object of a class of a program
  that writes every abstract method; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGTextNode::~QSGTextNode()': the destructor: Python never removes
    a C++ QSGTextNode.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGTextNode is created at the first use, not by
    'QSGTextNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGTextNode.
  - A class of a program built on QSGTextNode writes a function of
    '__virtual_functions__' in the shape of the cute function of its name,
    and Qt calls what it wrote. 'doAddTextLayout' and 'doAddTextDocument'
    are among them (by hand, 2026-12-12): Qt keeps the two private and
    calls them from 'addTextLayout' and 'addTextDocument', which forward
    every argument, Qt's defaults filled in.
  """

  #  The enums Qt writes inside QSGTextNode, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class RenderType(CuteNum):
    """
    The enum 'QSGTextNode::RenderType' of Qt, with the 3 names Qt gives in
    it.
    """

    QtRendering = Kee[int](0)
    NativeRendering = Kee[int](1)
    CurveRendering = Kee[int](2)

  class TextStyle(CuteNum):
    """
    The enum 'QSGTextNode::TextStyle' of Qt, with the 4 names Qt gives in it.
    """

    Normal = Kee[int](0)
    Outline = Kee[int](1)
    Raised = Kee[int](2)
    Sunken = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGTextNode'

  #  A C++ QSGTextNode Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGTextNode'

  #  The functions Qt calls itself that QSGTextNode is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setColor': (
          ('_ZN11QSGTextNode8setColorE6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'color': (
          ('_ZNK11QSGTextNode5colorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'setTextStyle': (
          ('_ZN11QSGTextNode12setTextStyleENS_9TextStyleE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQuick:QSGTextNode.TextStyle'),
           )),
      ),
      'textStyle': (
          ('_ZN11QSGTextNode9textStyleEv',
           ('int', 'enum', 'QtQuick:QSGTextNode.TextStyle'),
           ()),
      ),
      'setStyleColor': (
          ('_ZN11QSGTextNode13setStyleColorE6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'styleColor': (
          ('_ZNK11QSGTextNode10styleColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'setLinkColor': (
          ('_ZN11QSGTextNode12setLinkColorE6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'linkColor': (
          ('_ZNK11QSGTextNode9linkColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'setSelectionColor': (
          ('_ZN11QSGTextNode17setSelectionColorE6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'selectionColor': (
          ('_ZNK11QSGTextNode14selectionColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'setSelectionTextColor': (
          ('_ZN11QSGTextNode21setSelectionTextColorE6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'selectionTextColor': (
          ('_ZNK11QSGTextNode18selectionTextColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'setRenderType': (
          ('_ZN11QSGTextNode13setRenderTypeENS_10RenderTypeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQuick:QSGTextNode.RenderType'),
           )),
      ),
      'renderType': (
          ('_ZNK11QSGTextNode10renderTypeEv',
           ('int', 'enum', 'QtQuick:QSGTextNode.RenderType'),
           ()),
      ),
      'setRenderTypeQuality': (
          ('_ZN11QSGTextNode20setRenderTypeQualityEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'renderTypeQuality': (
          ('_ZNK11QSGTextNode17renderTypeQualityEv',
           ('int', 'number', ''),
           ()),
      ),
      'setFiltering': (
          ('_ZN11QSGTextNode12setFilteringEN10QSGTexture9FilteringE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQuick:QSGTexture.Filtering'),
           )),
      ),
      'filtering': (
          ('_ZNK11QSGTextNode9filteringEv',
           ('int', 'enum', 'QtQuick:QSGTexture.Filtering'),
           ()),
      ),
      'clear': (
          ('_ZN11QSGTextNode5clearEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setViewport': (
          ('_ZN11QSGTextNode11setViewportERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'viewport': (
          ('_ZNK11QSGTextNode8viewportEv',
           ('address', 'value', 'QtCore:QRectF'),
           ()),
      ),
      #  Written by hand on 2026-12-12: Qt keeps these two private, and
      #  the Cute++ class takes them over all the same, as C++ lets a class
      #  built on QSGTextNode write them anew.
      'doAddTextLayout': (
          ('_ZN11QSGTextNode15doAddTextLayoutE7QPointFP11QTextLayoutiiii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
               ('address', 'address', 'QtGui:QTextLayout'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'doAddTextDocument': (
          ('_ZN11QSGTextNode17doAddTextDocumentE7QPointFP13QTextDocumentii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
               ('address', 'address', 'QtGui:QTextDocument'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def color(self) -> QColor:
    """
    Qt's 'QColor QSGTextNode::color() const', an abstract method: a class
    built on QSGTextNode writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().color()': Qt has no 'color' of its own to run.
    """
    #  QColor QSGTextNode::color() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'color' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGTextNode5colorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @AbstractCute
  def styleColor(self) -> QColor:
    """
    Qt's 'QColor QSGTextNode::styleColor() const', an abstract method: a
    class built on QSGTextNode writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#styleColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().styleColor()': Qt has no 'styleColor' of its own to run.
    """
    #  QColor QSGTextNode::styleColor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'styleColor' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGTextNode10styleColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @AbstractCute
  def linkColor(self) -> QColor:
    """
    Qt's 'QColor QSGTextNode::linkColor() const', an abstract method: a class
    built on QSGTextNode writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#linkColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().linkColor()': Qt has no 'linkColor' of its own to run.
    """
    #  QColor QSGTextNode::linkColor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'linkColor' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGTextNode9linkColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @AbstractCute
  def selectionColor(self) -> QColor:
    """
    Qt's 'QColor QSGTextNode::selectionColor() const', an abstract method: a
    class built on QSGTextNode writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#selectionColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().selectionColor()': Qt has no 'selectionColor' of its own to
      run.
    """
    #  QColor QSGTextNode::selectionColor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'selectionColor' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGTextNode14selectionColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @AbstractCute
  def selectionTextColor(self) -> QColor:
    """
    Qt's 'QColor QSGTextNode::selectionTextColor() const', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextnode.html#selectionTextColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().selectionTextColor()': Qt has no 'selectionTextColor' of its
      own to run.
    """
    #  QColor QSGTextNode::selectionTextColor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'selectionTextColor' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK11QSGTextNode18selectionTextColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @AbstractCute
  def renderType(self) -> RenderType:
    """
    Qt's 'RenderType QSGTextNode::renderType() const', an abstract method: a
    class built on QSGTextNode writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#renderType

    Returns
    -------

    RenderType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderType(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().renderType()': Qt has no 'renderType' of its own to run.
    """
    #  RenderType QSGTextNode::renderType() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'renderType' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGTextNode.RenderType(self.uglySide.call(
        'ritual_ZNK11QSGTextNode10renderTypeEv',
    ))

  @AbstractCute
  def renderTypeQuality(self) -> int:
    """
    Qt's 'int QSGTextNode::renderTypeQuality() const', an abstract method: a
    class built on QSGTextNode writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#renderTypeQuality

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().renderTypeQuality()': Qt has no 'renderTypeQuality' of its own
      to run.
    """
    #  int QSGTextNode::renderTypeQuality() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'renderTypeQuality' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK11QSGTextNode17renderTypeQualityEv')

  @AbstractCute
  def filtering(self) -> QSGTexture.Filtering:
    """
    Qt's 'QSGTexture::Filtering QSGTextNode::filtering() const', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#filtering

    Returns
    -------

    QSGTexture.Filtering
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.Filtering(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().filtering()': Qt has no 'filtering' of its own to run.
    """
    #  QSGTexture::Filtering QSGTextNode::filtering() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'filtering' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_ZNK11QSGTextNode9filteringEv',
    ))

  @AbstractCute
  def viewport(self) -> QRectF:
    """
    Qt's 'QRectF QSGTextNode::viewport() const', an abstract method: a class
    built on QSGTextNode writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#viewport

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().viewport()': Qt has no 'viewport' of its own to run.
    """
    #  QRectF QSGTextNode::viewport() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'viewport' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGTextNode8viewportEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QColor)
  @AbstractCute
  def setColor(self, color: QColor) -> None:
    """
    Qt's 'void QSGTextNode::setColor(QColor color)', an abstract method: a
    class built on QSGTextNode writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setColor(color)': Qt has no 'setColor' of its own to run.
    """
    #  void QSGTextNode::setColor(QColor color)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setColor' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode8setColorE6QColor', self._valueOf(color),
    )

  @overload(TextStyle)
  @AbstractCute
  def setTextStyle(self, textStyle: TextStyle) -> None:
    """
    Qt's 'void QSGTextNode::setTextStyle(TextStyle textStyle)', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setTextStyle

    Parameters
    ----------

    textStyle : TextStyle
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setTextStyle(textStyle)': Qt has no 'setTextStyle' of its own
      to run.
    """
    #  void QSGTextNode::setTextStyle(TextStyle textStyle)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setTextStyle' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode12setTextStyleENS_9TextStyleE',
        textStyle.value,
    )

  @overload(QColor)
  @AbstractCute
  def setStyleColor(self, styleColor: QColor) -> None:
    """
    Qt's 'void QSGTextNode::setStyleColor(QColor styleColor)', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setStyleColor

    Parameters
    ----------

    styleColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setStyleColor(styleColor)': Qt has no 'setStyleColor' of its
      own to run.
    """
    #  void QSGTextNode::setStyleColor(QColor styleColor)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setStyleColor' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode13setStyleColorE6QColor',
        self._valueOf(styleColor),
    )

  @overload(QColor)
  @AbstractCute
  def setLinkColor(self, linkColor: QColor) -> None:
    """
    Qt's 'void QSGTextNode::setLinkColor(QColor linkColor)', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setLinkColor

    Parameters
    ----------

    linkColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setLinkColor(linkColor)': Qt has no 'setLinkColor' of its own
      to run.
    """
    #  void QSGTextNode::setLinkColor(QColor linkColor)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setLinkColor' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode12setLinkColorE6QColor',
        self._valueOf(linkColor),
    )

  @overload(QColor)
  @AbstractCute
  def setSelectionColor(self, selectionColor: QColor) -> None:
    """
    Qt's 'void QSGTextNode::setSelectionColor(QColor selectionColor)', an
    abstract method: a class built on QSGTextNode writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setSelectionColor

    Parameters
    ----------

    selectionColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setSelectionColor(selectionColor)': Qt has no
      'setSelectionColor' of its own to run.
    """
    #  void QSGTextNode::setSelectionColor(QColor selectionColor)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setSelectionColor' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode17setSelectionColorE6QColor',
        self._valueOf(selectionColor),
    )

  @overload(QColor)
  @AbstractCute
  def setSelectionTextColor(self, selectionTextColor: QColor) -> None:
    """
    Qt's 'void QSGTextNode::setSelectionTextColor(QColor
    selectionTextColor)', an abstract method: a class built on QSGTextNode
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextnode.html#setSelectionTextColor

    Parameters
    ----------

    selectionTextColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setSelectionTextColor(selectionTextColor)': Qt has no
      'setSelectionTextColor' of its own to run.
    """
    #  void QSGTextNode::setSelectionTextColor(QColor selectionTextColor)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setSelectionTextColor' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode21setSelectionTextColorE6QColor',
        self._valueOf(selectionTextColor),
    )

  @overload(RenderType)
  @AbstractCute
  def setRenderType(self, renderType: RenderType) -> None:
    """
    Qt's 'void QSGTextNode::setRenderType(RenderType renderType)', an
    abstract method: a class built on QSGTextNode writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setRenderType

    Parameters
    ----------

    renderType : RenderType
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setRenderType(renderType)': Qt has no 'setRenderType' of its
      own to run.
    """
    #  void QSGTextNode::setRenderType(RenderType renderType)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setRenderType' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode13setRenderTypeENS_10RenderTypeE',
        renderType.value,
    )

  @overload(int)
  @AbstractCute
  def setRenderTypeQuality(self, renderTypeQuality: int) -> None:
    """
    Qt's 'void QSGTextNode::setRenderTypeQuality(int renderTypeQuality)', an
    abstract method: a class built on QSGTextNode writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextnode.html#setRenderTypeQuality

    Parameters
    ----------

    renderTypeQuality : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setRenderTypeQuality(renderTypeQuality)': Qt has no
      'setRenderTypeQuality' of its own to run.
    """
    #  void QSGTextNode::setRenderTypeQuality(int renderTypeQuality)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setRenderTypeQuality' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode20setRenderTypeQualityEi', renderTypeQuality,
    )

  @overload(QSGTexture.Filtering)
  @AbstractCute
  def setFiltering(self, a0: QSGTexture.Filtering) -> None:
    """
    Qt's 'void QSGTextNode::setFiltering(QSGTexture::Filtering a0)', an
    abstract method: a class built on QSGTextNode writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setFiltering

    Parameters
    ----------

    a0 : QSGTexture.Filtering
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setFiltering(a0)': Qt has no 'setFiltering' of its own to run.
    """
    #  void QSGTextNode::setFiltering(QSGTexture::Filtering a0)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setFiltering' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode12setFilteringEN10QSGTexture9FilteringE',
        a0.value,
    )

  @overload(QRectF)
  @AbstractCute
  def setViewport(self, viewport: QRectF) -> None:
    """
    Qt's 'void QSGTextNode::setViewport(const QRectF &viewport)', an abstract
    method: a class built on QSGTextNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#setViewport

    Parameters
    ----------

    viewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().setViewport(viewport)': Qt has no 'setViewport' of its own to
      run.
    """
    #  void QSGTextNode::setViewport(const QRectF &viewport)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'setViewport' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QSGTextNode11setViewportERK6QRectF',
        self._valueOf(viewport),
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
    Notes what was given, for Qt's 'QSGTextNode::QSGTextNode()', the
    constructor C++ writes itself, which is called at the first use.
    Written by hand on 2026-12-12: the C++ object is of the Cute++ class,
    which fills in every function Qt leaves open, 'doAddTextLayout' and
    'doAddTextDocument' among them.

    The class is abstract: only a class of a program built on it, which
    writes every abstract method, is made.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html
    """
    #  QSGTextNode::QSGTextNode()
    self._noteCreation(QSGTextNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGTextNodeC1Ev',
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
  def textStyle(self) -> TextStyle:
    """
    Qt's 'TextStyle QSGTextNode::textStyle()', an abstract method: a class
    built on QSGTextNode writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#textStyle

    Returns
    -------

    TextStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TextStyle(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().textStyle()': Qt has no 'textStyle' of its own to run.
    """
    #  TextStyle QSGTextNode::textStyle()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'textStyle' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGTextNode.TextStyle(self.uglySide.call(
        'ritual_ZN11QSGTextNode9textStyleEv',
    ))

  @AbstractCute
  def clear(self) -> None:
    """
    Qt's 'void QSGTextNode::clear()', an abstract method: a class built on
    QSGTextNode writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#clear

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGTextNode, as
      'super().clear()': Qt has no 'clear' of its own to run.
    """
    #  void QSGTextNode::clear()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGTextNode has no 'clear' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN11QSGTextNode5clearEv')

  def _needText(self, name: str, text: Any, kind: str) -> None:
    """
    Refuses None for a text where a node Qt made reads it without a look. One
    of a class of the program takes what that class makes of it. Written by
    hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    TypeException
      It is None.
    """
    if text is None and not self.uglySide.isOurs():
      from .. import QtGui
      raise TypeException(name, text, getattr(QtGui, kind))

  @overload(QPointF, QTextLayout)
  @overload(QPointF, NoneType)
  @overload(QPointF, QTextLayout, int)
  @overload(QPointF, NoneType, int)
  @overload(QPointF, QTextLayout, int, int)
  @overload(QPointF, NoneType, int, int)
  @overload(QPointF, QTextLayout, int, int, int)
  @overload(QPointF, NoneType, int, int, int)
  @overload(QPointF, QTextLayout, int, int, int, int)
  @overload(QPointF, NoneType, int, int, int, int)
  def addTextLayout(
      self,
      position: QPointF,
      layout: Optional[QTextLayout],
      selectionStart: int = -1,
      selectionCount: int = -1,
      lineStart: int = 0,
      lineCount: int = -1,
  ) -> None:
    """
    Calls Qt's 'void QSGTextNode::addTextLayout(QPointF position, QTextLayout
    *layout, int selectionStart, int selectionCount, int lineStart, int
    lineCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#addTextLayout

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    layout : Optional[QTextLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    selectionStart : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    selectionCount : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    lineStart : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    lineCount : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QSGTextNode::addTextLayout(QPointF position, QTextLayout *layout,
    #      int selectionStart, int selectionCount, int lineStart, int
    #      lineCount)
    self._needText('layout', layout, 'QTextLayout')
    self.uglySide.call(
        'ritual_ZN11QSGTextNode13addTextLayoutE7QPointFP11QTextLayoutiiii',
        self._valueOf(position), self._addressOf(layout), selectionStart,
        selectionCount, lineStart, lineCount,
    )

  @overload(QPointF, QTextDocument)
  @overload(QPointF, NoneType)
  @overload(QPointF, QTextDocument, int)
  @overload(QPointF, NoneType, int)
  @overload(QPointF, QTextDocument, int, int)
  @overload(QPointF, NoneType, int, int)
  def addTextDocument(
      self,
      position: QPointF,
      document: Optional[QTextDocument],
      selectionStart: int = -1,
      selectionCount: int = -1,
  ) -> None:
    """
    Calls Qt's 'void QSGTextNode::addTextDocument(QPointF position,
    QTextDocument *document, int selectionStart, int selectionCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html#addTextDocument

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    document : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    selectionStart : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    selectionCount : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QSGTextNode::addTextDocument(QPointF position, QTextDocument
    #      *document, int selectionStart, int selectionCount)
    self._needText('document', document, 'QTextDocument')
    self.uglySide.call(
        'ritual_ZN11QSGTextNode15addTextDocumentE7QPointFP13QTextDocumentii',
        self._valueOf(position), self._addressOf(document), selectionStart,
        selectionCount,
    )

  @overload(QPointF, QTextLayout, int, int, int, int)
  @overload(QPointF, NoneType, int, int, int, int)
  @AbstractCute
  def doAddTextLayout(
      self,
      position: QPointF,
      layout: Optional[QTextLayout],
      selectionStart: int,
      selectionCount: int,
      lineStart: int,
      lineCount: int,
  ) -> None:
    """
    Qt's 'void QSGTextNode::doAddTextLayout(QPointF position, QTextLayout
    *layout, int selectionStart, int selectionCount, int lineStart, int
    lineCount)', an abstract method Qt keeps private: a class built on
    QSGTextNode writes it, and Qt calls what it wrote from
    'addTextLayout', which hands it every argument, Qt's defaults filled
    in. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten. Written by hand on 2026-12-12.

    Qt keeps no function of its own here, and none to be called from
    outside the class: 'addTextLayout' is the one to call.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html

    Parameters
    ----------

    position : QPointF
      Where the text goes, a cute QPointF standing on Qt's own for the call
      alone; a copy of it is kept, never the QPointF itself.

    layout : Optional[QTextLayout]
      The cute QTextLayout standing for the layout Qt hands; None where Qt
      hands none.

    selectionStart : int
      Where the selection starts, -1 for none.

    selectionCount : int
      How long the selection is, -1 for none.

    lineStart : int
      The first line of the layout to add.

    lineCount : int
      How many lines to add, -1 for all from 'lineStart' on.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """Qt declares 'doAddTextLayout' private: Qt alone
    calls it, on the class that wrote it, and '%s' has none of
    Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @overload(QPointF, QTextDocument, int, int)
  @overload(QPointF, NoneType, int, int)
  @AbstractCute
  def doAddTextDocument(
      self,
      position: QPointF,
      document: Optional[QTextDocument],
      selectionStart: int,
      selectionCount: int,
  ) -> None:
    """
    Qt's 'void QSGTextNode::doAddTextDocument(QPointF position,
    QTextDocument *document, int selectionStart, int selectionCount)', an
    abstract method Qt keeps private: a class built on QSGTextNode writes
    it, and Qt calls what it wrote from 'addTextDocument', which hands it
    every argument, Qt's defaults filled in. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten. Written by hand on
    2026-12-12.

    Qt keeps no function of its own here, and none to be called from
    outside the class: 'addTextDocument' is the one to call.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextnode.html

    Parameters
    ----------

    position : QPointF
      Where the text goes, a cute QPointF standing on Qt's own for the call
      alone; a copy of it is kept, never the QPointF itself.

    document : Optional[QTextDocument]
      The cute QTextDocument standing for the document Qt hands; None
      where Qt hands none.

    selectionStart : int
      Where the selection starts, -1 for none.

    selectionCount : int
      How long the selection is, -1 for none.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """Qt declares 'doAddTextDocument' private: Qt alone
    calls it, on the class that wrote it, and '%s' has none of
    Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))
