//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicknativeicon_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicknativeicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicknativeicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 9, as _ZNK16QQuickNativeIcon6sourceEv
inline QUrl QQuickNativeIcon::source() const
{
    return m_source;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 14, as _ZN16QQuickNativeIcon9setSourceERK4QUrl
inline void QQuickNativeIcon::setSource(const QUrl& source)
{
    m_source = source;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 19, as _ZNK16QQuickNativeIcon4nameEv
inline QString QQuickNativeIcon::name() const
{
    return m_name;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 24, as _ZN16QQuickNativeIcon7setNameERK7QString
inline void QQuickNativeIcon::setName(const QString& name)
{
    m_name = name;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 29, as _ZNK16QQuickNativeIcon6isMaskEv
inline bool QQuickNativeIcon::isMask() const
{
    return m_mask;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 34, as _ZN16QQuickNativeIcon7setMaskEb
inline void QQuickNativeIcon::setMask(bool mask)
{
    m_mask = mask;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 39, as _ZNK16QQuickNativeIconeqERKS_
inline bool QQuickNativeIcon::operator==(const QQuickNativeIcon &other) const
{
    return m_source == other.m_source && m_name == other.m_name && m_mask == other.m_mask;
}

//  from ../qtdeclarative/src/quicktemplates/qquicknativeicon.cpp, line 44, as _ZNK16QQuickNativeIconneERKS_
inline bool QQuickNativeIcon::operator!=(const QQuickNativeIcon &other) const
{
    return !(*this == other);
}
//  -----------------------------------------------------------------------

//  void QQuickNativeIcon::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickNativeIcon22qt_qmlMarker_anonymousEv(
    QQuickNativeIcon *self) {
  self->qt_qmlMarker_anonymous();
}

//  QUrl QQuickNativeIcon::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK16QQuickNativeIcon6sourceEv(const QQuickNativeIcon *self) {
  return new QUrl(self->source());
}

//  void QQuickNativeIcon::setSource(const QUrl &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickNativeIcon9setSourceERK4QUrl(
    QQuickNativeIcon *self,
    const QUrl *source) {
  self->setSource(*source);
}

//  QString QQuickNativeIcon::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQuickNativeIcon4nameEv(const QQuickNativeIcon *self) {
  return new QString(self->name());
}

//  void QQuickNativeIcon::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickNativeIcon7setNameERK7QString(
    QQuickNativeIcon *self,
    const QString *name) {
  self->setName(*name);
}

//  bool QQuickNativeIcon::isMask() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickNativeIcon6isMaskEv(const QQuickNativeIcon *self) {
  return self->isMask();
}

//  void QQuickNativeIcon::setMask(bool mask)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickNativeIcon7setMaskEb(
    QQuickNativeIcon *self,
    bool mask) {
  self->setMask(mask);
}

//  bool QQuickNativeIcon::operator==(const QQuickNativeIcon &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickNativeIconeqERKS_(
    const QQuickNativeIcon *self,
    const QQuickNativeIcon *other) {
  return self->operator==(*other);
}

//  bool QQuickNativeIcon::operator!=(const QQuickNativeIcon &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickNativeIconneERKS_(
    const QQuickNativeIcon *self,
    const QQuickNativeIcon *other) {
  return self->operator!=(*other);
}

//  QQuickNativeIcon::~QQuickNativeIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickNativeIconD1Ev(QQuickNativeIcon *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickNativeIcon::QQuickNativeIcon()
extern "C" Q_DECL_EXPORT
QQuickNativeIcon *ritual_ZN16QQuickNativeIconC1Ev() {
  return new QQuickNativeIcon();
}

//  QQuickNativeIcon::QQuickNativeIcon(const QQuickNativeIcon &other)
extern "C" Q_DECL_EXPORT
QQuickNativeIcon *ritual_ZN16QQuickNativeIconC1ERKS_(
    const QQuickNativeIcon *other) {
  return new QQuickNativeIcon(*other);
}

//  reads the data member bool QQuickNativeIcon::m_mask
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickNativeIcon6m_mask(QQuickNativeIcon *self) {
  return self->m_mask;
}

//  writes the data member bool QQuickNativeIcon::m_mask
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickNativeIcon6m_mask(
    QQuickNativeIcon *self,
    bool value) {
  self->m_mask = value;
}

//  reads the data member QUrl QQuickNativeIcon::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_16QQuickNativeIcon8m_source(QQuickNativeIcon *self) {
  return &self->m_source;
}

//  writes the data member QUrl QQuickNativeIcon::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickNativeIcon8m_source(
    QQuickNativeIcon *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QString QQuickNativeIcon::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QQuickNativeIcon6m_name(QQuickNativeIcon *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQuickNativeIcon::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickNativeIcon6m_name(
    QQuickNativeIcon *self,
    const QString *value) {
  self->m_name = *value;
}
