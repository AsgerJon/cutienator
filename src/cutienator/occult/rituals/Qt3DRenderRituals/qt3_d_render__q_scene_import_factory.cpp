//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qsceneimportfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qsceneimportfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList Qt3DRender::QSceneImportFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN10Qt3DRender19QSceneImportFactory4keysEv() {
  return new QList<QString>(Qt3DRender::QSceneImportFactory::keys());
}

//  QSceneImporter *Qt3DRender::QSceneImportFactory::create(const QString
//      &name, const QStringList &args)
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImporter *ritual_ZN10Qt3DRender19QSceneImportFactory6createERK7QStringRK5QListIS1_E(
    const QString *name,
    const QList<QString> *args) {
  return Qt3DRender::QSceneImportFactory::create(*name, *args);
}

//  Qt3DRender::QSceneImportFactory::~QSceneImportFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QSceneImportFactoryD1Ev(
    Qt3DRender::QSceneImportFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QSceneImportFactory::QSceneImportFactory()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImportFactory *ritual_ZN10Qt3DRender19QSceneImportFactoryC1Ev() {
  return new Qt3DRender::QSceneImportFactory();
}

//  Qt3DRender::QSceneImportFactory::QSceneImportFactory(const
//      Qt3DRender::QSceneImportFactory &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImportFactory *ritual_ZN10Qt3DRender19QSceneImportFactoryC1ERKS0_(
    const Qt3DRender::QSceneImportFactory *other) {
  return new Qt3DRender::QSceneImportFactory(*other);
}
