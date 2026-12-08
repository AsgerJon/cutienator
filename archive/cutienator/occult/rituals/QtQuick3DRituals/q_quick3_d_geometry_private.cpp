//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dgeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QQuick3DGeometryPrivate that Python can take functions over in. Every QQuick3DGeometryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DGeometryPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuick3DGeometryPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuick3DGeometryPrivate : public QQuick3DGeometryPrivate {
public:
  using QQuick3DGeometryPrivate::QQuick3DGeometryPrivate;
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
      CuteQQuick3DGeometryPrivateCall0 call = reinterpret_cast<CuteQQuick3DGeometryPrivateCall0>(taken[0]);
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
      CuteQQuick3DGeometryPrivateCall1 call = reinterpret_cast<CuteQQuick3DGeometryPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuick3DGeometryPrivate::QQuick3DGeometryPrivate()
extern "C" Q_DECL_EXPORT
QQuick3DGeometryPrivate *ritual_ZN23QQuick3DGeometryPrivateC1Ev() {
  return new CuteQQuick3DGeometryPrivate();
}

//  QQuick3DGeometry::Attribute::Semantic
//      QQuick3DGeometryPrivate::semanticFromName(const QByteArray &name)
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute::Semantic ritual_ZN23QQuick3DGeometryPrivate16semanticFromNameERK10QByteArray(
    const QByteArray *name) {
  return QQuick3DGeometryPrivate::semanticFromName(*name);
}

//  QQuick3DGeometry::Attribute::ComponentType
//      QQuick3DGeometryPrivate::toComponentType(QSSGMesh::Mesh::ComponentTyp
//      e componentType)
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::Attribute::ComponentType ritual_ZN23QQuick3DGeometryPrivate15toComponentTypeE23QSSGRenderComponentType(
    QSSGMesh::Mesh::ComponentType componentType) {
  return QQuick3DGeometryPrivate::toComponentType(componentType);
}

//  a Python function taken by a CuteQQuick3DGeometryPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DGeometryPrivate(
    QQuick3DGeometryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DGeometryPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  reads the data member QByteArray QQuick3DGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QQuick3DGeometryPrivate14m_vertexBuffer(
    QQuick3DGeometryPrivate *self) {
  return &self->m_vertexBuffer;
}

//  writes the data member QByteArray QQuick3DGeometryPrivate::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate14m_vertexBuffer(
    QQuick3DGeometryPrivate *self,
    const QByteArray *value) {
  self->m_vertexBuffer = *value;
}

//  reads the data member QByteArray QQuick3DGeometryPrivate::m_targetBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QQuick3DGeometryPrivate14m_targetBuffer(
    QQuick3DGeometryPrivate *self) {
  return &self->m_targetBuffer;
}

//  writes the data member QByteArray QQuick3DGeometryPrivate::m_targetBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate14m_targetBuffer(
    QQuick3DGeometryPrivate *self,
    const QByteArray *value) {
  self->m_targetBuffer = *value;
}

//  reads the data member QByteArray QQuick3DGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QQuick3DGeometryPrivate13m_indexBuffer(
    QQuick3DGeometryPrivate *self) {
  return &self->m_indexBuffer;
}

//  writes the data member QByteArray QQuick3DGeometryPrivate::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate13m_indexBuffer(
    QQuick3DGeometryPrivate *self,
    const QByteArray *value) {
  self->m_indexBuffer = *value;
}

//  reads the data member QVector<Subset> QQuick3DGeometryPrivate::m_subsets
extern "C" Q_DECL_EXPORT
QList<QQuick3DGeometryPrivate::Subset> *ritual_get_23QQuick3DGeometryPrivate9m_subsets(
    QQuick3DGeometryPrivate *self) {
  return &self->m_subsets;
}

//  writes the data member QVector<Subset> QQuick3DGeometryPrivate::m_subsets
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate9m_subsets(
    QQuick3DGeometryPrivate *self,
    const QList<QQuick3DGeometryPrivate::Subset> *value) {
  self->m_subsets = *value;
}

//  reads the data member int QQuick3DGeometryPrivate::m_attributeCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DGeometryPrivate16m_attributeCount(
    QQuick3DGeometryPrivate *self) {
  return self->m_attributeCount;
}

//  writes the data member int QQuick3DGeometryPrivate::m_attributeCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate16m_attributeCount(
    QQuick3DGeometryPrivate *self,
    int value) {
  self->m_attributeCount = value;
}

