//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterQmlUnitCacheHook::~RegisterQmlUnitCacheHook()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookD1Ev(
    QQmlPrivate::RegisterQmlUnitCacheHook *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterQmlUnitCacheHook *ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookC1Ev() {
  return new QQmlPrivate::RegisterQmlUnitCacheHook();
}

//  QQmlPrivate::RegisterQmlUnitCacheHook::RegisterQmlUnitCacheHook(const
//      QQmlPrivate::RegisterQmlUnitCacheHook &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterQmlUnitCacheHook *ritual_ZN11QQmlPrivate24RegisterQmlUnitCacheHookC1ERKS0_(
    const QQmlPrivate::RegisterQmlUnitCacheHook *other) {
  return new QQmlPrivate::RegisterQmlUnitCacheHook(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterQmlUnitCacheHook::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterQmlUnitCacheHook13structVersion(
    QQmlPrivate::RegisterQmlUnitCacheHook *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterQmlUnitCacheHook::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterQmlUnitCacheHook13structVersion(
    QQmlPrivate::RegisterQmlUnitCacheHook *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QmlUnitCacheLookupFunction
//      QQmlPrivate::RegisterQmlUnitCacheHook::lookupCachedQmlUnit
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterQmlUnitCacheHook19lookupCachedQmlUnit(
    QQmlPrivate::RegisterQmlUnitCacheHook *self) {
  return reinterpret_cast<void *>(self->lookupCachedQmlUnit);
}

//  writes the data member QmlUnitCacheLookupFunction
//      QQmlPrivate::RegisterQmlUnitCacheHook::lookupCachedQmlUnit
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterQmlUnitCacheHook19lookupCachedQmlUnit(
    QQmlPrivate::RegisterQmlUnitCacheHook *self,
    void *value) {
  self->lookupCachedQmlUnit = reinterpret_cast<QQmlPrivate::QmlUnitCacheLookupFunction>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::RegisterQmlUnitCacheHook, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterQmlUnitCacheHook() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterQmlUnitCacheHook>());
}
