//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineaction_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/private/qquickwebengineaction_p.h>
#include <QtWebEngineQuick/private/qquickwebengineaction_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/private/qquickwebengineaction_p.h>
#include <QtWebEngineQuick/private/qquickwebengineaction_p_p.h>
#include <QtWebEngineQuick/private/qquickwebengineview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/webenginequick/api/qquickwebengineaction.cpp, line 43, as _ZN28QQuickWebEngineActionPrivateC1ERK8QVariantRK7QStringS5_b
inline QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const QVariant &data, const QString &text, const QString &iconName, bool enabled)
    : m_data(data)
    , m_text(text)
    , m_iconName(iconName)
    , m_enabled(enabled)
{
}

//  from ../qtwebengine/src/webenginequick/api/qquickwebengineaction.cpp, line 51, as _ZN28QQuickWebEngineActionPrivateD1Ev
inline QQuickWebEngineActionPrivate::~QQuickWebEngineActionPrivate()
{
}

//  from ../qtwebengine/src/webenginequick/api/qquickwebengineaction.cpp, line 55, as _ZN28QQuickWebEngineActionPrivate10setEnabledEb
inline void QQuickWebEngineActionPrivate::setEnabled(bool enabled)
{
    Q_Q(QQuickWebEngineAction);
    if (m_enabled == enabled)
        return;
    m_enabled = enabled;
    emit q->enabledChanged();
}

//  from ../qtwebengine/src/webenginequick/api/qquickwebengineaction.cpp, line 64, as _ZNK28QQuickWebEngineActionPrivate4dataEv
inline QVariant QQuickWebEngineActionPrivate::data() const
{
    return m_data;
}

//  from ../qtwebengine/src/webenginequick/api/qquickwebengineaction.cpp, line 69, as _ZN28QQuickWebEngineActionPrivate7triggerEv
inline void QQuickWebEngineActionPrivate::trigger()
{
    Q_Q(QQuickWebEngineAction);
    if (QQuickWebEngineView *view = static_cast<QQuickWebEngineView*>(q->parent())) {
        view->triggerWebAction(static_cast<QQuickWebEngineView::WebAction>(data().toInt()));
    }
}
//  -----------------------------------------------------------------------

//  QQuickWebEngineAction *QQuickWebEngineActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickWebEngineAction *ritual_ZN28QQuickWebEngineActionPrivate6q_funcEv(
    QQuickWebEngineActionPrivate *self) {
  return self->q_func();
}

//  const QQuickWebEngineAction *QQuickWebEngineActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickWebEngineAction *ritual_ZNK28QQuickWebEngineActionPrivate6q_funcEv(
    const QQuickWebEngineActionPrivate *self) {
  return self->q_func();
}

//  QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const QVariant
//      &data, const QString &text, const QString &iconName, bool enabled)
extern "C" Q_DECL_EXPORT
QQuickWebEngineActionPrivate *ritual_ZN28QQuickWebEngineActionPrivateC1ERK8QVariantRK7QStringS5_b(
    const QVariant *data,
    const QString *text,
    const QString *iconName,
    bool enabled) {
  return new QQuickWebEngineActionPrivate(*data, *text, *iconName, enabled);
}

//  QQuickWebEngineActionPrivate::~QQuickWebEngineActionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickWebEngineActionPrivateD1Ev(
    QQuickWebEngineActionPrivate *self) {
  delete self;
}

//  void QQuickWebEngineActionPrivate::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickWebEngineActionPrivate10setEnabledEb(
    QQuickWebEngineActionPrivate *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  QVariant QQuickWebEngineActionPrivate::data() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK28QQuickWebEngineActionPrivate4dataEv(
    const QQuickWebEngineActionPrivate *self) {
  return new QVariant(self->data());
}

//  void QQuickWebEngineActionPrivate::trigger()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickWebEngineActionPrivate7triggerEv(
    QQuickWebEngineActionPrivate *self) {
  self->trigger();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const
//      QQuickWebEngineActionPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickWebEngineActionPrivate *ritual_ZN28QQuickWebEngineActionPrivateC1ERKS_(
    const QQuickWebEngineActionPrivate *other) {
  return new QQuickWebEngineActionPrivate(*other);
}

//  reads the data member QVariant QQuickWebEngineActionPrivate::m_data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_28QQuickWebEngineActionPrivate6m_data(
    QQuickWebEngineActionPrivate *self) {
  return &self->m_data;
}

//  writes the data member QVariant QQuickWebEngineActionPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickWebEngineActionPrivate6m_data(
    QQuickWebEngineActionPrivate *self,
    const QVariant *value) {
  self->m_data = *value;
}

//  reads the data member QString QQuickWebEngineActionPrivate::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QQuickWebEngineActionPrivate6m_text(
    QQuickWebEngineActionPrivate *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QQuickWebEngineActionPrivate::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickWebEngineActionPrivate6m_text(
    QQuickWebEngineActionPrivate *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QString QQuickWebEngineActionPrivate::m_iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QQuickWebEngineActionPrivate10m_iconName(
    QQuickWebEngineActionPrivate *self) {
  return new QString(self->m_iconName);
}

//  writes the data member QString QQuickWebEngineActionPrivate::m_iconName
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickWebEngineActionPrivate10m_iconName(
    QQuickWebEngineActionPrivate *self,
    const QString *value) {
  self->m_iconName = *value;
}

//  reads the data member bool QQuickWebEngineActionPrivate::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQuickWebEngineActionPrivate9m_enabled(
    QQuickWebEngineActionPrivate *self) {
  return self->m_enabled;
}

//  writes the data member bool QQuickWebEngineActionPrivate::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickWebEngineActionPrivate9m_enabled(
    QQuickWebEngineActionPrivate *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member QQuickWebEngineAction *
//      QQuickWebEngineActionPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QQuickWebEngineAction *ritual_get_28QQuickWebEngineActionPrivate5q_ptr(
    QQuickWebEngineActionPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QQuickWebEngineAction *
//      QQuickWebEngineActionPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickWebEngineActionPrivate5q_ptr(
    QQuickWebEngineActionPrivate *self,
    QQuickWebEngineAction *value) {
  self->q_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWebEngineActionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWebEngineActionPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickWebEngineActionPrivate>());
}
