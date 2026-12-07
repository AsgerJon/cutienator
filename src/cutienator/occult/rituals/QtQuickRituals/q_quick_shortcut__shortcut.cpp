//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickshortcut_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(shortcut)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickshortcut_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtGui/qkeysequence.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickshortcut_p.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/private/qquickrendercontrol_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickshortcut.cpp, line 430, as _ZNK14QQuickShortcut8Shortcut7matchesEP14QShortcutEvent
inline bool QQuickShortcut::Shortcut::matches(QShortcutEvent *event) const
{
    return event->shortcutId() == id && event->key() == keySequence;
}
//  -----------------------------------------------------------------------

//  QQuickShortcut::Shortcut::Shortcut()
extern "C" Q_DECL_EXPORT
QQuickShortcut::Shortcut *ritual_ZN14QQuickShortcut8ShortcutC1Ev() {
  return new QQuickShortcut::Shortcut();
}

//  bool QQuickShortcut::Shortcut::matches(QShortcutEvent *event) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickShortcut8Shortcut7matchesEP14QShortcutEvent(
    const QQuickShortcut::Shortcut *self,
    QShortcutEvent *event) {
  return self->matches(event);
}

//  reads the data member int QQuickShortcut::Shortcut::id
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuickShortcut8Shortcut2id(QQuickShortcut::Shortcut *self) {
  return self->id;
}

//  writes the data member int QQuickShortcut::Shortcut::id
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickShortcut8Shortcut2id(
    QQuickShortcut::Shortcut *self,
    int value) {
  self->id = value;
}

//  reads the data member QVariant QQuickShortcut::Shortcut::userValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_14QQuickShortcut8Shortcut9userValue(
    QQuickShortcut::Shortcut *self) {
  return &self->userValue;
}

//  writes the data member QVariant QQuickShortcut::Shortcut::userValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickShortcut8Shortcut9userValue(
    QQuickShortcut::Shortcut *self,
    const QVariant *value) {
  self->userValue = *value;
}

//  reads the data member QKeySequence QQuickShortcut::Shortcut::keySequence
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_get_14QQuickShortcut8Shortcut11keySequence(
    QQuickShortcut::Shortcut *self) {
  return &self->keySequence;
}

//  writes the data member QKeySequence QQuickShortcut::Shortcut::keySequence
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickShortcut8Shortcut11keySequence(
    QQuickShortcut::Shortcut *self,
    const QKeySequence *value) {
  self->keySequence = *value;
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(shortcut)

//  QList<QQuickShortcut::Shortcut>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickShortcut::Shortcut> *ritual_list_make_QQuickShortcut__Shortcut() {
  return new QList<QQuickShortcut::Shortcut>();
}

//  void QList<QQuickShortcut::Shortcut>::append(const
//      QQuickShortcut::Shortcut &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickShortcut__Shortcut(
    QList<QQuickShortcut::Shortcut> *self,
    const QQuickShortcut::Shortcut *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickShortcut::Shortcut>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickShortcut__Shortcut(
    const QList<QQuickShortcut::Shortcut> *self) {
  return self->size();
}

//  const QQuickShortcut::Shortcut
//      &QList<QQuickShortcut::Shortcut>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickShortcut::Shortcut *ritual_list_at_QQuickShortcut__Shortcut(
    const QList<QQuickShortcut::Shortcut> *self,
    long long index) {
  return new QQuickShortcut::Shortcut(self->at(index));
}

//  QList<QQuickShortcut::Shortcut>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickShortcut__Shortcut(
    QList<QQuickShortcut::Shortcut> *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(shortcut)

//  QQuickShortcut::Shortcut::~Shortcut()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickShortcut8ShortcutD1Ev(QQuickShortcut::Shortcut *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(shortcut)

//  the QMetaType of QQuickShortcut::Shortcut, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShortcut_Shortcut() {
  return new QMetaType(QMetaType::fromType<QQuickShortcut::Shortcut>());
}

//  the QMetaType of QList<QQuickShortcut::Shortcut>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickShortcut__Shortcut() {
  return new QMetaType(QMetaType::fromType<QList<QQuickShortcut::Shortcut>>());
}

//  the QMetaSequence of QList<QQuickShortcut::Shortcut>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickShortcut__Shortcut() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickShortcut::Shortcut>>());
}

#endif  // QT_CONFIG(shortcut)
