//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbustraytypes_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbustraytypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXdgDBusToolTipStruct::~QXdgDBusToolTipStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QXdgDBusToolTipStructD1Ev(QXdgDBusToolTipStruct *self) {
  delete self;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QXdgDBusToolTipStruct::QXdgDBusToolTipStruct()
extern "C" Q_DECL_EXPORT
QXdgDBusToolTipStruct *ritual_ZN21QXdgDBusToolTipStructC1Ev() {
  return new QXdgDBusToolTipStruct();
}

//  QXdgDBusToolTipStruct::QXdgDBusToolTipStruct(const QXdgDBusToolTipStruct
//      &other)
extern "C" Q_DECL_EXPORT
QXdgDBusToolTipStruct *ritual_ZN21QXdgDBusToolTipStructC1ERKS_(
    const QXdgDBusToolTipStruct *other) {
  return new QXdgDBusToolTipStruct(*other);
}

//  reads the data member QString QXdgDBusToolTipStruct::icon
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QXdgDBusToolTipStruct4icon(
    QXdgDBusToolTipStruct *self) {
  return new QString(self->icon);
}

//  writes the data member QString QXdgDBusToolTipStruct::icon
extern "C" Q_DECL_EXPORT
void ritual_set_21QXdgDBusToolTipStruct4icon(
    QXdgDBusToolTipStruct *self,
    const QString *value) {
  self->icon = *value;
}

//  reads the data member QXdgDBusImageVector QXdgDBusToolTipStruct::image
extern "C" Q_DECL_EXPORT
QList<QXdgDBusImageStruct> *ritual_get_21QXdgDBusToolTipStruct5image(
    QXdgDBusToolTipStruct *self) {
  return &self->image;
}

//  writes the data member QXdgDBusImageVector QXdgDBusToolTipStruct::image
extern "C" Q_DECL_EXPORT
void ritual_set_21QXdgDBusToolTipStruct5image(
    QXdgDBusToolTipStruct *self,
    const QList<QXdgDBusImageStruct> *value) {
  self->image = *value;
}

//  reads the data member QString QXdgDBusToolTipStruct::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QXdgDBusToolTipStruct5title(
    QXdgDBusToolTipStruct *self) {
  return new QString(self->title);
}

//  writes the data member QString QXdgDBusToolTipStruct::title
extern "C" Q_DECL_EXPORT
void ritual_set_21QXdgDBusToolTipStruct5title(
    QXdgDBusToolTipStruct *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member QString QXdgDBusToolTipStruct::subTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QXdgDBusToolTipStruct8subTitle(
    QXdgDBusToolTipStruct *self) {
  return new QString(self->subTitle);
}

//  writes the data member QString QXdgDBusToolTipStruct::subTitle
extern "C" Q_DECL_EXPORT
void ritual_set_21QXdgDBusToolTipStruct8subTitle(
    QXdgDBusToolTipStruct *self,
    const QString *value) {
  self->subTitle = *value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  the QMetaType of QXdgDBusToolTipStruct, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXdgDBusToolTipStruct() {
  return new QMetaType(QMetaType::fromType<QXdgDBusToolTipStruct>());
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
