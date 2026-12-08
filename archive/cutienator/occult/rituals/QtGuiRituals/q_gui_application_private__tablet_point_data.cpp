//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qguiapplication_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qguiapplication_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGuiApplicationPrivate::TabletPointData::TabletPointData(qint64 devId)
extern "C" Q_DECL_EXPORT
QGuiApplicationPrivate::TabletPointData *ritual_ZN22QGuiApplicationPrivate15TabletPointDataC1Ex(
    qint64 devId) {
  return new QGuiApplicationPrivate::TabletPointData(devId);
}

//  QGuiApplicationPrivate::TabletPointData::~TabletPointData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGuiApplicationPrivate15TabletPointDataD1Ev(
    QGuiApplicationPrivate::TabletPointData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGuiApplicationPrivate::TabletPointData::TabletPointData(const
//      QGuiApplicationPrivate::TabletPointData &other)
extern "C" Q_DECL_EXPORT
QGuiApplicationPrivate::TabletPointData *ritual_ZN22QGuiApplicationPrivate15TabletPointDataC1ERKS0_(
    const QGuiApplicationPrivate::TabletPointData *other) {
  return new QGuiApplicationPrivate::TabletPointData(*other);
}

//  reads the data member qint64
//      QGuiApplicationPrivate::TabletPointData::deviceId
extern "C" Q_DECL_EXPORT
qint64 ritual_get_22QGuiApplicationPrivate15TabletPointData8deviceId(
    QGuiApplicationPrivate::TabletPointData *self) {
  return self->deviceId;
}

//  writes the data member qint64
//      QGuiApplicationPrivate::TabletPointData::deviceId
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate15TabletPointData8deviceId(
    QGuiApplicationPrivate::TabletPointData *self,
    qint64 value) {
  self->deviceId = value;
}

//  reads the data member Qt::MouseButtons
//      QGuiApplicationPrivate::TabletPointData::state
extern "C" Q_DECL_EXPORT
int ritual_get_22QGuiApplicationPrivate15TabletPointData5state(
    QGuiApplicationPrivate::TabletPointData *self) {
  return static_cast<int>(self->state.toInt());
}

//  writes the data member Qt::MouseButtons
//      QGuiApplicationPrivate::TabletPointData::state
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate15TabletPointData5state(
    QGuiApplicationPrivate::TabletPointData *self,
    int value) {
  self->state = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member QWindow *
//      QGuiApplicationPrivate::TabletPointData::target
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_22QGuiApplicationPrivate15TabletPointData6target(
    QGuiApplicationPrivate::TabletPointData *self) {
  return self->target;
}

//  writes the data member QWindow *
//      QGuiApplicationPrivate::TabletPointData::target
extern "C" Q_DECL_EXPORT
void ritual_set_22QGuiApplicationPrivate15TabletPointData6target(
    QGuiApplicationPrivate::TabletPointData *self,
    QWindow *value) {
  self->target = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGuiApplicationPrivate::TabletPointData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGuiApplicationPrivate_TabletPointData() {
  return new QMetaType(QMetaType::fromType<QGuiApplicationPrivate::TabletPointData>());
}
