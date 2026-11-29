//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterAutoParent::~RegisterAutoParent()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate18RegisterAutoParentD1Ev(
    QQmlPrivate::RegisterAutoParent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::RegisterAutoParent::RegisterAutoParent()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterAutoParent *ritual_ZN11QQmlPrivate18RegisterAutoParentC1Ev() {
  return new QQmlPrivate::RegisterAutoParent();
}

//  QQmlPrivate::RegisterAutoParent::RegisterAutoParent(const
//      QQmlPrivate::RegisterAutoParent &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterAutoParent *ritual_ZN11QQmlPrivate18RegisterAutoParentC1ERKS0_(
    const QQmlPrivate::RegisterAutoParent *other) {
  return new QQmlPrivate::RegisterAutoParent(*other);
}

//  reads the data member int QQmlPrivate::RegisterAutoParent::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate18RegisterAutoParent13structVersion(
    QQmlPrivate::RegisterAutoParent *self) {
  return self->structVersion;
}

//  writes the data member int QQmlPrivate::RegisterAutoParent::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate18RegisterAutoParent13structVersion(
    QQmlPrivate::RegisterAutoParent *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member AutoParentFunction
//      QQmlPrivate::RegisterAutoParent::function
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate18RegisterAutoParent8function(
    QQmlPrivate::RegisterAutoParent *self) {
  return reinterpret_cast<void *>(self->function);
}

//  writes the data member AutoParentFunction
//      QQmlPrivate::RegisterAutoParent::function
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate18RegisterAutoParent8function(
    QQmlPrivate::RegisterAutoParent *self,
    void *value) {
  self->function = reinterpret_cast<QQmlPrivate::AutoParentFunction>(value);
}
