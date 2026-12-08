//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DAsset
//  Import/6.12.0/QtQuick3DAssetImport/private/qssgassetimporterfactory_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetImport/private/qtquick3dassetimportglobal_p.h>
#include <QtQuick3DAssetImport/QtQuick3DAssetImport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetImport/private/qssgassetimporterfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QSSGAssetImporterFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN24QSSGAssetImporterFactory4keysEv() {
  return new QList<QString>(QSSGAssetImporterFactory::keys());
}

//  QSSGAssetImporter *QSSGAssetImporterFactory::create(const QString &name,
//      const QStringList &args)
extern "C" Q_DECL_EXPORT
QSSGAssetImporter *ritual_ZN24QSSGAssetImporterFactory6createERK7QStringRK5QListIS0_E(
    const QString *name,
    const QList<QString> *args) {
  return QSSGAssetImporterFactory::create(*name, *args);
}

//  QSSGAssetImporterFactory::~QSSGAssetImporterFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGAssetImporterFactoryD1Ev(
    QSSGAssetImporterFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGAssetImporterFactory::QSSGAssetImporterFactory()
extern "C" Q_DECL_EXPORT
QSSGAssetImporterFactory *ritual_ZN24QSSGAssetImporterFactoryC1Ev() {
  return new QSSGAssetImporterFactory();
}

//  QSSGAssetImporterFactory::QSSGAssetImporterFactory(const
//      QSSGAssetImporterFactory &other)
extern "C" Q_DECL_EXPORT
QSSGAssetImporterFactory *ritual_ZN24QSSGAssetImporterFactoryC1ERKS_(
    const QSSGAssetImporterFactory *other) {
  return new QSSGAssetImporterFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAssetImporterFactory, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAssetImporterFactory() {
  return new QMetaType(QMetaType::fromType<QSSGAssetImporterFactory>());
}
