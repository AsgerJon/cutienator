//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dnode_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dnode_p.h>
#include <QtQuick3D/private/qquick3dnode_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dnode_p.h>
#include <QtQuick3D/private/qquick3dnode_p_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendernode_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <QtCore/QtMath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3d/qquick3dnode.cpp, line 412, as _ZNK19QQuick3DNodePrivate19localRotationMatrixEv
inline QMatrix4x4 QQuick3DNodePrivate::localRotationMatrix() const
{
    return QMatrix4x4(m_rotation.toRotationMatrix());
}

//  from ../qtquick3d/src/quick3d/qquick3dnode.cpp, line 417, as _ZNK19QQuick3DNodePrivate19sceneRotationMatrixEv
inline QMatrix4x4 QQuick3DNodePrivate::sceneRotationMatrix() const
{
    Q_Q(const QQuick3DNode);

    if (m_sceneTransformDirty) {
        // Ensure m_hasInheritedUniformScale is up to date
        const_cast<QQuick3DNodePrivate *>(this)->calculateGlobalVariables();
    }

    if (m_hasInheritedUniformScale) {
        // When we know that every node up to the root have a uniform scale, we can extract the
        // rotation directly from the sceneTransform(). This is optimizing, since we reuse that
        // matrix for more than just calculating the sceneRotation.
        QMatrix4x4 rotationMatrix = q->sceneTransform();
        QSSGUtils::mat44::normalize(rotationMatrix);
        return rotationMatrix;
    }

    // When we have an ancestor that has a non-uniform scale, we cannot extract
    // the rotation from the sceneMatrix directly. Instead, we need to calculate
    // it separately, which is slightly more costly.
    const QMatrix4x4 parentRotationMatrix = QQuick3DNodePrivate::get(q->parentNode())->sceneRotationMatrix();
    return parentRotationMatrix * localRotationMatrix();
}
//  -----------------------------------------------------------------------

//  A QQuick3DNodePrivate that Python can take functions over in. Every QQuick3DNodePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DNodePrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuick3DNodePrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuick3DNodePrivate : public QQuick3DNodePrivate {
public:
  using QQuick3DNodePrivate::QQuick3DNodePrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QQuick3DObjectPrivate12updatePolishEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuick3DObjectPrivate::updatePolish()
  void updatePolish() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DNodePrivateCall0 call = reinterpret_cast<CuteQQuick3DNodePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObjectPrivate::updatePolish();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DNodePrivateCall1 call = reinterpret_cast<CuteQQuick3DNodePrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuick3DNode *QQuick3DNodePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_ZN19QQuick3DNodePrivate6q_funcEv(
    QQuick3DNodePrivate *self) {
  return self->q_func();
}

//  const QQuick3DNode *QQuick3DNodePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuick3DNode *ritual_ZNK19QQuick3DNodePrivate6q_funcEv(
    const QQuick3DNodePrivate *self) {
  return self->q_func();
}

//  QQuick3DNodePrivate::QQuick3DNodePrivate(QQuick3DObjectPrivate::Type t,
//      QQuick3DContentLayer::LayerFlag layerFlag)
extern "C" Q_DECL_EXPORT
QQuick3DNodePrivate *ritual_ZN19QQuick3DNodePrivateC1EN21QSSGRenderGraphObject4TypeEN20QQuick3DContentLayer9LayerFlagE(
    QQuick3DObjectPrivate::Type t,
    QQuick3DContentLayer::LayerFlag layerFlag) {
  return new CuteQQuick3DNodePrivate(t, layerFlag);
}

//  QQuick3DNodePrivate::~QQuick3DNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivateD1Ev(QQuick3DNodePrivate *self) {
  delete self;
}

//  void QQuick3DNodePrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate4initEv(QQuick3DNodePrivate *self) {
  self->init();
}

//  void QQuick3DNodePrivate::calculateGlobalVariables()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate24calculateGlobalVariablesEv(
    QQuick3DNodePrivate *self) {
  self->calculateGlobalVariables();
}

//  void QQuick3DNodePrivate::markSceneTransformDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate23markSceneTransformDirtyEv(
    QQuick3DNodePrivate *self) {
  self->markSceneTransformDirty();
}

//  QMatrix4x4 QQuick3DNodePrivate::localRotationMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK19QQuick3DNodePrivate19localRotationMatrixEv(
    const QQuick3DNodePrivate *self) {
  return new QMatrix4x4(self->localRotationMatrix());
}

