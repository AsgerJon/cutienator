//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdeliveryagent_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdeliveryagent_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickDeliveryAgentPrivate::HoverItemState::~HoverItemState()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateD1Ev(
    QQuickDeliveryAgentPrivate::HoverItemState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState()
extern "C" Q_DECL_EXPORT
QQuickDeliveryAgentPrivate::HoverItemState *ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateC1Ev() {
  return new QQuickDeliveryAgentPrivate::HoverItemState();
}

//  QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState(const
//      QQuickDeliveryAgentPrivate::HoverItemState &other)
extern "C" Q_DECL_EXPORT
QQuickDeliveryAgentPrivate::HoverItemState *ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateC1ERKS0_(
    const QQuickDeliveryAgentPrivate::HoverItemState *other) {
  return new QQuickDeliveryAgentPrivate::HoverItemState(*other);
}

//  reads the data member uint
//      QQuickDeliveryAgentPrivate::HoverItemState::hoverId
extern "C" Q_DECL_EXPORT
uint ritual_get_26QQuickDeliveryAgentPrivate14HoverItemState7hoverId(
    QQuickDeliveryAgentPrivate::HoverItemState *self) {
  return self->hoverId;
}

//  writes the data member uint
//      QQuickDeliveryAgentPrivate::HoverItemState::hoverId
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickDeliveryAgentPrivate14HoverItemState7hoverId(
    QQuickDeliveryAgentPrivate::HoverItemState *self,
    uint value) {
  self->hoverId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/qquickitem.h>

//  reads the data member QPointer<QQuickItem>
//      QQuickDeliveryAgentPrivate::HoverItemState::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_26QQuickDeliveryAgentPrivate14HoverItemState4item(
    QQuickDeliveryAgentPrivate::HoverItemState *self) {
  return (self->item).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickDeliveryAgentPrivate::HoverItemState::item
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickDeliveryAgentPrivate14HoverItemState4item(
    QQuickDeliveryAgentPrivate::HoverItemState *self,
    QQuickItem *value) {
  self->item = QPointer<QQuickItem>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickDeliveryAgentPrivate::HoverItemState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDeliveryAgentPrivate_HoverItemState() {
  return new QMetaType(QMetaType::fromType<QQuickDeliveryAgentPrivate::HoverItemState>());
}
