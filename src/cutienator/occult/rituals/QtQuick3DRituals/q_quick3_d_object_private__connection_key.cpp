//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const ConnectionKey &a, const ConnectionKey &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QQuick3DObjectPrivate13ConnectionKeyES2_(
    const QQuick3DObjectPrivate::ConnectionKey *a,
    const QQuick3DObjectPrivate::ConnectionKey *b) {
  return operator==(*a, *b);
}

//  QQuick3DObjectPrivate::ConnectionKey::~ConnectionKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyD1Ev(
    QQuick3DObjectPrivate::ConnectionKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DObjectPrivate::ConnectionKey::ConnectionKey()
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ConnectionKey *ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyC1Ev() {
  return new QQuick3DObjectPrivate::ConnectionKey();
}

//  QQuick3DObjectPrivate::ConnectionKey::ConnectionKey(const
//      QQuick3DObjectPrivate::ConnectionKey &other)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ConnectionKey *ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyC1ERKS0_(
    const QQuick3DObjectPrivate::ConnectionKey *other) {
  return new QQuick3DObjectPrivate::ConnectionKey(*other);
}

//  reads the data member QObject *
//      QQuick3DObjectPrivate::ConnectionKey::context
extern "C" Q_DECL_EXPORT
QObject *ritual_get_21QQuick3DObjectPrivate13ConnectionKey7context(
    QQuick3DObjectPrivate::ConnectionKey *self) {
  return self->context;
}

//  writes the data member QObject *
//      QQuick3DObjectPrivate::ConnectionKey::context
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13ConnectionKey7context(
    QQuick3DObjectPrivate::ConnectionKey *self,
    QObject *value) {
  self->context = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DObjectPrivate::ConnectionKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObjectPrivate_ConnectionKey() {
  return new QMetaType(QMetaType::fromType<QQuick3DObjectPrivate::ConnectionKey>());
}
