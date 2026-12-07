//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebengineextensioninfo_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineCore/qtwebenginecoreglobal.h>
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#if QT_CONFIG(webengine_extensions)
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebengineextensioninfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineExtensionInfoPrivate::ExtensionData::~ExtensionData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataD1Ev(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  delete self;
}

#endif  // QT_CONFIG(webengine_extensions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(webengine_extensions)
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>

//  QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData()
extern "C" Q_DECL_EXPORT
QWebEngineExtensionInfoPrivate::ExtensionData *ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataC1Ev() {
  return new QWebEngineExtensionInfoPrivate::ExtensionData();
}

//  QWebEngineExtensionInfoPrivate::ExtensionData::ExtensionData(const
//      QWebEngineExtensionInfoPrivate::ExtensionData &other)
extern "C" Q_DECL_EXPORT
QWebEngineExtensionInfoPrivate::ExtensionData *ritual_ZN30QWebEngineExtensionInfoPrivate13ExtensionDataC1ERKS0_(
    const QWebEngineExtensionInfoPrivate::ExtensionData *other) {
  return new QWebEngineExtensionInfoPrivate::ExtensionData(*other);
}

//  reads the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData4name(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::name
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData4name(
    QWebEngineExtensionInfoPrivate::ExtensionData *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData11description(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  return new QString(self->description);
}

//  writes the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::description
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData11description(
    QWebEngineExtensionInfoPrivate::ExtensionData *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData4path(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  return new QString(self->path);
}

//  writes the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::path
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData4path(
    QWebEngineExtensionInfoPrivate::ExtensionData *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::error
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData5error(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  return new QString(self->error);
}

//  writes the data member QString
//      QWebEngineExtensionInfoPrivate::ExtensionData::error
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData5error(
    QWebEngineExtensionInfoPrivate::ExtensionData *self,
    const QString *value) {
  self->error = *value;
}

//  reads the data member QUrl
//      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_30QWebEngineExtensionInfoPrivate13ExtensionData14actionPopupUrl(
    QWebEngineExtensionInfoPrivate::ExtensionData *self) {
  return &self->actionPopupUrl;
}

//  writes the data member QUrl
//      QWebEngineExtensionInfoPrivate::ExtensionData::actionPopupUrl
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate13ExtensionData14actionPopupUrl(
    QWebEngineExtensionInfoPrivate::ExtensionData *self,
    const QUrl *value) {
  self->actionPopupUrl = *value;
}

#endif  // QT_CONFIG(webengine_extensions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(webengine_extensions)

//  the QMetaType of QWebEngineExtensionInfoPrivate::ExtensionData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineExtensionInfoPrivate_ExtensionData() {
  return new QMetaType(QMetaType::fromType<QWebEngineExtensionInfoPrivate::ExtensionData>());
}

#endif  // QT_CONFIG(webengine_extensions)
