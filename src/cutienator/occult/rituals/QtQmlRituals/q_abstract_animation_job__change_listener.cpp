//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qabstractanimationjob_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qabstractanimationjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractAnimationJob::ChangeListener::ChangeListener(QAnimationJobChange
//      Listener *l, QAbstractAnimationJob::ChangeTypes t)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob::ChangeListener *ritual_ZN21QAbstractAnimationJob14ChangeListenerC1EP27QAnimationJobChangeListener6QFlagsINS_10ChangeTypeEE(
    QAnimationJobChangeListener *l,
    int t) {
  return new QAbstractAnimationJob::ChangeListener(
      l,
      QFlags<QAbstractAnimationJob::ChangeType>::fromInt(t));
}

//  bool QAbstractAnimationJob::ChangeListener::operator==(const
//      ChangeListener &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QAbstractAnimationJob14ChangeListenereqERKS0_(
    const QAbstractAnimationJob::ChangeListener *self,
    const QAbstractAnimationJob::ChangeListener *other) {
  return self->operator==(*other);
}

//  reads the data member QAnimationJobChangeListener *
//      QAbstractAnimationJob::ChangeListener::listener
extern "C" Q_DECL_EXPORT
QAnimationJobChangeListener *ritual_get_21QAbstractAnimationJob14ChangeListener8listener(
    QAbstractAnimationJob::ChangeListener *self) {
  return self->listener;
}

//  writes the data member QAnimationJobChangeListener *
//      QAbstractAnimationJob::ChangeListener::listener
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractAnimationJob14ChangeListener8listener(
    QAbstractAnimationJob::ChangeListener *self,
    QAnimationJobChangeListener *value) {
  self->listener = value;
}

//  reads the data member QAbstractAnimationJob::ChangeTypes
//      QAbstractAnimationJob::ChangeListener::types
extern "C" Q_DECL_EXPORT
int ritual_get_21QAbstractAnimationJob14ChangeListener5types(
    QAbstractAnimationJob::ChangeListener *self) {
  return static_cast<int>(self->types.toInt());
}

//  writes the data member QAbstractAnimationJob::ChangeTypes
//      QAbstractAnimationJob::ChangeListener::types
extern "C" Q_DECL_EXPORT
void ritual_set_21QAbstractAnimationJob14ChangeListener5types(
    QAbstractAnimationJob::ChangeListener *self,
    int value) {
  self->types = QFlags<QAbstractAnimationJob::ChangeType>::fromInt(value);
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)

//  QAbstractAnimationJob::ChangeListener::~ChangeListener()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractAnimationJob14ChangeListenerD1Ev(
    QAbstractAnimationJob::ChangeListener *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)

//  the QMetaType of QAbstractAnimationJob::ChangeListener, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractAnimationJob_ChangeListener() {
  return new QMetaType(QMetaType::fromType<QAbstractAnimationJob::ChangeListener>());
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)
