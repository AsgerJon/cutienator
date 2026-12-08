//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGMeshProcessingOptions::isCompatible(const
//      QSSGMeshProcessingOptions &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QSSGMeshProcessingOptions12isCompatibleERKS_(
    const QSSGMeshProcessingOptions *self,
    const QSSGMeshProcessingOptions *other) {
  return self->isCompatible(*other);
}

//  QSSGMeshProcessingOptions::~QSSGMeshProcessingOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGMeshProcessingOptionsD1Ev(
    QSSGMeshProcessingOptions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QSSGMeshProcessingOptions::QSSGMeshProcessingOptions()
extern "C" Q_DECL_EXPORT
QSSGMeshProcessingOptions *ritual_ZN25QSSGMeshProcessingOptionsC1Ev() {
  return new QSSGMeshProcessingOptions();
}

//  QSSGMeshProcessingOptions::QSSGMeshProcessingOptions(const
//      QSSGMeshProcessingOptions &other)
extern "C" Q_DECL_EXPORT
QSSGMeshProcessingOptions *ritual_ZN25QSSGMeshProcessingOptionsC1ERKS_(
    const QSSGMeshProcessingOptions *other) {
  return new QSSGMeshProcessingOptions(*other);
}

//  reads the data member QString QSSGMeshProcessingOptions::lightmapPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QSSGMeshProcessingOptions12lightmapPath(
    QSSGMeshProcessingOptions *self) {
  return new QString(self->lightmapPath);
}

//  writes the data member QString QSSGMeshProcessingOptions::lightmapPath
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGMeshProcessingOptions12lightmapPath(
    QSSGMeshProcessingOptions *self,
    const QString *value) {
  self->lightmapPath = *value;
}

//  reads the data member QString QSSGMeshProcessingOptions::lightmapKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QSSGMeshProcessingOptions11lightmapKey(
    QSSGMeshProcessingOptions *self) {
  return new QString(self->lightmapKey);
}

//  writes the data member QString QSSGMeshProcessingOptions::lightmapKey
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGMeshProcessingOptions11lightmapKey(
    QSSGMeshProcessingOptions *self,
    const QString *value) {
  self->lightmapKey = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMeshProcessingOptions, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMeshProcessingOptions() {
  return new QMetaType(QMetaType::fromType<QSSGMeshProcessingOptions>());
}
