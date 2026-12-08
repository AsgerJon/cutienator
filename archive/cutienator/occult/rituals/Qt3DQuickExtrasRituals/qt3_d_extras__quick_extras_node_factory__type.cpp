//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquickextrasnodefactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/private/qt3dquickextrasnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DExtras::QuickExtrasNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QuickExtrasNodeFactory::Type *ritual_ZN10Qt3DExtras22QuickExtrasNodeFactory4TypeC1Ev() {
  return new Qt3DExtras::QuickExtrasNodeFactory::Type();
}

//  Qt3DExtras::QuickExtrasNodeFactory::Type::Type(const char *quickName, int
//      major, int minor)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QuickExtrasNodeFactory::Type *ritual_ZN10Qt3DExtras22QuickExtrasNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DExtras::QuickExtrasNodeFactory::Type(
      quickName,
      major,
      minor);
}

//  reads the data member QByteArray
//      Qt3DExtras::QuickExtrasNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DExtras22QuickExtrasNodeFactory4Type9quickName(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DExtras::QuickExtrasNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QuickExtrasNodeFactory4Type9quickName(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType
//      Qt3DExtras::QuickExtrasNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_10Qt3DExtras22QuickExtrasNodeFactory4Type1t(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType
//      Qt3DExtras::QuickExtrasNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QuickExtrasNodeFactory4Type1t(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool
//      Qt3DExtras::QuickExtrasNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras22QuickExtrasNodeFactory4Type8resolved(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool
//      Qt3DExtras::QuickExtrasNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QuickExtrasNodeFactory4Type8resolved(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DExtras::QuickExtrasNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras22QuickExtrasNodeFactory4TypeD1Ev(
    Qt3DExtras::QuickExtrasNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QuickExtrasNodeFactory::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QuickExtrasNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QuickExtrasNodeFactory::Type>());
}
