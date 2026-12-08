//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssglightmapuvgenerator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssglightmapuvgenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGLightmapUVGeneratorResult::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSSGLightmapUVGeneratorResult7isValidEv(
    const QSSGLightmapUVGeneratorResult *self) {
  return self->isValid();
}

//  QSSGLightmapUVGeneratorResult::~QSSGLightmapUVGeneratorResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSSGLightmapUVGeneratorResultD1Ev(
    QSSGLightmapUVGeneratorResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult()
extern "C" Q_DECL_EXPORT
QSSGLightmapUVGeneratorResult *ritual_ZN29QSSGLightmapUVGeneratorResultC1Ev() {
  return new QSSGLightmapUVGeneratorResult();
}

//  QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult(const
//      QSSGLightmapUVGeneratorResult &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapUVGeneratorResult *ritual_ZN29QSSGLightmapUVGeneratorResultC1ERKS_(
    const QSSGLightmapUVGeneratorResult *other) {
  return new QSSGLightmapUVGeneratorResult(*other);
}

//  reads the data member QByteArray
//      QSSGLightmapUVGeneratorResult::lightmapUVChannel
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QSSGLightmapUVGeneratorResult17lightmapUVChannel(
    QSSGLightmapUVGeneratorResult *self) {
  return &self->lightmapUVChannel;
}

//  writes the data member QByteArray
//      QSSGLightmapUVGeneratorResult::lightmapUVChannel
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGLightmapUVGeneratorResult17lightmapUVChannel(
    QSSGLightmapUVGeneratorResult *self,
    const QByteArray *value) {
  self->lightmapUVChannel = *value;
}

//  reads the data member QVector<quint32>
//      QSSGLightmapUVGeneratorResult::vertexMap
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_29QSSGLightmapUVGeneratorResult9vertexMap(
    QSSGLightmapUVGeneratorResult *self) {
  return &self->vertexMap;
}

//  writes the data member QVector<quint32>
//      QSSGLightmapUVGeneratorResult::vertexMap
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGLightmapUVGeneratorResult9vertexMap(
    QSSGLightmapUVGeneratorResult *self,
    const QList<unsigned int> *value) {
  self->vertexMap = *value;
}

//  reads the data member QByteArray QSSGLightmapUVGeneratorResult::indexData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QSSGLightmapUVGeneratorResult9indexData(
    QSSGLightmapUVGeneratorResult *self) {
  return &self->indexData;
}

//  writes the data member QByteArray
//      QSSGLightmapUVGeneratorResult::indexData
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGLightmapUVGeneratorResult9indexData(
    QSSGLightmapUVGeneratorResult *self,
    const QByteArray *value) {
  self->indexData = *value;
}

//  reads the data member quint32
//      QSSGLightmapUVGeneratorResult::lightmapWidth
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QSSGLightmapUVGeneratorResult13lightmapWidth(
    QSSGLightmapUVGeneratorResult *self) {
  return self->lightmapWidth;
}

//  writes the data member quint32
//      QSSGLightmapUVGeneratorResult::lightmapWidth
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGLightmapUVGeneratorResult13lightmapWidth(
    QSSGLightmapUVGeneratorResult *self,
    quint32 value) {
  self->lightmapWidth = value;
}

//  reads the data member quint32
//      QSSGLightmapUVGeneratorResult::lightmapHeight
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QSSGLightmapUVGeneratorResult14lightmapHeight(
    QSSGLightmapUVGeneratorResult *self) {
  return self->lightmapHeight;
}

//  writes the data member quint32
//      QSSGLightmapUVGeneratorResult::lightmapHeight
extern "C" Q_DECL_EXPORT
void ritual_set_29QSSGLightmapUVGeneratorResult14lightmapHeight(
    QSSGLightmapUVGeneratorResult *self,
    quint32 value) {
  self->lightmapHeight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapUVGeneratorResult, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapUVGeneratorResult() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapUVGeneratorResult>());
}
