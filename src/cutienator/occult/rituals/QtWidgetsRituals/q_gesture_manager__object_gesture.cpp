//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgesturemanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgesturemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGestureManager::ObjectGesture::ObjectGesture(QObject *o, const
//      Qt::GestureType &g)
extern "C" Q_DECL_EXPORT
QGestureManager::ObjectGesture *ritual_ZN15QGestureManager13ObjectGestureC1EP7QObjectRKN2Qt11GestureTypeE(
    QObject *o,
    const Qt::GestureType *g) {
  return new QGestureManager::ObjectGesture(o, *g);
}

//  bool QGestureManager::ObjectGesture::operator<(const ObjectGesture &rhs)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGestureManager13ObjectGestureltERKS0_(
    const QGestureManager::ObjectGesture *self,
    const QGestureManager::ObjectGesture *rhs) {
  return self->operator<(*rhs);
}

//  reads the data member QObject * QGestureManager::ObjectGesture::object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_15QGestureManager13ObjectGesture6object(
    QGestureManager::ObjectGesture *self) {
  return self->object;
}

//  writes the data member QObject * QGestureManager::ObjectGesture::object
extern "C" Q_DECL_EXPORT
void ritual_set_15QGestureManager13ObjectGesture6object(
    QGestureManager::ObjectGesture *self,
    QObject *value) {
  self->object = value;
}

//  reads the data member Qt::GestureType
//      QGestureManager::ObjectGesture::gesture
extern "C" Q_DECL_EXPORT
Qt::GestureType ritual_get_15QGestureManager13ObjectGesture7gesture(
    QGestureManager::ObjectGesture *self) {
  return self->gesture;
}

//  writes the data member Qt::GestureType
//      QGestureManager::ObjectGesture::gesture
extern "C" Q_DECL_EXPORT
void ritual_set_15QGestureManager13ObjectGesture7gesture(
    QGestureManager::ObjectGesture *self,
    Qt::GestureType value) {
  self->gesture = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_GESTURES)

//  QGestureManager::ObjectGesture::~ObjectGesture()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGestureManager13ObjectGestureD1Ev(
    QGestureManager::ObjectGesture *self) {
  delete self;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  the QMetaType of QGestureManager::ObjectGesture, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGestureManager_ObjectGesture() {
  return new QMetaType(QMetaType::fromType<QGestureManager::ObjectGesture>());
}

#endif  // !defined(QT_NO_GESTURES)