//  QMatrix4x4 QQuick3DNodePrivate::sceneRotationMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK19QQuick3DNodePrivate19sceneRotationMatrixEv(
    const QQuick3DNodePrivate *self) {
  return new QMatrix4x4(self->sceneRotationMatrix());
}

//  void QQuick3DNodePrivate::emitChangesToSceneTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate27emitChangesToSceneTransformEv(
    QQuick3DNodePrivate *self) {
  self->emitChangesToSceneTransform();
}

//  bool QQuick3DNodePrivate::isSceneTransformRelatedSignal(const QMetaMethod
//      &signal) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuick3DNodePrivate29isSceneTransformRelatedSignalERK11QMetaMethod(
    const QQuick3DNodePrivate *self,
    const QMetaMethod *signal) {
  return self->isSceneTransformRelatedSignal(*signal);
}

//  bool QQuick3DNodePrivate::isDirectionRelatedSignal(const QMetaMethod
//      &signal) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuick3DNodePrivate24isDirectionRelatedSignalERK11QMetaMethod(
    const QQuick3DNodePrivate *self,
    const QMetaMethod *signal) {
  return self->isDirectionRelatedSignal(*signal);
}

//  void QQuick3DNodePrivate::setIsHiddenInEditor(bool isHidden)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate19setIsHiddenInEditorEb(
    QQuick3DNodePrivate *self,
    bool isHidden) {
  self->setIsHiddenInEditor(isHidden);
}

//  QQuick3DNodePrivate *QQuick3DNodePrivate::get(QQuick3DNode *node)
extern "C" Q_DECL_EXPORT
QQuick3DNodePrivate *ritual_ZN19QQuick3DNodePrivate3getEP12QQuick3DNode(
    QQuick3DNode *node) {
  return QQuick3DNodePrivate::get(node);
}

//  void QQuick3DNodePrivate::setLocalTransform(const QMatrix4x4 &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DNodePrivate17setLocalTransformERK10QMatrix4x4(
    QQuick3DNodePrivate *self,
    const QMatrix4x4 *transform) {
  self->setLocalTransform(*transform);
}

//  a Python function taken by a CuteQQuick3DNodePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DNodePrivate(
    QQuick3DNodePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DNodePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtGui/qvectornd.h>

//  reads the data member RotationData QQuick3DNodePrivate::m_rotation
extern "C" Q_DECL_EXPORT
RotationData *ritual_get_19QQuick3DNodePrivate10m_rotation(
    QQuick3DNodePrivate *self) {
  return &self->m_rotation;
}

//  writes the data member RotationData QQuick3DNodePrivate::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate10m_rotation(
    QQuick3DNodePrivate *self,
    const RotationData *value) {
  self->m_rotation = *value;
}

//  reads the data member QVector3D QQuick3DNodePrivate::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuick3DNodePrivate10m_position(
    QQuick3DNodePrivate *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QQuick3DNodePrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate10m_position(
    QQuick3DNodePrivate *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D QQuick3DNodePrivate::m_scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuick3DNodePrivate7m_scale(
    QQuick3DNodePrivate *self) {
  return &self->m_scale;
}

//  writes the data member QVector3D QQuick3DNodePrivate::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate7m_scale(
    QQuick3DNodePrivate *self,
    const QVector3D *value) {
  self->m_scale = *value;
}

//  reads the data member QVector3D QQuick3DNodePrivate::m_pivot
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuick3DNodePrivate7m_pivot(
    QQuick3DNodePrivate *self) {
  return &self->m_pivot;
}

//  writes the data member QVector3D QQuick3DNodePrivate::m_pivot
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate7m_pivot(
    QQuick3DNodePrivate *self,
    const QVector3D *value) {
  self->m_pivot = *value;
}

//  reads the data member QSSGRenderNodeTag QQuick3DNodePrivate::m_tag
extern "C" Q_DECL_EXPORT
QSSGRenderFlag *ritual_get_19QQuick3DNodePrivate5m_tag(
    QQuick3DNodePrivate *self) {
  return &self->m_tag;
}

//  writes the data member QSSGRenderNodeTag QQuick3DNodePrivate::m_tag
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate5m_tag(
    QQuick3DNodePrivate *self,
    const QSSGRenderFlag *value) {
  self->m_tag = *value;
}

//  reads the data member float QQuick3DNodePrivate::m_opacity
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DNodePrivate9m_opacity(QQuick3DNodePrivate *self) {
  return self->m_opacity;
}

//  writes the data member float QQuick3DNodePrivate::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate9m_opacity(
    QQuick3DNodePrivate *self,
    float value) {
  self->m_opacity = value;
}

