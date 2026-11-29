//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformicon_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtLabsPlatform/QtLabsPlatform>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/private/qquicklabsplatformicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 9, as _ZNK22QQuickLabsPlatformIcon6sourceEv
inline QUrl QQuickLabsPlatformIcon::source() const
{
    return m_source;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 14, as _ZN22QQuickLabsPlatformIcon9setSourceERK4QUrl
inline void QQuickLabsPlatformIcon::setSource(const QUrl& source)
{
    m_source = source;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 19, as _ZNK22QQuickLabsPlatformIcon4nameEv
inline QString QQuickLabsPlatformIcon::name() const
{
    return m_name;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 24, as _ZN22QQuickLabsPlatformIcon7setNameERK7QString
inline void QQuickLabsPlatformIcon::setName(const QString& name)
{
    m_name = name;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 29, as _ZNK22QQuickLabsPlatformIcon6isMaskEv
inline bool QQuickLabsPlatformIcon::isMask() const
{
    return m_mask;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 34, as _ZN22QQuickLabsPlatformIcon7setMaskEb
inline void QQuickLabsPlatformIcon::setMask(bool mask)
{
    m_mask = mask;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 39, as _ZNK22QQuickLabsPlatformIconeqERKS_
inline bool QQuickLabsPlatformIcon::operator==(const QQuickLabsPlatformIcon &other) const
{
    return m_source == other.m_source && m_name == other.m_name && m_mask == other.m_mask;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformicon.cpp, line 44, as _ZNK22QQuickLabsPlatformIconneERKS_
inline bool QQuickLabsPlatformIcon::operator!=(const QQuickLabsPlatformIcon &other) const
{
    return !(*this == other);
}
//  -----------------------------------------------------------------------

//  void QQuickLabsPlatformIcon::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickLabsPlatformIcon22qt_qmlMarker_anonymousEv(
    QQuickLabsPlatformIcon *self) {
  self->qt_qmlMarker_anonymous();
}

//  QUrl QQuickLabsPlatformIcon::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK22QQuickLabsPlatformIcon6sourceEv(
    const QQuickLabsPlatformIcon *self) {
  return new QUrl(self->source());
}

//  void QQuickLabsPlatformIcon::setSource(const QUrl &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickLabsPlatformIcon9setSourceERK4QUrl(
    QQuickLabsPlatformIcon *self,
    const QUrl *source) {
  self->setSource(*source);
}

//  QString QQuickLabsPlatformIcon::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickLabsPlatformIcon4nameEv(
    const QQuickLabsPlatformIcon *self) {
  return new QString(self->name());
}

//  void QQuickLabsPlatformIcon::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickLabsPlatformIcon7setNameERK7QString(
    QQuickLabsPlatformIcon *self,
    const QString *name) {
  self->setName(*name);
}

//  bool QQuickLabsPlatformIcon::isMask() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickLabsPlatformIcon6isMaskEv(
    const QQuickLabsPlatformIcon *self) {
  return self->isMask();
}

//  void QQuickLabsPlatformIcon::setMask(bool mask)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickLabsPlatformIcon7setMaskEb(
    QQuickLabsPlatformIcon *self,
    bool mask) {
  self->setMask(mask);
}

//  bool QQuickLabsPlatformIcon::operator==(const QQuickLabsPlatformIcon
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickLabsPlatformIconeqERKS_(
    const QQuickLabsPlatformIcon *self,
    const QQuickLabsPlatformIcon *other) {
  return self->operator==(*other);
}

//  bool QQuickLabsPlatformIcon::operator!=(const QQuickLabsPlatformIcon
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickLabsPlatformIconneERKS_(
    const QQuickLabsPlatformIcon *self,
    const QQuickLabsPlatformIcon *other) {
  return self->operator!=(*other);
}

//  QQuickLabsPlatformIcon::~QQuickLabsPlatformIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickLabsPlatformIconD1Ev(QQuickLabsPlatformIcon *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickLabsPlatformIcon::QQuickLabsPlatformIcon()
extern "C" Q_DECL_EXPORT
QQuickLabsPlatformIcon *ritual_ZN22QQuickLabsPlatformIconC1Ev() {
  return new QQuickLabsPlatformIcon();
}

//  QQuickLabsPlatformIcon::QQuickLabsPlatformIcon(const
//      QQuickLabsPlatformIcon &other)
extern "C" Q_DECL_EXPORT
QQuickLabsPlatformIcon *ritual_ZN22QQuickLabsPlatformIconC1ERKS_(
    const QQuickLabsPlatformIcon *other) {
  return new QQuickLabsPlatformIcon(*other);
}

//  reads the data member bool QQuickLabsPlatformIcon::m_mask
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickLabsPlatformIcon6m_mask(
    QQuickLabsPlatformIcon *self) {
  return self->m_mask;
}

//  writes the data member bool QQuickLabsPlatformIcon::m_mask
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickLabsPlatformIcon6m_mask(
    QQuickLabsPlatformIcon *self,
    bool value) {
  self->m_mask = value;
}

//  reads the data member QUrl QQuickLabsPlatformIcon::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_22QQuickLabsPlatformIcon8m_source(
    QQuickLabsPlatformIcon *self) {
  return &self->m_source;
}

//  writes the data member QUrl QQuickLabsPlatformIcon::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickLabsPlatformIcon8m_source(
    QQuickLabsPlatformIcon *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QString QQuickLabsPlatformIcon::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickLabsPlatformIcon6m_name(
    QQuickLabsPlatformIcon *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQuickLabsPlatformIcon::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickLabsPlatformIcon6m_name(
    QQuickLabsPlatformIcon *self,
    const QString *value) {
  self->m_name = *value;
}
