//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusabstractadaptor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusabstractadaptor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearrayview.h>

//  bool QDBusAdaptorConnector::AdaptorData::operator<(const AdaptorData
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QDBusAdaptorConnector11AdaptorDataltERKS0_(
    const QDBusAdaptorConnector::AdaptorData *self,
    const QDBusAdaptorConnector::AdaptorData *other) {
  return self->operator<(*other);
}

//  bool QDBusAdaptorConnector::AdaptorData::operator<(const QString &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QDBusAdaptorConnector11AdaptorDataltERK7QString(
    const QDBusAdaptorConnector::AdaptorData *self,
    const QString *other) {
  return self->operator<(*other);
}

//  bool QDBusAdaptorConnector::AdaptorData::operator<(QByteArrayView other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QDBusAdaptorConnector11AdaptorDataltE14QByteArrayView(
    const QDBusAdaptorConnector::AdaptorData *self,
    const QByteArrayView *other) {
  return self->operator<(*other);
}

//  QDBusAdaptorConnector::AdaptorData::~AdaptorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QDBusAdaptorConnector11AdaptorDataD1Ev(
    QDBusAdaptorConnector::AdaptorData *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusAdaptorConnector::AdaptorData::AdaptorData()
extern "C" Q_DECL_EXPORT
QDBusAdaptorConnector::AdaptorData *ritual_ZN21QDBusAdaptorConnector11AdaptorDataC1Ev() {
  return new QDBusAdaptorConnector::AdaptorData();
}

//  QDBusAdaptorConnector::AdaptorData::AdaptorData(const
//      QDBusAdaptorConnector::AdaptorData &other)
extern "C" Q_DECL_EXPORT
QDBusAdaptorConnector::AdaptorData *ritual_ZN21QDBusAdaptorConnector11AdaptorDataC1ERKS0_(
    const QDBusAdaptorConnector::AdaptorData *other) {
  return new QDBusAdaptorConnector::AdaptorData(*other);
}

//  reads the data member const char *
//      QDBusAdaptorConnector::AdaptorData::interface
extern "C" Q_DECL_EXPORT
const char *ritual_get_21QDBusAdaptorConnector11AdaptorData9interface(
    QDBusAdaptorConnector::AdaptorData *self) {
  return self->interface;
}

//  writes the data member const char *
//      QDBusAdaptorConnector::AdaptorData::interface
extern "C" Q_DECL_EXPORT
void ritual_set_21QDBusAdaptorConnector11AdaptorData9interface(
    QDBusAdaptorConnector::AdaptorData *self,
    const char *value) {
  self->interface = value;
}

//  reads the data member QDBusAbstractAdaptor *
//      QDBusAdaptorConnector::AdaptorData::adaptor
extern "C" Q_DECL_EXPORT
QDBusAbstractAdaptor *ritual_get_21QDBusAdaptorConnector11AdaptorData7adaptor(
    QDBusAdaptorConnector::AdaptorData *self) {
  return self->adaptor;
}

//  writes the data member QDBusAbstractAdaptor *
//      QDBusAdaptorConnector::AdaptorData::adaptor
extern "C" Q_DECL_EXPORT
void ritual_set_21QDBusAdaptorConnector11AdaptorData7adaptor(
    QDBusAdaptorConnector::AdaptorData *self,
    QDBusAbstractAdaptor *value) {
  self->adaptor = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusAdaptorConnector::AdaptorData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusAdaptorConnector_AdaptorData() {
  return new QMetaType(QMetaType::fromType<QDBusAdaptorConnector::AdaptorData>());
}

#endif  // !defined(QT_NO_DBUS)
