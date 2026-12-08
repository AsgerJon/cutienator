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
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <string>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/qwebengineextensioninfo.h>
#include <QtWebEngineCore/private/qwebengineextensioninfo_p.h>
#if QT_CONFIG(webengine_extensions)
#include <QtCore/qdir.h>
#include <QtCore/qfileinfo.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 42, as _ZN30QWebEngineExtensionInfoPrivateC1ERKNS_13ExtensionDataEPN15QtWebEngineCore16ExtensionManagerE
#if QT_CONFIG(webengine_extensions)
inline QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(
        const ExtensionData &data, QtWebEngineCore::ExtensionManager *manager)
    : QSharedData(), m_data(data), m_manager(manager)
{
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 48, as _ZN30QWebEngineExtensionInfoPrivateD1Ev
#if QT_CONFIG(webengine_extensions)
inline QWebEngineExtensionInfoPrivate::~QWebEngineExtensionInfoPrivate() = default;
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 55, as _ZNK30QWebEngineExtensionInfoPrivate2idB5cxx11Ev
#if QT_CONFIG(webengine_extensions)
inline std::string QWebEngineExtensionInfoPrivate::id() const
{
    return m_data.id;
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 50, as _ZNK30QWebEngineExtensionInfoPrivate4nameEv
#if QT_CONFIG(webengine_extensions)
inline QString QWebEngineExtensionInfoPrivate::name() const
{
    return m_data.name;
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 60, as _ZNK30QWebEngineExtensionInfoPrivate11descriptionEv
#if QT_CONFIG(webengine_extensions)
inline QString QWebEngineExtensionInfoPrivate::description() const
{
    return m_data.description;
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 65, as _ZNK30QWebEngineExtensionInfoPrivate4pathEv
#if QT_CONFIG(webengine_extensions)
inline QString QWebEngineExtensionInfoPrivate::path() const
{
    return m_data.path;
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 70, as _ZNK30QWebEngineExtensionInfoPrivate5errorEv
#if QT_CONFIG(webengine_extensions)
inline QString QWebEngineExtensionInfoPrivate::error() const
{
    return m_data.error;
}
#endif  // QT_CONFIG(webengine_extensions)

//  from ../qtwebengine/src/core/api/qwebengineextensioninfo.cpp, line 75, as _ZNK30QWebEngineExtensionInfoPrivate14actionPopupUrlEv
#if QT_CONFIG(webengine_extensions)
inline QUrl QWebEngineExtensionInfoPrivate::actionPopupUrl() const
{
    return m_data.actionPopupUrl;
}
#endif  // QT_CONFIG(webengine_extensions)
//  -----------------------------------------------------------------------

//  QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
//      ExtensionData &data, QtWebEngineCore::ExtensionManager *manager)
extern "C" Q_DECL_EXPORT
QWebEngineExtensionInfoPrivate *ritual_ZN30QWebEngineExtensionInfoPrivateC1ERKNS_13ExtensionDataEPN15QtWebEngineCore16ExtensionManagerE(
    const QWebEngineExtensionInfoPrivate::ExtensionData *data,
    QtWebEngineCore::ExtensionManager *manager) {
  return new QWebEngineExtensionInfoPrivate(*data, manager);
}

//  QWebEngineExtensionInfoPrivate::~QWebEngineExtensionInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QWebEngineExtensionInfoPrivateD1Ev(
    QWebEngineExtensionInfoPrivate *self) {
  delete self;
}

#if QT_CONFIG(webengine_extensions)
//  std::string QWebEngineExtensionInfoPrivate::id() const
extern "C" Q_DECL_EXPORT
std::string *ritual_ZNK30QWebEngineExtensionInfoPrivate2idB5cxx11Ev(
    const QWebEngineExtensionInfoPrivate *self) {
  return new std::string(self->id());
}
#endif  // QT_CONFIG(webengine_extensions)

#if QT_CONFIG(webengine_extensions)
//  QString QWebEngineExtensionInfoPrivate::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QWebEngineExtensionInfoPrivate4nameEv(
    const QWebEngineExtensionInfoPrivate *self) {
  return new QString(self->name());
}
#endif  // QT_CONFIG(webengine_extensions)

#if QT_CONFIG(webengine_extensions)
//  QString QWebEngineExtensionInfoPrivate::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QWebEngineExtensionInfoPrivate11descriptionEv(
    const QWebEngineExtensionInfoPrivate *self) {
  return new QString(self->description());
}
#endif  // QT_CONFIG(webengine_extensions)

#if QT_CONFIG(webengine_extensions)
//  QString QWebEngineExtensionInfoPrivate::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QWebEngineExtensionInfoPrivate4pathEv(
    const QWebEngineExtensionInfoPrivate *self) {
  return new QString(self->path());
}
#endif  // QT_CONFIG(webengine_extensions)

#if QT_CONFIG(webengine_extensions)
//  QString QWebEngineExtensionInfoPrivate::error() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QWebEngineExtensionInfoPrivate5errorEv(
    const QWebEngineExtensionInfoPrivate *self) {
  return new QString(self->error());
}
#endif  // QT_CONFIG(webengine_extensions)

