"""
QAbstract3DSeriesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qabstract3dseries_p.h,
#  Qt 6.12.0. Changes made here are lost.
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
from ..QtCore import QObject
from . import Q3DTheme, QAbstract3DSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QLinearGradient, QQuaternion
  from . import Abstract3DController, QAbstractDataProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Abstract3DController = WAIT['Abstract3DController']
  QAbstractDataProxy = WAIT['QtDataVisualization:QAbstractDataProxy']
  QColor = WAIT['QColor']
  QLinearGradient = WAIT['QLinearGradient']
  QQuaternion = WAIT['QQuaternion']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstract3DSeriesPrivate(QObject):
  """
  The cute side of Qt's QAbstract3DSeriesPrivate: a plain Python object
  standing in front of one C++ QAbstract3DSeriesPrivate.

  It is built on the cute 'QObject', as Qt's QAbstract3DSeriesPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstract3DSeriesPrivate that has a ritual and that
  Python can call so far, 25 names in all: 'metaObject', 'dataProxy',
  'setDataProxy', 'setController', 'connectControllerAndProxy',
  'createItemLabel', 'setItemLabelFormat', 'setVisible', 'setMesh',
  'setMeshSmooth', 'setMeshRotation', 'setUserDefinedMesh', 'setColorStyle',
  'setBaseColor', 'setBaseGradient', 'setSingleHighlightColor',
  'setSingleHighlightGradient', 'setMultiHighlightColor',
  'setMultiHighlightGradient', 'setName', 'resetToTheme', 'itemLabel',
  'markItemLabelDirty', 'itemLabelDirty', 'setItemLabelVisible'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QAbstract3DSeriesPrivate that Python can
  read are attributes, 23 in all: 'm_changeTracker', 'm_themeTracker',
  'q_ptr', 'm_type', 'm_itemLabelFormat', 'm_dataProxy', 'm_visible',
  'm_controller', 'm_mesh', 'm_meshSmooth', 'm_meshRotation',
  'm_userDefinedMesh', 'm_colorStyle', 'm_baseColor', 'm_baseGradient',
  'm_singleHighlightColor', 'm_singleHighlightGradient',
  'm_multiHighlightColor', 'm_multiHighlightGradient', 'm_name',
  'm_itemLabel', 'm_itemLabelDirty', 'm_itemLabelVisible'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstract3DSeriesPrivate::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstract3DSeriesPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstract3DSeriesPrivate::~QAbstract3DSeriesPrivate()': the
    destructor: Python never removes a C++ QAbstract3DSeriesPrivate.

  What has no ritual
  ------------------

  4 of the 32 functions Qt declares: 2 not a gap; 2 leans on
  'QAbstract3DSeriesPrivate.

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
  - Qt tells when it has removed the C++ QAbstract3DSeriesPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstract3DSeriesPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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
  __qt_part__ = 'QtDataVisualization'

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
               ('address', 'address',
                'QtDataVisualization:QAbstractDataProxy'),
           )),
      ),
      'setController': (
          ('_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DContr'
           'oller',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:Abstract3DController'),
           )),
      ),
      'connectControllerAndProxy': (
          ('_ZN24QAbstract3DSeriesPrivate25connectControllerAndProxyEP20Abs'
           'tract3DController',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:Abstract3DController'),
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
  q_ptr = Field()
  m_type = Field()
  m_itemLabelFormat = Field()
  m_dataProxy = Field()
  m_visible = Field()
  m_controller = Field()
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

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QAbstract3DSeries *
    QAbstract3DSeriesPrivate::q_ptr'.
    """
    #  reads the data member QAbstract3DSeries *
    #      QAbstract3DSeriesPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate5q_ptr',
    )
    return QAbstract3DSeries._cuteAt(address)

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

  @m_controller.GET
  def _getM_controller(self) -> Optional[Abstract3DController]:
    """
    Reads Qt's data member 'Abstract3DController *
    QAbstract3DSeriesPrivate::m_controller'.
    """
    #  reads the data member Abstract3DController *
    #      QAbstract3DSeriesPrivate::m_controller
    address = self.uglySide.call(
        'ritual_get_24QAbstract3DSeriesPrivate12m_controller',
    )
    from . import Abstract3DController
    return Abstract3DController._cuteAt(address)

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
  def _getM_colorStyle(self) -> Q3DTheme.ColorStyle:
    """
    Reads Qt's data member 'Q3DTheme::ColorStyle
    QAbstract3DSeriesPrivate::m_colorStyle'.
    """
    #  reads the data member Q3DTheme::ColorStyle
    #      QAbstract3DSeriesPrivate::m_colorStyle
    return Q3DTheme.ColorStyle(self.uglySide.call(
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstract3DSeriesPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstract3DSeriesPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstract3DSeriesPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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

  @q_ptr.SET
  def _setQ_ptr(self, value: QAbstract3DSeries) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries *
    QAbstract3DSeriesPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DSeries, NoneType)):
      raise TypeException('q_ptr', value, QAbstract3DSeries, NoneType)
    #  writes the data member QAbstract3DSeries *
    #      QAbstract3DSeriesPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate5q_ptr',
        self._addressOf(value),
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

  @m_controller.SET
  def _setM_controller(self, value: Abstract3DController) -> None:
    """
    Writes Qt's data member 'Abstract3DController *
    QAbstract3DSeriesPrivate::m_controller'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import Abstract3DController
    if not isinstance(value, (Abstract3DController, NoneType)):
      raise TypeException(
          'm_controller', value, Abstract3DController, NoneType)
    #  writes the data member Abstract3DController *
    #      QAbstract3DSeriesPrivate::m_controller
    self.uglySide.call(
        'ritual_set_24QAbstract3DSeriesPrivate12m_controller',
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
  def _setM_colorStyle(self, value: Q3DTheme.ColorStyle) -> None:
    """
    Writes Qt's data member 'Q3DTheme::ColorStyle
    QAbstract3DSeriesPrivate::m_colorStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Q3DTheme.ColorStyle):
      raise TypeException('m_colorStyle', value, Q3DTheme.ColorStyle)
    #  writes the data member Q3DTheme::ColorStyle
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

  @overload(Abstract3DController)
  @overload(NoneType)
  def setController(
      self,
      controller: Optional[Abstract3DController],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setController(Abstract3DController
    *controller)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setController

    Parameters
    ----------

    controller : Optional[Abstract3DController]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DSeriesPrivate::setController(Abstract3DController
    #      *controller)
    ritual = (
        'ritual_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstract3DCo'
        'ntroller')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstract3DSeriesPrivate13setControllerEP20Abstra'
          'ct3DController')
    self.uglySide.call(ritual, self._addressOf(controller))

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

  @overload(Q3DTheme.ColorStyle)
  def setColorStyle(self, style: Q3DTheme.ColorStyle) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setColorStyle(Q3DTheme::ColorStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setColorStyle

    Parameters
    ----------

    style : Q3DTheme.ColorStyle
      Passed on as its number.
    """
    #  void QAbstract3DSeriesPrivate::setColorStyle(Q3DTheme::ColorStyle
    #      style)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate13setColorStyleEN8Q3DTheme10Col'
        'orStyleE',
        style.value,
    )

  @overload(QColor)
  def setBaseColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setBaseColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setBaseColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setBaseColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate12setBaseColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def setBaseGradient(self, gradient: QLinearGradient) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setBaseGradient(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#setBaseGradient

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void QAbstract3DSeriesPrivate::setBaseGradient(const QLinearGradient
    #      &gradient)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate15setBaseGradientERK15QLinearGr'
        'adient',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def setSingleHighlightColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setSingleHighlightColor(const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setSingleHighlightColor(const QColor
    #      &color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate23setSingleHighlightColorERK6QC'
        'olor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def setSingleHighlightGradient(self, gradient: QLinearGradient) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setSingleHighlightGradient(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void QAbstract3DSeriesPrivate::setSingleHighlightGradient(const
    #      QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate26setSingleHighlightGradientERK'
        '15QLinearGradient',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def setMultiHighlightColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::setMultiHighlightColor(const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QAbstract3DSeriesPrivate::setMultiHighlightColor(const QColor
    #      &color)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate22setMultiHighlightColorERK6QCo'
        'lor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def setMultiHighlightGradient(self, gradient: QLinearGradient) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::setMultiHighlightGradient(const QLinearGradient
    &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void QAbstract3DSeriesPrivate::setMultiHighlightGradient(const
    #      QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate25setMultiHighlightGradientERK1'
        '5QLinearGradient',
        self._valueOf(gradient),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeries *q,
    QAbstract3DSeries::SeriesType type)': leans on
    'QAbstract3DSeriesPrivate::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstract3DSeriesPrivate.__init__' has no cute function yet. Qt's "
        "'QAbstract3DSeriesPrivate::QAbstract3DSeriesPrivate(QAbstract3DSeri"
        "es *q, QAbstract3DSeries::SeriesType type)': leans on "
        "'QAbstract3DSeriesPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(Abstract3DController)
  @overload(NoneType)
  def connectControllerAndProxy(
      self,
      newController: Optional[Abstract3DController],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstract3DSeriesPrivate::connectControllerAndProxy(Abstract3DController
    *newController)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html

    Parameters
    ----------

    newController : Optional[Abstract3DController]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DSeriesPrivate::connectControllerAndProxy(
    #      Abstract3DController *newController)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate25connectControllerAndProxyEP20'
        'Abstract3DController',
        self._addressOf(newController),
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

  @overload(Q3DTheme, int, bool)
  def resetToTheme(
      self,
      theme: Q3DTheme,
      seriesIndex: int,
      force: bool,
  ) -> None:
    """
    Calls Qt's 'void QAbstract3DSeriesPrivate::resetToTheme(const Q3DTheme
    &theme, int seriesIndex, bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesprivate.html#resetToTheme

    Parameters
    ----------

    theme : Q3DTheme
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    seriesIndex : int
      Passed on as it is.

    force : bool
      Passed on as it is.
    """
    #  void QAbstract3DSeriesPrivate::resetToTheme(const Q3DTheme &theme, int
    #      seriesIndex, bool force)
    self.uglySide.call(
        'ritual_ZN24QAbstract3DSeriesPrivate12resetToThemeERK8Q3DThemeib',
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
