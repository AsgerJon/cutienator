//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdrag_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qintrusivelist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickDragGrabber::Item::Item(QQuickItem *item)
extern "C" Q_DECL_EXPORT
QQuickDragGrabber::Item *ritual_ZN17QQuickDragGrabber4ItemC1EP10QQuickItem(
    QQuickItem *item) {
  return new QQuickDragGrabber::Item(item);
}

//  void QQuickDragGrabber::Item::objectDestroyedImpl(QQmlGuardImpl *guard)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragGrabber4Item19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *guard) {
  QQuickDragGrabber::Item::objectDestroyedImpl(guard);
}

//  reads the data member QIntrusiveListNode QQuickDragGrabber::Item::node
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_17QQuickDragGrabber4Item4node(
    QQuickDragGrabber::Item *self) {
  return &self->node;
}

//  writes the data member QIntrusiveListNode QQuickDragGrabber::Item::node
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickDragGrabber4Item4node(
    QQuickDragGrabber::Item *self,
    const QIntrusiveListNode *value) {
  self->node = *value;
}

#endif  // QT_CONFIG(quick_draganddrop)
#endif  // QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)

//  QQuickDragGrabber::Item::~Item()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragGrabber4ItemD1Ev(QQuickDragGrabber::Item *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_draganddrop)
#endif  // QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)

//  the QMetaType of QQuickDragGrabber::Item, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDragGrabber_Item() {
  return new QMetaType(QMetaType::fromType<QQuickDragGrabber::Item>());
}

#endif  // QT_CONFIG(quick_draganddrop)
#endif  // QT_CONFIG(quick_draganddrop)
