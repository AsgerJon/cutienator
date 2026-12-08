"""
QQuick3DMorphTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmorphtarget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DMorphTarget to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DMorphTarget(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DMorphTarget: a plain Python object standing
  in front of one C++ QQuick3DMorphTarget.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DMorphTarget is
  built on Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DMorphTarget that has a ritual and that
  Python can call so far, 12 names in all: 'metaObject', 'tr', 'weight',
  'attributes', 'setWeight', 'setAttributes', 'weightChanged',
  'attributesChanged', 'updateSpatialNode', 'markAllDirty', 'numAttribs',
  'markDirty'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuick3DMorphTarget that Python can read are attributes, 4
  in all: 'm_dirtyAttributes', 'm_weight', 'm_attributes', 'm_numAttribs';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DMorphTarget::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DMorphTarget::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DMorphTarget::~QQuick3DMorphTarget()': the destructor:
    Python never removes a C++ QQuick3DMorphTarget.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DMorphTarget is created at the first use, not by
    'QQuick3DMorphTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DMorphTarget.
  - Qt tells when it has removed the C++ QQuick3DMorphTarget. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DMorphTarget, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class MorphTargetAttribute(CuteFlags, scoped=True):
    """
    The flags enum 'QQuick3DMorphTarget::MorphTargetAttribute' of Qt, with
    the 7 names Qt gives in it. Qt names the type of its combinations
    'QQuick3DMorphTarget::MorphTargetAttributes'. C++ keeps these names
    inside the enum, so the class that holds the enum does not have them.
    """

    Position = 0x1
    Normal = 0x2
    Tangent = 0x4
    Binormal = 0x8
    TexCoord0 = 0x10
    TexCoord1 = 0x20
    Color = 0x40

  MorphTargetAttributes = MorphTargetAttribute

  class QSSGMorphTargetDirtyType(CuteNum):
    """
    The enum 'QQuick3DMorphTarget::QSSGMorphTargetDirtyType' of Qt, with the
    2 names Qt gives in it.
    """

    WeightDirty = Kee[int](1)
    MorphTargetAttributesDirty = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DMorphTarget::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmorphtarget.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DMorphTarget::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN19QQuick3DMorphTarget2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DMorphTarget'
  #  The signals Qt declares in QQuick3DMorphTarget, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('weightChanged', 'attributesChanged')

  #  A C++ QQuick3DMorphTarget Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DMorphTarget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DMorphTarget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirtyAttributes = Field()
  m_weight = Field()
  m_attributes = Field()
  m_numAttribs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyAttributes.GET
  def _getM_dirtyAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuick3DMorphTarget::m_dirtyAttributes'.
    """
    #  reads the data member quint32 QQuick3DMorphTarget::m_dirtyAttributes
    return self.uglySide.call(
        'ritual_get_19QQuick3DMorphTarget17m_dirtyAttributes',
    )

  @m_weight.GET
  def _getM_weight(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DMorphTarget::m_weight'.
    """
    #  reads the data member float QQuick3DMorphTarget::m_weight
    return self.uglySide.call('ritual_get_19QQuick3DMorphTarget8m_weight')

  @m_attributes.GET
  def _getM_attributes(self) -> MorphTargetAttributes:
    """
    Reads Qt's data member 'QQuick3DMorphTarget::MorphTargetAttributes
    QQuick3DMorphTarget::m_attributes'.
    """
    #  reads the data member MorphTargetAttributes
    #      QQuick3DMorphTarget::m_attributes
    return QQuick3DMorphTarget.MorphTargetAttributes(self.uglySide.call(
        'ritual_get_19QQuick3DMorphTarget12m_attributes',
    ))

  @m_numAttribs.GET
  def _getM_numAttribs(self) -> int:
    """
    Reads Qt's data member 'size_t QQuick3DMorphTarget::m_numAttribs'.
    """
    #  reads the data member size_t QQuick3DMorphTarget::m_numAttribs
    return self.uglySide.call(
        'ritual_get_19QQuick3DMorphTarget12m_numAttribs',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DMorphTarget::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DMorphTarget::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuick3DMorphTarget10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def weight(self) -> float:
    """
    Calls Qt's 'float QQuick3DMorphTarget::weight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmorphtarget.html#weight
    """
    #  float QQuick3DMorphTarget::weight() const
    return self.uglySide.call('ritual_ZNK19QQuick3DMorphTarget6weightEv')

  def attributes(self) -> MorphTargetAttributes:
    """
    Calls Qt's 'MorphTargetAttributes QQuick3DMorphTarget::attributes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#attributes

    Returns
    -------

    MorphTargetAttributes
      The value standing for the combination Qt gave back.
    """
    #  MorphTargetAttributes QQuick3DMorphTarget::attributes() const
    return QQuick3DMorphTarget.MorphTargetAttributes(self.uglySide.call(
        'ritual_ZNK19QQuick3DMorphTarget10attributesEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyAttributes.SET
  def _setM_dirtyAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuick3DMorphTarget::m_dirtyAttributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyAttributes', value, int)
    #  writes the data member quint32 QQuick3DMorphTarget::m_dirtyAttributes
    self.uglySide.call(
        'ritual_set_19QQuick3DMorphTarget17m_dirtyAttributes', value,
    )

  @m_weight.SET
  def _setM_weight(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DMorphTarget::m_weight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_weight', value, int, float)
    #  writes the data member float QQuick3DMorphTarget::m_weight
    self.uglySide.call('ritual_set_19QQuick3DMorphTarget8m_weight', value)

  @m_attributes.SET
  def _setM_attributes(self, value: MorphTargetAttributes) -> None:
    """
    Writes Qt's data member 'QQuick3DMorphTarget::MorphTargetAttributes
    QQuick3DMorphTarget::m_attributes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DMorphTarget.MorphTargetAttributes):
      raise TypeException(
          'm_attributes', value, QQuick3DMorphTarget.MorphTargetAttributes)
    #  writes the data member MorphTargetAttributes
    #      QQuick3DMorphTarget::m_attributes
    self.uglySide.call(
        'ritual_set_19QQuick3DMorphTarget12m_attributes', value.value,
    )

  @m_numAttribs.SET
  def _setM_numAttribs(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QQuick3DMorphTarget::m_numAttribs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numAttribs', value, int)
    #  writes the data member size_t QQuick3DMorphTarget::m_numAttribs
    self.uglySide.call(
        'ritual_set_19QQuick3DMorphTarget12m_numAttribs', value,
    )

  @overload(float)
  def setWeight(self, castsShadows: float) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::setWeight(float castsShadows)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmorphtarget.html#setWeight

    Parameters
    ----------

    castsShadows : float
      Passed on as it is.
    """
    #  void QQuick3DMorphTarget::setWeight(float castsShadows)
    self.uglySide.call(
        'ritual_ZN19QQuick3DMorphTarget9setWeightEf', castsShadows,
    )

  @overload(MorphTargetAttributes)
  def setAttributes(self, attributes: MorphTargetAttributes) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::setAttributes(QQuick3DMorphTarget::
    MorphTargetAttributes attributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#setAttributes

    Parameters
    ----------

    attributes : MorphTargetAttributes
      Passed on as its number.
    """
    #  void QQuick3DMorphTarget::setAttributes(QQuick3DMorphTarget::
    #      MorphTargetAttributes attributes)
    self.uglySide.call(
        'ritual_ZN19QQuick3DMorphTarget13setAttributesE6QFlagsINS_20MorphTa'
        'rgetAttributeEE',
        attributes.value,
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DMorphTarget::QQuick3DMorphTarget(QQuick3DObject *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#QQuick3DMorphTarget

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DMorphTarget::QQuick3DMorphTarget(QQuick3DObject *parent)
    self._noteCreation(QQuick3DMorphTarget, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN19QQuick3DMorphTargetC1EP14QQuick3DObject',
        self._addressOf(parent),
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

  def weightChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::weightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#weightChanged
    """
    #  void QQuick3DMorphTarget::weightChanged()
    self.uglySide.call('ritual_ZN19QQuick3DMorphTarget13weightChangedEv')

  def attributesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::attributesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#attributesChanged
    """
    #  void QQuick3DMorphTarget::attributesChanged()
    self.uglySide.call('ritual_ZN19QQuick3DMorphTarget17attributesChangedEv')

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DMorphTarget::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DMorphTarget::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    ritual = (
        'ritual_ZN19QQuick3DMorphTarget17updateSpatialNodeEP21QSSGRenderGra'
        'phObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuick3DMorphTarget17updateSpatialNodeEP21QSSGRen'
          'derGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::markAllDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#markAllDirty
    """
    #  void QQuick3DMorphTarget::markAllDirty()
    ritual = 'ritual_ZN19QQuick3DMorphTarget12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuick3DMorphTarget12markAllDirtyEv'
    self.uglySide.call(ritual)

  def numAttribs(self) -> int:
    """
    Calls Qt's 'size_t QQuick3DMorphTarget::numAttribs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmorphtarget.html#numAttribs
    """
    #  size_t QQuick3DMorphTarget::numAttribs()
    return self.uglySide.call('ritual_ZN19QQuick3DMorphTarget10numAttribsEv')

  @overload(QSSGMorphTargetDirtyType)
  def markDirty(self, type: QSSGMorphTargetDirtyType) -> None:
    """
    Calls Qt's 'void QQuick3DMorphTarget::markDirty(QSSGMorphTargetDirtyType
    type)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmorphtarget.html#markDirty

    Parameters
    ----------

    type : QSSGMorphTargetDirtyType
      Passed on as its number.
    """
    #  void QQuick3DMorphTarget::markDirty(QSSGMorphTargetDirtyType type)
    self.uglySide.call(
        'ritual_ZN19QQuick3DMorphTarget9markDirtyENS_24QSSGMorphTargetDirty'
        'TypeE',
        type.value,
    )


#  Qt's 'QList<QQuick3DMorphTarget *>': the list of QQuick3DMorphTarget,
#  which 'QList[QQuick3DMorphTarget]' gives. It is made here, so that there
#  is one as soon as there can be a QQuick3DMorphTarget.
QList.createSpecialization(
    QQuick3DMorphTarget, 'address',
    make='ritual_list_make_QQuick3DMorphTarget_ptr',
    add='ritual_list_add_QQuick3DMorphTarget_ptr',
    size='ritual_list_size_QQuick3DMorphTarget_ptr',
    at='ritual_list_at_QQuick3DMorphTarget_ptr',
    drop='ritual_list_drop_QQuick3DMorphTarget_ptr',
)
