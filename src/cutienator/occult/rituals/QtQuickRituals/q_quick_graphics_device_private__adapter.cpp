//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate::Adapter::~Adapter()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivate7AdapterD1Ev(
    QQuickGraphicsDevicePrivate::Adapter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGraphicsDevicePrivate::Adapter::Adapter()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::Adapter *ritual_ZN27QQuickGraphicsDevicePrivate7AdapterC1Ev() {
  return new QQuickGraphicsDevicePrivate::Adapter();
}

//  QQuickGraphicsDevicePrivate::Adapter::Adapter(const
//      QQuickGraphicsDevicePrivate::Adapter &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::Adapter *ritual_ZN27QQuickGraphicsDevicePrivate7AdapterC1ERKS0_(
    const QQuickGraphicsDevicePrivate::Adapter *other) {
  return new QQuickGraphicsDevicePrivate::Adapter(*other);
}

//  reads the data member quint32
//      QQuickGraphicsDevicePrivate::Adapter::luidLow
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QQuickGraphicsDevicePrivate7Adapter7luidLow(
    QQuickGraphicsDevicePrivate::Adapter *self) {
  return self->luidLow;
}

//  writes the data member quint32
//      QQuickGraphicsDevicePrivate::Adapter::luidLow
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate7Adapter7luidLow(
    QQuickGraphicsDevicePrivate::Adapter *self,
    quint32 value) {
  self->luidLow = value;
}

//  reads the data member qint32
//      QQuickGraphicsDevicePrivate::Adapter::luidHigh
extern "C" Q_DECL_EXPORT
qint32 ritual_get_27QQuickGraphicsDevicePrivate7Adapter8luidHigh(
    QQuickGraphicsDevicePrivate::Adapter *self) {
  return self->luidHigh;
}

//  writes the data member qint32
//      QQuickGraphicsDevicePrivate::Adapter::luidHigh
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate7Adapter8luidHigh(
    QQuickGraphicsDevicePrivate::Adapter *self,
    qint32 value) {
  self->luidHigh = value;
}

//  reads the data member int
//      QQuickGraphicsDevicePrivate::Adapter::featureLevel
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickGraphicsDevicePrivate7Adapter12featureLevel(
    QQuickGraphicsDevicePrivate::Adapter *self) {
  return self->featureLevel;
}

//  writes the data member int
//      QQuickGraphicsDevicePrivate::Adapter::featureLevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate7Adapter12featureLevel(
    QQuickGraphicsDevicePrivate::Adapter *self,
    int value) {
  self->featureLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate::Adapter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate_Adapter() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate::Adapter>());
}
