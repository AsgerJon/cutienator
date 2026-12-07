//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlNetwork/6.12.0/QtQmlNetwork/private/qqmlnetworkinformation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlNetwork/QtQmlNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlNetwork/private/qqmlnetworkinformation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlNetworkInformation::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlNetworkInformation20qt_qmlMarker_foreignEv(
    QQmlNetworkInformation *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlNetworkInformation::qt_qmlMarker_singleton()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlNetworkInformation22qt_qmlMarker_singletonEv(
    QQmlNetworkInformation *self) {
  self->qt_qmlMarker_singleton();
}

//  QNetworkInformation *QQmlNetworkInformation::create(QQmlEngine *a0,
//      QJSEngine *a1)
extern "C" Q_DECL_EXPORT
QNetworkInformation *ritual_ZN22QQmlNetworkInformation6createEP10QQmlEngineP9QJSEngine(
    QQmlEngine *a0,
    QJSEngine *a1) {
  return QQmlNetworkInformation::create(a0, a1);
}

//  QQmlNetworkInformation::~QQmlNetworkInformation()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlNetworkInformationD1Ev(QQmlNetworkInformation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlNetworkInformation::QQmlNetworkInformation()
extern "C" Q_DECL_EXPORT
QQmlNetworkInformation *ritual_ZN22QQmlNetworkInformationC1Ev() {
  return new QQmlNetworkInformation();
}

//  QQmlNetworkInformation::QQmlNetworkInformation(const
//      QQmlNetworkInformation &other)
extern "C" Q_DECL_EXPORT
QQmlNetworkInformation *ritual_ZN22QQmlNetworkInformationC1ERKS_(
    const QQmlNetworkInformation *other) {
  return new QQmlNetworkInformation(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlNetworkInformation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNetworkInformation() {
  return new QMetaType(QMetaType::fromType<QQmlNetworkInformation>());
}

//  the meta-object moc wrote for QQmlNetworkInformation, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlNetworkInformation() {
  return &QQmlNetworkInformation::staticMetaObject;
}
