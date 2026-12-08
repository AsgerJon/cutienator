//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>

//  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const QString
//      &fileName)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::FileOpenEvent *ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERK7QString(
    const QString *fileName) {
  return new QWindowSystemInterfacePrivate::FileOpenEvent(*fileName);
}

//  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const QUrl
//      &url)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::FileOpenEvent *ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERK4QUrl(
    const QUrl *url) {
  return new QWindowSystemInterfacePrivate::FileOpenEvent(*url);
}

//  QWindowSystemInterfacePrivate::FileOpenEvent::~FileOpenEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventD1Ev(
    QWindowSystemInterfacePrivate::FileOpenEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
//      QWindowSystemInterfacePrivate::FileOpenEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::FileOpenEvent *ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::FileOpenEvent *other) {
  return new QWindowSystemInterfacePrivate::FileOpenEvent(*other);
}

//  reads the data member QUrl
//      QWindowSystemInterfacePrivate::FileOpenEvent::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_29QWindowSystemInterfacePrivate13FileOpenEvent3url(
    QWindowSystemInterfacePrivate::FileOpenEvent *self) {
  return &self->url;
}

//  writes the data member QUrl
//      QWindowSystemInterfacePrivate::FileOpenEvent::url
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate13FileOpenEvent3url(
    QWindowSystemInterfacePrivate::FileOpenEvent *self,
    const QUrl *value) {
  self->url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::FileOpenEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_FileOpenEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::FileOpenEvent>());
}