//  reads the data member int QQuick3DGeometryPrivate::m_targetAttributeCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DGeometryPrivate22m_targetAttributeCount(
    QQuick3DGeometryPrivate *self) {
  return self->m_targetAttributeCount;
}

//  writes the data member int
//      QQuick3DGeometryPrivate::m_targetAttributeCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate22m_targetAttributeCount(
    QQuick3DGeometryPrivate *self,
    int value) {
  self->m_targetAttributeCount = value;
}

//  reads the data member QQuick3DGeometry::PrimitiveType
//      QQuick3DGeometryPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
QQuick3DGeometry::PrimitiveType ritual_get_23QQuick3DGeometryPrivate15m_primitiveType(
    QQuick3DGeometryPrivate *self) {
  return self->m_primitiveType;
}

//  writes the data member QQuick3DGeometry::PrimitiveType
//      QQuick3DGeometryPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate15m_primitiveType(
    QQuick3DGeometryPrivate *self,
    QQuick3DGeometry::PrimitiveType value) {
  self->m_primitiveType = value;
}

//  reads the data member QVector3D QQuick3DGeometryPrivate::m_min
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QQuick3DGeometryPrivate5m_min(
    QQuick3DGeometryPrivate *self) {
  return &self->m_min;
}

//  writes the data member QVector3D QQuick3DGeometryPrivate::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate5m_min(
    QQuick3DGeometryPrivate *self,
    const QVector3D *value) {
  self->m_min = *value;
}

//  reads the data member QVector3D QQuick3DGeometryPrivate::m_max
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QQuick3DGeometryPrivate5m_max(
    QQuick3DGeometryPrivate *self) {
  return &self->m_max;
}

//  writes the data member QVector3D QQuick3DGeometryPrivate::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate5m_max(
    QQuick3DGeometryPrivate *self,
    const QVector3D *value) {
  self->m_max = *value;
}

//  reads the data member int QQuick3DGeometryPrivate::m_stride
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DGeometryPrivate8m_stride(
    QQuick3DGeometryPrivate *self) {
  return self->m_stride;
}

//  writes the data member int QQuick3DGeometryPrivate::m_stride
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate8m_stride(
    QQuick3DGeometryPrivate *self,
    int value) {
  self->m_stride = value;
}

//  reads the data member bool QQuick3DGeometryPrivate::m_geometryChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuick3DGeometryPrivate17m_geometryChanged(
    QQuick3DGeometryPrivate *self) {
  return self->m_geometryChanged;
}

//  writes the data member bool QQuick3DGeometryPrivate::m_geometryChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate17m_geometryChanged(
    QQuick3DGeometryPrivate *self,
    bool value) {
  self->m_geometryChanged = value;
}

//  reads the data member bool
//      QQuick3DGeometryPrivate::m_geometryBoundsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuick3DGeometryPrivate23m_geometryBoundsChanged(
    QQuick3DGeometryPrivate *self) {
  return self->m_geometryBoundsChanged;
}

//  writes the data member bool
//      QQuick3DGeometryPrivate::m_geometryBoundsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate23m_geometryBoundsChanged(
    QQuick3DGeometryPrivate *self,
    bool value) {
  self->m_geometryBoundsChanged = value;
}

//  reads the data member bool QQuick3DGeometryPrivate::m_targetChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuick3DGeometryPrivate15m_targetChanged(
    QQuick3DGeometryPrivate *self) {
  return self->m_targetChanged;
}

//  writes the data member bool QQuick3DGeometryPrivate::m_targetChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate15m_targetChanged(
    QQuick3DGeometryPrivate *self,
    bool value) {
  self->m_targetChanged = value;
}

//  reads the data member bool
//      QQuick3DGeometryPrivate::m_usesOldTargetSemantics
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuick3DGeometryPrivate24m_usesOldTargetSemantics(
    QQuick3DGeometryPrivate *self) {
  return self->m_usesOldTargetSemantics;
}

//  writes the data member bool
//      QQuick3DGeometryPrivate::m_usesOldTargetSemantics
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate24m_usesOldTargetSemantics(
    QQuick3DGeometryPrivate *self,
    bool value) {
  self->m_usesOldTargetSemantics = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DGeometryPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DGeometryPrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DGeometryPrivate>());
}