#if QT_CONFIG(webengine_extensions)
//  QUrl QWebEngineExtensionInfoPrivate::actionPopupUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK30QWebEngineExtensionInfoPrivate14actionPopupUrlEv(
    const QWebEngineExtensionInfoPrivate *self) {
  return new QUrl(self->actionPopupUrl());
}
#endif  // QT_CONFIG(webengine_extensions)

//  a std::string a ritual of QWebEngineExtensionInfoPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWebEngineExtensionInfoPrivate__std_string(
    std::string *self) {
  delete self;
}

#endif  // QT_CONFIG(webengine_extensions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(webengine_extensions)

//  QWebEngineExtensionInfoPrivate::QWebEngineExtensionInfoPrivate(const
//      QWebEngineExtensionInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineExtensionInfoPrivate *ritual_ZN30QWebEngineExtensionInfoPrivateC1ERKS_(
    const QWebEngineExtensionInfoPrivate *other) {
  return new QWebEngineExtensionInfoPrivate(*other);
}

//  reads the data member ExtensionData
//      QWebEngineExtensionInfoPrivate::m_data
extern "C" Q_DECL_EXPORT
QWebEngineExtensionInfoPrivate::ExtensionData *ritual_get_30QWebEngineExtensionInfoPrivate6m_data(
    QWebEngineExtensionInfoPrivate *self) {
  return &self->m_data;
}

//  writes the data member ExtensionData
//      QWebEngineExtensionInfoPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate6m_data(
    QWebEngineExtensionInfoPrivate *self,
    const QWebEngineExtensionInfoPrivate::ExtensionData *value) {
  self->m_data = *value;
}

//  reads the data member QtWebEngineCore::ExtensionManager *
//      QWebEngineExtensionInfoPrivate::m_manager
extern "C" Q_DECL_EXPORT
QtWebEngineCore::ExtensionManager *ritual_get_30QWebEngineExtensionInfoPrivate9m_manager(
    QWebEngineExtensionInfoPrivate *self) {
  return self->m_manager;
}

//  writes the data member QtWebEngineCore::ExtensionManager *
//      QWebEngineExtensionInfoPrivate::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_30QWebEngineExtensionInfoPrivate9m_manager(
    QWebEngineExtensionInfoPrivate *self,
    QtWebEngineCore::ExtensionManager *value) {
  self->m_manager = value;
}

#endif  // QT_CONFIG(webengine_extensions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(webengine_extensions)

//  the QMetaType of QWebEngineExtensionInfoPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineExtensionInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineExtensionInfoPrivate>());
}

#endif  // QT_CONFIG(webengine_extensions)
