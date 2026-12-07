//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/meshloader_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/meshloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  MeshLoader::~MeshLoader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10MeshLoaderD1Ev(MeshLoader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  MeshLoader::MeshLoader()
extern "C" Q_DECL_EXPORT
MeshLoader *ritual_ZN10MeshLoaderC1Ev() {
  return new MeshLoader();
}

//  MeshLoader::MeshLoader(const MeshLoader &other)
extern "C" Q_DECL_EXPORT
MeshLoader *ritual_ZN10MeshLoaderC1ERKS_(const MeshLoader *other) {
  return new MeshLoader(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of MeshLoader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_MeshLoader() {
  return new QMetaType(QMetaType::fromType<MeshLoader>());
}
