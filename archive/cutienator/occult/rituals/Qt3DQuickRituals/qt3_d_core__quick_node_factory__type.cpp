//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquicknodefactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/qt3dquicknodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QuickNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DCore::QuickNodeFactory::Type *ritual_ZN8Qt3DCore16QuickNodeFactory4TypeC1Ev() {
  return new Qt3DCore::QuickNodeFactory::Type();
}

//  Qt3DCore::QuickNodeFactory::Type::Type(const char *quickName, int major,
//      int minor)
extern "C" Q_DECL_EXPORT
Qt3DCore::QuickNodeFactory::Type *ritual_ZN8Qt3DCore16QuickNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DCore::QuickNodeFactory::Type(quickName, major, minor);
}

//  reads the data member QByteArray
//      Qt3DCore::QuickNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore16QuickNodeFactory4Type9quickName(
    Qt3DCore::QuickNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DCore::QuickNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QuickNodeFactory4Type9quickName(
    Qt3DCore::QuickNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType Qt3DCore::QuickNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_8Qt3DCore16QuickNodeFactory4Type1t(
    Qt3DCore::QuickNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType Qt3DCore::QuickNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QuickNodeFactory4Type1t(
    Qt3DCore::QuickNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool Qt3DCore::QuickNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore16QuickNodeFactory4Type8resolved(
    Qt3DCore::QuickNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool Qt3DCore::QuickNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QuickNodeFactory4Type8resolved(
    Qt3DCore::QuickNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DCore::QuickNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16QuickNodeFactory4TypeD1Ev(
    Qt3DCore::QuickNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QuickNodeFactory::Type, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QuickNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QuickNodeFactory::Type>());
}
