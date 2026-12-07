//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qobjectpicker_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qobjectpicker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QObjectPickerEvent::~QObjectPickerEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QObjectPickerEventD1Ev(
    Qt3DRender::QObjectPickerEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::QObjectPickerEvent::QObjectPickerEvent()
extern "C" Q_DECL_EXPORT
Qt3DRender::QObjectPickerEvent *ritual_ZN10Qt3DRender18QObjectPickerEventC1Ev() {
  return new Qt3DRender::QObjectPickerEvent();
}

//  Qt3DRender::QObjectPickerEvent::QObjectPickerEvent(const
//      Qt3DRender::QObjectPickerEvent &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QObjectPickerEvent *ritual_ZN10Qt3DRender18QObjectPickerEventC1ERKS0_(
    const Qt3DRender::QObjectPickerEvent *other) {
  return new Qt3DRender::QObjectPickerEvent(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::QObjectPickerEvent::viewportNodeId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender18QObjectPickerEvent14viewportNodeId(
    Qt3DRender::QObjectPickerEvent *self) {
  return &self->viewportNodeId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::QObjectPickerEvent::viewportNodeId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QObjectPickerEvent14viewportNodeId(
    Qt3DRender::QObjectPickerEvent *self,
    const Qt3DCore::QNodeId *value) {
  self->viewportNodeId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qpickevent.h>

//  reads the data member QPickEventPtr Qt3DRender::QObjectPickerEvent::event
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QPickEvent> *ritual_get_10Qt3DRender18QObjectPickerEvent5event(
    Qt3DRender::QObjectPickerEvent *self) {
  return new QSharedPointer<Qt3DRender::QPickEvent>(self->event);
}

//  writes the data member QPickEventPtr
//      Qt3DRender::QObjectPickerEvent::event
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QObjectPickerEvent5event(
    Qt3DRender::QObjectPickerEvent *self,
    const QSharedPointer<Qt3DRender::QPickEvent> *value) {
  self->event = value ? *value : QSharedPointer<Qt3DRender::QPickEvent>();
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickEvent *ritual_get_Qt3DRender_QObjectPickerEvent__qsp_Qt3DRender_QPickEvent(
    QSharedPointer<Qt3DRender::QPickEvent> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QPickEvent> *ritual_share_Qt3DRender_QObjectPickerEvent__qsp_Qt3DRender_QPickEvent(
    Qt3DRender::QPickEvent *self) {
  return new QSharedPointer<Qt3DRender::QPickEvent>(self);
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QObjectPickerEvent__qsp_Qt3DRender_QPickEvent(
    QSharedPointer<Qt3DRender::QPickEvent> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QObjectPickerEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QObjectPickerEvent() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QObjectPickerEvent>());
}