//  reads the data member int QQuick3DNodePrivate::m_staticFlags
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DNodePrivate13m_staticFlags(
    QQuick3DNodePrivate *self) {
  return self->m_staticFlags;
}

//  writes the data member int QQuick3DNodePrivate::m_staticFlags
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate13m_staticFlags(
    QQuick3DNodePrivate *self,
    int value) {
  self->m_staticFlags = value;
}

//  reads the data member bool QQuick3DNodePrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuick3DNodePrivate9m_visible(QQuick3DNodePrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QQuick3DNodePrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate9m_visible(
    QQuick3DNodePrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member QMatrix4x4 QQuick3DNodePrivate::m_sceneTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_19QQuick3DNodePrivate16m_sceneTransform(
    QQuick3DNodePrivate *self) {
  return &self->m_sceneTransform;
}

//  writes the data member QMatrix4x4 QQuick3DNodePrivate::m_sceneTransform
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate16m_sceneTransform(
    QQuick3DNodePrivate *self,
    const QMatrix4x4 *value) {
  self->m_sceneTransform = *value;
}

//  reads the data member QMatrix4x4 QQuick3DNodePrivate::m_localTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_19QQuick3DNodePrivate16m_localTransform(
    QQuick3DNodePrivate *self) {
  return &self->m_localTransform;
}

//  writes the data member QMatrix4x4 QQuick3DNodePrivate::m_localTransform
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate16m_localTransform(
    QQuick3DNodePrivate *self,
    const QMatrix4x4 *value) {
  self->m_localTransform = *value;
}

//  reads the data member bool QQuick3DNodePrivate::m_sceneTransformDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuick3DNodePrivate21m_sceneTransformDirty(
    QQuick3DNodePrivate *self) {
  return self->m_sceneTransformDirty;
}

//  writes the data member bool QQuick3DNodePrivate::m_sceneTransformDirty
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate21m_sceneTransformDirty(
    QQuick3DNodePrivate *self,
    bool value) {
  self->m_sceneTransformDirty = value;
}

//  reads the data member int
//      QQuick3DNodePrivate::m_sceneTransformConnectionCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DNodePrivate31m_sceneTransformConnectionCount(
    QQuick3DNodePrivate *self) {
  return self->m_sceneTransformConnectionCount;
}

//  writes the data member int
//      QQuick3DNodePrivate::m_sceneTransformConnectionCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate31m_sceneTransformConnectionCount(
    QQuick3DNodePrivate *self,
    int value) {
  self->m_sceneTransformConnectionCount = value;
}

//  reads the data member int QQuick3DNodePrivate::m_directionConnectionCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DNodePrivate26m_directionConnectionCount(
    QQuick3DNodePrivate *self) {
  return self->m_directionConnectionCount;
}

//  writes the data member int
//      QQuick3DNodePrivate::m_directionConnectionCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate26m_directionConnectionCount(
    QQuick3DNodePrivate *self,
    int value) {
  self->m_directionConnectionCount = value;
}

//  reads the data member bool QQuick3DNodePrivate::m_isHiddenInEditor
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuick3DNodePrivate18m_isHiddenInEditor(
    QQuick3DNodePrivate *self) {
  return self->m_isHiddenInEditor;
}

//  writes the data member bool QQuick3DNodePrivate::m_isHiddenInEditor
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate18m_isHiddenInEditor(
    QQuick3DNodePrivate *self,
    bool value) {
  self->m_isHiddenInEditor = value;
}

//  reads the data member bool
//      QQuick3DNodePrivate::m_hasInheritedUniformScale
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuick3DNodePrivate26m_hasInheritedUniformScale(
    QQuick3DNodePrivate *self) {
  return self->m_hasInheritedUniformScale;
}

//  writes the data member bool
//      QQuick3DNodePrivate::m_hasInheritedUniformScale
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate26m_hasInheritedUniformScale(
    QQuick3DNodePrivate *self,
    bool value) {
  self->m_hasInheritedUniformScale = value;
}

//  reads the data member bool
//      QQuick3DNodePrivate::m_hasExplicitLocalTransform
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuick3DNodePrivate27m_hasExplicitLocalTransform(
    QQuick3DNodePrivate *self) {
  return self->m_hasExplicitLocalTransform;
}

//  writes the data member bool
//      QQuick3DNodePrivate::m_hasExplicitLocalTransform
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DNodePrivate27m_hasExplicitLocalTransform(
    QQuick3DNodePrivate *self,
    bool value) {
  self->m_hasExplicitLocalTransform = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DNodePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DNodePrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DNodePrivate>());
}
