//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediaintegration_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractPlatformSpecificInterface::~QAbstractPlatformSpecificInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QAbstractPlatformSpecificInterfaceD1Ev(
    QAbstractPlatformSpecificInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractPlatformSpecificInterface::QAbstractPlatformSpecificInterface()
extern "C" Q_DECL_EXPORT
QAbstractPlatformSpecificInterface *ritual_ZN34QAbstractPlatformSpecificInterfaceC1Ev() {
  return new QAbstractPlatformSpecificInterface();
}

//  QAbstractPlatformSpecificInterface::QAbstractPlatformSpecificInterface(co
//      nst QAbstractPlatformSpecificInterface &other)
extern "C" Q_DECL_EXPORT
QAbstractPlatformSpecificInterface *ritual_ZN34QAbstractPlatformSpecificInterfaceC1ERKS_(
    const QAbstractPlatformSpecificInterface *other) {
  return new QAbstractPlatformSpecificInterface(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractPlatformSpecificInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractPlatformSpecificInterface() {
  return new QMetaType(QMetaType::fromType<QAbstractPlatformSpecificInterface>());
}
