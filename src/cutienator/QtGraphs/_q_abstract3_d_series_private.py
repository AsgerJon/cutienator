"""
QAbstract3DSeriesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qabstract3dseries_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstract3DSeriesPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QAbstract3DSeries, QGraphsTheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QColor, QQuaternion
  from . import QAbstractDataProxy, QQuickGraphsItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractDataProxy = WAIT['QtGraphs:QAbstractDataProxy']
  QColor = WAIT['QColor']
  QQuaternion = WAIT['QQuaternion']
  QQuickGraphsItem = WAIT['QQuickGraphsItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstract3DSeriesPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstract3DSeriesPrivate: a plain Python object
  standing in front of one C++ QAbstract3DSeriesPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAbstract3DSeriesPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstract3DSeriesPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'dataProxy',
  'setDataProxy', 'setGraph', 'connectGraphAndProxy', 'createItemLabel',
  'setItemLabelFormat', 'setVisible', 'setMesh', 'setMeshSmooth',
  'setMeshRotation', 'setUserDefinedMesh', 'setColorStyle', 'setBaseColor',
  'setSingleHighlightColor', 'setMultiHighlightColor', 'setName',
  'resetToTheme', 'itemLabel', 'markItemLabelDirty', 'itemLabelDirty',
  'setItemLabelVisible', 'isUsingGradient', 'setLightingMode'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstract3DSeriesPrivate that Python can read are attributes, 23 in all:
  'm_changeTracker', 'm_themeTracker', 'm_type', 'm_itemLabelFormat',
  'm_dataProxy', 'm_visible', 'm_graph', 'm_mesh', 'm_meshSmooth',
  'm_meshRotation', 'm_userDefinedMesh', 'm_colorStyle', 'm_baseColor',
  'm_baseGradient', 'm_singleHighlightColor', 'm_singleHighlightGradient',
  'm_multiHighlightColor', 'm_multiHighlightGradient', 'm_name',
  'm_itemLabel', 'm_itemLabelDirty', 'm_itemLabelVisible', 'm_lightingMode';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstract3DSeries *QAbstract3DSeriesPrivate::q_func() const':
    takes in Python what 'QAbstract3DSeries
    *QAbstract3DSeriesPrivate::q_func()' takes.
  - Qt's 'QAbstract3DSeriesPrivate::~QAbstract3DSeriesPrivate()': the
    destructor: Python never removes a C++ QAbstract3DSeriesPrivate.

  What has no ritual
  ------------------

  3 of the 30 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QAbstract3DSeriesPrivate is created at the first use, not by
    'QAbstract3DSeriesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstract3DSeriesPrivate.
  - Each name of Qt's QAbstract3DSeriesPrivate that has no cute function yet,
    'setBaseGradient', 'setMultiHighlightGradient',
    'setSingleHighlightGradient', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DSeriesPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  What C++ makes a QAbstract3DSeriesPrivate of, unasked, where a
  #  QAbstract3DSeriesPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QAbstract3DSeriesPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstract3DSeries.SeriesType',)

  #  A C++ QAbstract3DSeriesPrivate Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstract3DSeriesPrivate'

  #  The functions Qt calls itself that QAbstract3DSeriesPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setDataProxy': (
          ('_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractDataPro'
           'xy',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstractDataProxy'),
           )),
      ),
      'setGraph': (
          ('_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QQuickGraphsItem'),
           )),
      ),
      'connectGraphAndProxy': (
          ('_ZN24QAbstract3DSeriesPrivate20connectGraphAndProxyEP16QQuickGr'
           'aphsItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QQuickGraphsItem'),
           )),
      ),
      'createItemLabel': (
          ('_ZN24QAbstract3DSeriesPrivate15createItemLabelEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DSeriesPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_themeTracker = Field()
  m_type = Field()
  m_itemLabelFormat = Field()
  m_dataProxy = Field()
  m_visible = Field()
  m_graph = Field()
  m_mesh = Field()
  m_meshSmooth = Field()
  m_meshRotation = Field()
  m_userDefinedMesh = Field()
  m_colorStyle = Field()
  m_baseColor = Field()
  m_baseGradient = Field()
  m_singleHighlightColor = Field()
  m_singleHighlightGradient = Field()
  m_multiHighlightColor = Field()
  m_multiHighlightGradient = Field()
  m_name = Field()
  m_itemLabel = Field()
  m_itemLabelDirty = Field()
  m_itemLabelVisible = Field()
  m_lightingMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> QAbstract3DSeriesChangeBitField:
    """
    Reads Qt's data member 'QAbstract3DSeriesChangeBitField
    QAbstract3DSeriesPrivate::m_changeTracker' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAbstract3DSeriesChangeBitField
    #      QAbstract3DSeriesPrivate::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate15m_changeTracker',
    )
    from . import QAbstract3DSeriesChangeBitField
    return QAbstract3DSeriesChangeBitField._cuteInside(address, self)

  @m_themeTracker.GET
  def _getM_themeTracker(self) -> QAbstract3DSeriesThemeOverrideBitField:
    """
    Reads Qt's data member 'QAbstract3DSeriesThemeOverrideBitField
    QAbstract3DSeriesPrivate::m_themeTracker' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAbstract3DSeriesThemeOverrideBitField
    #      QAbstract3DSeriesPrivate::m_themeTracker
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate14m_themeTracker',
    )
    from . import QAbstract3DSeriesThemeOverrideBitField
    return QAbstract3DSeriesThemeOverrideBitField._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> QAbstract3DSeries.SeriesType:
    """
    Reads Qt's data member 'QAbstract3DSeries::SeriesType
    QAbstract3DSeriesPrivate::m_type'.
    """
    #  reads the data member QAbstract3DSeries::SeriesType
    #      QAbstract3DSeriesPrivate::m_type
    return QAbstract3DSeries.SeriesType(self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate6m_type',
    ))

  @m_itemLabelFormat.GET
  def _getM_itemLabelFormat(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstract3DSeriesPrivate::m_itemLabelFormat'.
    """
    #  reads the data member QString
    #      QAbstract3DSeriesPrivate::m_itemLabelFormat
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate17m_itemLabelFormat',
    )

  @m_dataProxy.GET
  def _getM_dataProxy(self) -> Optional[QAbstractDataProxy]:
    """
    Reads Qt's data member 'QAbstractDataProxy *
    QAbstract3DSeriesPrivate::m_dataProxy'.
    """
    #  reads the data member QAbstractDataProxy *
    #      QAbstract3DSeriesPrivate::m_dataProxy
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate11m_dataProxy',
    )
    from . import QAbstractDataProxy
    return QAbstractDataProxy._cuteAt(address)

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DSeriesPrivate::m_visible'.
    """
    #  reads the data member bool QAbstract3DSeriesPrivate::m_visible
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate9m_visible',
    )

  @m_graph.GET
  def _getM_graph(self) -> Optional[QQuickGraphsItem]:
    """
    Reads Qt's data member 'QQuickGraphsItem *
    QAbstract3DSeriesPrivate::m_graph'.
    """
    #  reads the data member QQuickGraphsItem *
    #      QAbstract3DSeriesPrivate::m_graph
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate7m_graph',
    )
    from . import QQuickGraphsItem
    return QQuickGraphsItem._cuteAt(address)

  @m_mesh.GET
  def _getM_mesh(self) -> QAbstract3DSeries.Mesh:
    """
    Reads Qt's data member 'QAbstract3DSeries::Mesh
    QAbstract3DSeriesPrivate::m_mesh'.
    """
    #  reads the data member QAbstract3DSeries::Mesh
    #      QAbstract3DSeriesPrivate::m_mesh
    return QAbstract3DSeries.Mesh(self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate6m_mesh',
    ))

  @m_meshSmooth.GET
  def _getM_meshSmooth(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DSeriesPrivate::m_meshSmooth'.
    """
    #  reads the data member bool QAbstract3DSeriesPrivate::m_meshSmooth
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate12m_meshSmooth',
    )

  @m_meshRotation.GET
  def _getM_meshRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    QAbstract3DSeriesPrivate::m_meshRotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      QAbstract3DSeriesPrivate::m_meshRotation
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate14m_meshRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_userDefinedMesh.GET
  def _getM_userDefinedMesh(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstract3DSeriesPrivate::m_userDefinedMesh'.
    """
    #  reads the data member QString
    #      QAbstract3DSeriesPrivate::m_userDefinedMesh
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate17m_userDefinedMesh',
    )

  @m_colorStyle.GET
  def _getM_colorStyle(self) -> QGraphsTheme.ColorStyle:
    """
    Reads Qt's data member 'QGraphsTheme::ColorStyle
    QAbstract3DSeriesPrivate::m_colorStyle'.
    """
    #  reads the data member QGraphsTheme::ColorStyle
    #      QAbstract3DSeriesPrivate::m_colorStyle
    return QGraphsTheme.ColorStyle(self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate12m_colorStyle',
    ))

  @m_baseColor.GET
  def _getM_baseColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QAbstract3DSeriesPrivate::m_baseColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstract3DSeriesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QAbstract3DSeriesPrivate::m_baseColor
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate11m_baseColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_baseGradient.GET
  def _getM_baseGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_baseGradient' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_baseGradient
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate14m_baseGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_singleHighlightColor.GET
  def _getM_singleHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QAbstract3DSeriesPrivate::m_singleHighlightColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QAbstract3DSeriesPrivate::m_singleHighlightColor
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate22m_singleHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_singleHighlightGradient.GET
  def _getM_singleHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_singleHighlightGradient' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstract3DSeriesPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_singleHighlightGradient
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate25m_singleHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_multiHighlightColor.GET
  def _getM_multiHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QAbstract3DSeriesPrivate::m_multiHighlightColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstract3DSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QAbstract3DSeriesPrivate::m_multiHighlightColor
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate21m_multiHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_multiHighlightGradient.GET
  def _getM_multiHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_multiHighlightGradient' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstract3DSeriesPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_multiHighlightGradient
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate24m_multiHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QAbstract3DSeriesPrivate::m_name'.
    """
    #  reads the data member QString QAbstract3DSeriesPrivate::m_name
    return self.uglySide.call('ritual_get_24QAbstract3DSeriesPrivate6m_name')

  @m_itemLabel.GET
  def _getM_itemLabel(self) -> str:
    """
    Reads Qt's data member 'QString QAbstract3DSeriesPrivate::m_itemLabel'.
    """
    #  reads the data member QString QAbstract3DSeriesPrivate::m_itemLabel
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate11m_itemLabel',
    )

  @m_itemLabelDirty.GET
  def _getM_itemLabelDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DSeriesPrivate::m_itemLabelDirty'.
    """
    #  reads the data member bool QAbstract3DSeriesPrivate::m_itemLabelDirty
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate16m_itemLabelDirty',
    )

  @m_itemLabelVisible.GET
  def _getM_itemLabelVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesPrivate::m_itemLabelVisible'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesPrivate::m_itemLabelVisible
    return self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate18m_itemLabelVisible',
    )

  @m_lightingMode.GET
  def _getM_lightingMode(self) -> QAbstract3DSeries.LightingMode:
    """
    Reads Qt's data member 'QAbstract3DSeries::LightingMode
    QAbstract3DSeriesPrivate::m_lightingMode'.
    """
    #  reads the data member QAbstract3DSeries::LightingMode
    #      QAbstract3DSeriesPrivate::m_lightingMode
    return QAbstract3DSeries.LightingMode(self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate14m_lightingMode',
    ))

  def dataProxy(self) -> Optional[QAbstractDataProxy]:
    """
    Calls Qt's 'QAbstractDataProxy *QAbstract3DSeriesPrivate::dataProxy()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#dataProxy

    Returns
    -------

    Optional[QAbstractDataProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractDataProxy *QAbstract3DSeriesPrivate::dataProxy() const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstract3DSeriesPrivate9dataProxyEv',
    )
    from . import QAbstractDataProxy
    return QAbstractDataProxy._cuteAt(address)

  def itemLabelDirty(self) -> bool:
    """
    Calls Qt's 'bool QAbstract3DSeriesPrivate::itemLabelDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#itemLabelDirty
    """
    #  bool QAbstract3DSeriesPrivate::itemLabelDirty() const
    return self.uglySide.call(
        'ritual_ZNK24QAbstract3DSeriesPrivate14itemLabelDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(
      self,
      value: QAbstract3DSeriesChangeBitField,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeriesChangeBitField
    QAbstract3DSeriesPrivate::m_changeTracker'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstract3DSeriesChangeBitField
    if not isinstance(value, QAbstract3DSeriesChangeBitField):
      raise TypeException(
          'm_changeTracker', value, QAbstract3DSeriesChangeBitField)
    #  writes the data member QAbstract3DSeriesChangeBitField
    #      QAbstract3DSeriesPrivate::m_changeTracker
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate15m_changeTracker',
        self._valueOf(value),
    )

  @m_themeTracker.SET
  def _setM_themeTracker(
      self,
      value: QAbstract3DSeriesThemeOverrideBitField,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeriesThemeOverrideBitField
    QAbstract3DSeriesPrivate::m_themeTracker'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstract3DSeriesThemeOverrideBitField
    if not isinstance(value, QAbstract3DSeriesThemeOverrideBitField):
      raise TypeException(
          'm_themeTracker', value, QAbstract3DSeriesThemeOverrideBitField)
    #  writes the data member QAbstract3DSeriesThemeOverrideBitField
    #      QAbstract3DSeriesPrivate::m_themeTracker
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate14m_themeTracker',
        self._valueOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: QAbstract3DSeries.SeriesType) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::SeriesType
    QAbstract3DSeriesPrivate::m_type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.SeriesType):
      raise TypeException('m_type', value, QAbstract3DSeries.SeriesType)
    #  writes the data member QAbstract3DSeries::SeriesType
    #      QAbstract3DSeriesPrivate::m_type
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate6m_type', value.value,
    )

  @m_itemLabelFormat.SET
  def _setM_itemLabelFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstract3DSeriesPrivate::m_itemLabelFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_itemLabelFormat', value, str)
    #  writes the data member QString
    #      QAbstract3DSeriesPrivate::m_itemLabelFormat
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate17m_itemLabelFormat', value,
    )

  @m_dataProxy.SET
  def _setM_dataProxy(self, value: QAbstractDataProxy) -> None:
    """
    Writes Qt's data member 'QAbstractDataProxy *
    QAbstract3DSeriesPrivate::m_dataProxy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractDataProxy
    if not isinstance(value, (QAbstractDataProxy, NoneType)):
      raise TypeException('m_dataProxy', value, QAbstractDataProxy, NoneType)
    #  writes the data member QAbstractDataProxy *
    #      QAbstract3DSeriesPrivate::m_dataProxy
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate11m_dataProxy',
        self._addressOf(value),
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DSeriesPrivate::m_visible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QAbstract3DSeriesPrivate::m_visible
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate9m_visible', value,
    )

  @m_graph.SET
  def _setM_graph(self, value: QQuickGraphsItem) -> None:
    """
    Writes Qt's data member 'QQuickGraphsItem *
    QAbstract3DSeriesPrivate::m_graph'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickGraphsItem
    if not isinstance(value, (QQuickGraphsItem, NoneType)):
      raise TypeException('m_graph', value, QQuickGraphsItem, NoneType)
    #  writes the data member QQuickGraphsItem *
    #      QAbstract3DSeriesPrivate::m_graph
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate7m_graph',
        self._addressOf(value),
    )

  @m_mesh.SET
  def _setM_mesh(self, value: QAbstract3DSeries.Mesh) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::Mesh
    QAbstract3DSeriesPrivate::m_mesh'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.Mesh):
      raise TypeException('m_mesh', value, QAbstract3DSeries.Mesh)
    #  writes the data member QAbstract3DSeries::Mesh
    #      QAbstract3DSeriesPrivate::m_mesh
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate6m_mesh', value.value,
    )

  @m_meshSmooth.SET
  def _setM_meshSmooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DSeriesPrivate::m_meshSmooth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_meshSmooth', value, bool)
    #  writes the data member bool QAbstract3DSeriesPrivate::m_meshSmooth
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate12m_meshSmooth', value,
    )

  @m_meshRotation.SET
  def _setM_meshRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    QAbstract3DSeriesPrivate::m_meshRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_meshRotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      QAbstract3DSeriesPrivate::m_meshRotation
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate14m_meshRotation',
        self._valueOf(value),
    )

  @m_userDefinedMesh.SET
  def _setM_userDefinedMesh(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstract3DSeriesPrivate::m_userDefinedMesh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_userDefinedMesh', value, str)
    #  writes the data member QString
    #      QAbstract3DSeriesPrivate::m_userDefinedMesh
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate17m_userDefinedMesh', value,
    )

  @m_colorStyle.SET
  def _setM_colorStyle(self, value: QGraphsTheme.ColorStyle) -> None:
    """
    Writes Qt's data member 'QGraphsTheme::ColorStyle
    QAbstract3DSeriesPrivate::m_colorStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsTheme.ColorStyle):
      raise TypeException('m_colorStyle', value, QGraphsTheme.ColorStyle)
    #  writes the data member QGraphsTheme::ColorStyle
    #      QAbstract3DSeriesPrivate::m_colorStyle
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate12m_colorStyle', value.value,
    )

  @m_baseColor.SET
  def _setM_baseColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QAbstract3DSeriesPrivate::m_baseColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_baseColor', value, QColor)
    #  writes the data member QColor QAbstract3DSeriesPrivate::m_baseColor
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate11m_baseColor',
        self._valueOf(value),
    )

  @m_baseGradient.SET
  def _setM_baseGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_baseGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException('m_baseGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_baseGradient
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate14m_baseGradient',
        self._valueOf(value),
    )

  @m_singleHighlightColor.SET
  def _setM_singleHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QAbstract3DSeriesPrivate::m_singleHighlightColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_singleHighlightColor', value, QColor)
    #  writes the data member QColor
    #      QAbstract3DSeriesPrivate::m_singleHighlightColor
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate22m_singleHighlightColor',
        self._valueOf(value),
    )

  @m_singleHighlightGradient.SET
  def _setM_singleHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_singleHighlightGradient'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_singleHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_singleHighlightGradient
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate25m_singleHighlightGradient',
        self._valueOf(value),
    )

  @m_multiHighlightColor.SET
  def _setM_multiHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QAbstract3DSeriesPrivate::m_multiHighlightColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_multiHighlightColor', value, QColor)
    #  writes the data member QColor
    #      QAbstract3DSeriesPrivate::m_multiHighlightColor
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate21m_multiHighlightColor',
        self._valueOf(value),
    )

  @m_multiHighlightGradient.SET
  def _setM_multiHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QAbstract3DSeriesPrivate::m_multiHighlightGradient'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException('m_multiHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QAbstract3DSeriesPrivate::m_multiHighlightGradient
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate24m_multiHighlightGradient',
        self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstract3DSeriesPrivate::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QAbstract3DSeriesPrivate::m_name
    self.uglySide.call('ritual_set_24QAbstract3DSeriesPrivate6m_name', value)

  @m_itemLabel.SET
  def _setM_itemLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstract3DSeriesPrivate::m_itemLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_itemLabel', value, str)
    #  writes the data member QString QAbstract3DSeriesPrivate::m_itemLabel
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate11m_itemLabel', value,
    )

  @m_itemLabelDirty.SET
  def _setM_itemLabelDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesPrivate::m_itemLabelDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_itemLabelDirty', value, bool)
    #  writes the data member bool QAbstract3DSeriesPrivate::m_itemLabelDirty
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate16m_itemLabelDirty', value,
    )

  @m_itemLabelVisible.SET
  def _setM_itemLabelVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesPrivate::m_itemLabelVisible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_itemLabelVisible', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesPrivate::m_itemLabelVisible
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate18m_itemLabelVisible', value,
    )

  @m_lightingMode.SET
  def _setM_lightingMode(
      self,
      value: QAbstract3DSeries.LightingMode,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::LightingMode
    QAbstract3DSeriesPrivate::m_lightingMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.LightingMode):
      raise TypeException(
          'm_lightingMode', value, QAbstract3DSeries.LightingMode)
    #  writes the data member QAbstract3DSeries::LightingMode
    #      QAbstract3DSeriesPrivate::m_lightingMode
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate14m_lightingMode', value.value,
    )

  @overload(QAbstractDataProxy)
  @overload(NoneType)
  def setDataProxy(self, proxy: Optional[QAbstractDataProxy]) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setDataProxy

    Parameters
    ----------

    proxy : Optional[QAbstractDataProxy]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DSeriesPrivate::setDataProxy(QAbstractDataProxy *proxy)
    ritual = (
        'ritual_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstractData'
        'Proxy')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstract3DSeriesPrivate12setDataProxyEP18QAbstra'
          'ctDataProxy')
    self.uglySide.call(ritual, self._addressOf(proxy))

  @overload(QQuickGraphsItem)
  @overload(NoneType)
  def setGraph(self, graph: Optional[QQuickGraphsItem]) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem
    *graph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setGraph

    Parameters
    ----------

    graph : Optional[QQuickGraphsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DSeriesPrivate::setGraph(QQuickGraphsItem *graph)
    ritual = (
        'ritual_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphsItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstract3DSeriesPrivate8setGraphEP16QQuickGraphs'
          'Item')
    self.uglySide.call(ritual, self._addressOf(graph))

  @overload(str)
  def setItemLabelFormat(self, format: str) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setItemLabelFormat(const
    QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setItemLabelFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstract3DSeriesPrivate::setItemLabelFormat(const QString
    #      &format)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate18setItemLabelFormatERK7QString',
        format,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QAbstract3DSeriesPrivate::setVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate10setVisibleEb', visible,
    )

  @overload(QAbstract3DSeries.Mesh)
  def setMesh(self, mesh: QAbstract3DSeries.Mesh) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setMesh(QAbstract3DSeries::Mesh mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setMesh

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.
    """
    #  void QAbstract3DSeriesPrivate::setMesh(QAbstract3DSeries::Mesh mesh)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate7setMeshEN17QAbstract3DSeries4M'
        'eshE',
        mesh.value,
    )

  @overload(bool)
  def setMeshSmooth(self, enable: bool) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setMeshSmooth(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setMeshSmooth

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QAbstract3DSeriesPrivate::setMeshSmooth(bool enable)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate13setMeshSmoothEb', enable,
    )

  @overload(QQuaternion)
  def setMeshRotation(self, rotation: QQuaternion) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setMeshRotation(const
    QQuaternion &rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setMeshRotation

    Parameters
    ----------

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QAbstract3DSeriesPrivate::setMeshRotation(const QQuaternion
    #      &rotation)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate15setMeshRotationERK11QQuaterni'
        'on',
        self._valueOf(rotation),
    )

  @overload(str)
  def setUserDefinedMesh(self, meshFile: str) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setUserDefinedMesh(const
    QString &meshFile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setUserDefinedMesh

    Parameters
    ----------

    meshFile : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstract3DSeriesPrivate::setUserDefinedMesh(const QString
    #      &meshFile)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate18setUserDefinedMeshERK7QString',
        meshFile,
    )

  @overload(QGraphsTheme.ColorStyle)
  def setColorStyle(self, style: QGraphsTheme.ColorStyle) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setColorStyle(QGraphsTheme::ColorStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setColorStyle

    Parameters
    ----------

    style : QGraphsTheme.ColorStyle
      Passed on as its number.
    """
    #  void QAbstract3DSeriesPrivate::setColorStyle(QGraphsTheme::ColorStyle
    #      style)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate13setColorStyleEN12QGraphsTheme'
        '10ColorStyleE',
        style.value,
    )

  @overload(QColor)
  def setBaseColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setBaseColor(QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setBaseColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setBaseColor(QColor color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate12setBaseColorE6QColor',
        self._valueOf(color),
    )

  @overload(QColor)
  def setSingleHighlightColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setSingleHighlightColor(QColor
    color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setSingleHighlightColor(QColor color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorE6QCol'
        'or',
        self._valueOf(color),
    )

  @overload(QColor)
  def setMultiHighlightColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setMultiHighlightColor(QColor
    color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setMultiHighlightColor(QColor color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorE6QColo'
        'r',
        self._valueOf(color),
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstract3DSeriesPrivate::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate7setNameERK7QString', name,
    )

  @overload(bool)
  def setItemLabelVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setItemLabelVisible(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setItemLabelVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QAbstract3DSeriesPrivate::setItemLabelVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate19setItemLabelVisibleEb',
        visible,
    )

  @overload(QAbstract3DSeries.LightingMode)
  def setLightingMode(self, mode: QAbstract3DSeries.LightingMode) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setLightingMode(QAbstract3DSeries::LightingMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setLightingMode

    Parameters
    ----------

    mode : QAbstract3DSeries.LightingMode
      Passed on as its number.
    """
    #  void QAbstract3DSeriesPrivate::setLightingMode(QAbstract3DSeries::
    #      LightingMode mode)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate15setLightingModeEN17QAbstract3'
        'DSeries12LightingModeE',
        mode.value,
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

  @overload(QAbstract3DSeries.SeriesType)
  def __init__(self, type: QAbstract3DSeries.SeriesType) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries::
    SeriesType type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    type : QAbstract3DSeries.SeriesType
      Passed on as its number.
    """
    #  QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(
    #      QAbstract3DSeries::SeriesType type)
    self._noteCreation(QAbstract3DSeriesPrivate, lambda: Rituals.call(
        'ritual_ZN24QAbstract3DSeriesPrivateC1EN17QAbstract3DSeries10Series'
        'TypeE',
        type.value,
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

  def q_func(self) -> Optional[QAbstract3DSeries]:
    """
    Calls Qt's 'QAbstract3DSeries *QAbstract3DSeriesPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#q_func

    Returns
    -------

    Optional[QAbstract3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DSeries *QAbstract3DSeriesPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate6q_funcEv',
    )
    return QAbstract3DSeries._cuteAt(address)

  @overload(QQuickGraphsItem)
  @overload(NoneType)
  def connectGraphAndProxy(
      self,
      newGraph: Optional[QQuickGraphsItem],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::connectGraphAndProxy(QQuickGraphsItem
    *newGraph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#connectGraphAndProxy

    Parameters
    ----------

    newGraph : Optional[QQuickGraphsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DSeriesPrivate::connectGraphAndProxy(QQuickGraphsItem
    #      *newGraph)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate20connectGraphAndProxyEP16QQuic'
        'kGraphsItem',
        self._addressOf(newGraph),
    )

  def createItemLabel(self) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::createItemLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#createItemLabel
    """
    #  void QAbstract3DSeriesPrivate::createItemLabel()
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate15createItemLabelEv',
    )

  @overload(QGraphsTheme, int, bool)
  def resetToTheme(
      self,
      theme: QGraphsTheme,
      seriesIndex: int,
      force: bool,
  ) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::resetToTheme(const
    QGraphsTheme &theme, qsizetype seriesIndex, bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#resetToTheme

    Parameters
    ----------

    theme : QGraphsTheme
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    seriesIndex : int
      Passed on as it is.

    force : bool
      Passed on as it is.
    """
    #  void QAbstract3DSeriesPrivate::resetToTheme(const QGraphsTheme &theme,
    #      qsizetype seriesIndex, bool force)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate12resetToThemeERK12QGraphsTheme'
        'xb',
        self._addressOf(theme), seriesIndex, force,
    )

  def itemLabel(self) -> str:
    """
    Calls Qt's 'QString QAbstract3DSeriesPrivate::itemLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#itemLabel

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstract3DSeriesPrivate::itemLabel()
    return self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate9itemLabelEv',
    )

  def markItemLabelDirty(self) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::markItemLabelDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#markItemLabelDirty
    """
    #  void QAbstract3DSeriesPrivate::markItemLabelDirty()
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate18markItemLabelDirtyEv',
    )

  def isUsingGradient(self) -> bool:
    """
    Calls Qt's 'bool QAbstract3DSeriesPrivate::isUsingGradient()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#isUsingGradient
    """
    #  bool QAbstract3DSeriesPrivate::isUsingGradient()
    return self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate15isUsingGradientEv',
    )

  @staticmethod
  def setBaseGradient(*__, **_) -> Never:
    """
    Qt's 'void QAbstract3DSeriesPrivate::setBaseGradient(const
    QLinearGradient &gradient)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'Utils'.
    """
    raise NotImplementedError(
        "'QAbstract3DSeriesPrivate.setBaseGradient' has no cute function "
        "yet. Qt's 'void QAbstract3DSeriesPrivate::setBaseGradient(const "
        "QLinearGradient &gradient)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'Utils'.")

  @staticmethod
  def setMultiHighlightGradient(*__, **_) -> Never:
    """
    Qt's 'void QAbstract3DSeriesPrivate::setMultiHighlightGradient(const
    QLinearGradient &gradient)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'Utils'.
    """
    raise NotImplementedError(
        "'QAbstract3DSeriesPrivate.setMultiHighlightGradient' has no cute "
        "function yet. Qt's 'void "
        "QAbstract3DSeriesPrivate::setMultiHighlightGradient(const "
        "QLinearGradient &gradient)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'Utils'.")

  @staticmethod
  def setSingleHighlightGradient(*__, **_) -> Never:
    """
    Qt's 'void QAbstract3DSeriesPrivate::setSingleHighlightGradient(const
    QLinearGradient &gradient)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'Utils'.
    """
    raise NotImplementedError(
        "'QAbstract3DSeriesPrivate.setSingleHighlightGradient' has no cute "
        "function yet. Qt's 'void "
        "QAbstract3DSeriesPrivate::setSingleHighlightGradient(const "
        "QLinearGradient &gradient)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'Utils'.")
