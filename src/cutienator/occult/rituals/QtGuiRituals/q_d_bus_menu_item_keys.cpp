//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QDBusMenuItemKeys::~QDBusMenuItemKeys()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDBusMenuItemKeysD1Ev(QDBusMenuItemKeys *self) {
  delete self;
}

//  QList<QDBusMenuItemKeys>::QList()
extern "C" Q_DECL_EXPORT
QList<QDBusMenuItemKeys> *ritual_list_make_QDBusMenuItemKeys() {
  return new QList<QDBusMenuItemKeys>();
}

//  void QList<QDBusMenuItemKeys>::append(const QDBusMenuItemKeys &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDBusMenuItemKeys(
    QList<QDBusMenuItemKeys> *self,
    const QDBusMenuItemKeys *element) {
  self->append(*element);
}

//  qsizetype QList<QDBusMenuItemKeys>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDBusMenuItemKeys(
    const QList<QDBusMenuItemKeys> *self) {
  return self->size();
}

//  const QDBusMenuItemKeys &QList<QDBusMenuItemKeys>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDBusMenuItemKeys *ritual_list_at_QDBusMenuItemKeys(
    const QList<QDBusMenuItemKeys> *self,
    long long index) {
  return new QDBusMenuItemKeys(self->at(index));
}

//  QList<QDBusMenuItemKeys>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDBusMenuItemKeys(QList<QDBusMenuItemKeys> *self) {
  delete self;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtCore/qstring.h>

//  QDBusMenuItemKeys::QDBusMenuItemKeys()
extern "C" Q_DECL_EXPORT
QDBusMenuItemKeys *ritual_ZN17QDBusMenuItemKeysC1Ev() {
  return new QDBusMenuItemKeys();
}

//  QDBusMenuItemKeys::QDBusMenuItemKeys(const QDBusMenuItemKeys &other)
extern "C" Q_DECL_EXPORT
QDBusMenuItemKeys *ritual_ZN17QDBusMenuItemKeysC1ERKS_(
    const QDBusMenuItemKeys *other) {
  return new QDBusMenuItemKeys(*other);
}

//  reads the data member int QDBusMenuItemKeys::id
extern "C" Q_DECL_EXPORT
int ritual_get_17QDBusMenuItemKeys2id(QDBusMenuItemKeys *self) {
  return self->id;
}

//  writes the data member int QDBusMenuItemKeys::id
extern "C" Q_DECL_EXPORT
void ritual_set_17QDBusMenuItemKeys2id(QDBusMenuItemKeys *self, int value) {
  self->id = value;
}

//  reads the data member QStringList QDBusMenuItemKeys::properties
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_17QDBusMenuItemKeys10properties(
    QDBusMenuItemKeys *self) {
  return &self->properties;
}

//  writes the data member QStringList QDBusMenuItemKeys::properties
extern "C" Q_DECL_EXPORT
void ritual_set_17QDBusMenuItemKeys10properties(
    QDBusMenuItemKeys *self,
    const QList<QString> *value) {
  self->properties = *value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
