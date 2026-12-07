//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickItemViewPrivate::ChangeResult::ChangeResult()
extern "C" Q_DECL_EXPORT
QQuickItemViewPrivate::ChangeResult *ritual_ZN21QQuickItemViewPrivate12ChangeResultC1Ev() {
  return new QQuickItemViewPrivate::ChangeResult();
}

//  QQuickItemViewPrivate::ChangeResult::ChangeResult(const
//      QQmlNullableValue<qreal> &p)
extern "C" Q_DECL_EXPORT
QQuickItemViewPrivate::ChangeResult *ritual_ZN21QQuickItemViewPrivate12ChangeResultC1ERK17QQmlNullableValueIdE(
    const QQmlNullableValue<qreal> *p) {
  return new QQuickItemViewPrivate::ChangeResult(*p);
}

//  ChangeResult &QQuickItemViewPrivate::ChangeResult::operator+=(const
//      ChangeResult &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickItemViewPrivate12ChangeResultpLERKS0_(
    QQuickItemViewPrivate::ChangeResult *self,
    const QQuickItemViewPrivate::ChangeResult *other) {
  self->operator+=(*other);
}

//  void QQuickItemViewPrivate::ChangeResult::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickItemViewPrivate12ChangeResult5resetEv(
    QQuickItemViewPrivate::ChangeResult *self) {
  self->reset();
}

//  QQuickItemViewPrivate::ChangeResult::~ChangeResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickItemViewPrivate12ChangeResultD1Ev(
    QQuickItemViewPrivate::ChangeResult *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  QQuickItemViewPrivate::ChangeResult::ChangeResult(const
//      QQuickItemViewPrivate::ChangeResult &other)
extern "C" Q_DECL_EXPORT
QQuickItemViewPrivate::ChangeResult *ritual_ZN21QQuickItemViewPrivate12ChangeResultC1ERKS0_(
    const QQuickItemViewPrivate::ChangeResult *other) {
  return new QQuickItemViewPrivate::ChangeResult(*other);
}

//  reads the data member bool
//      QQuickItemViewPrivate::ChangeResult::changedFirstItem
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickItemViewPrivate12ChangeResult16changedFirstItem(
    QQuickItemViewPrivate::ChangeResult *self) {
  return self->changedFirstItem;
}

//  writes the data member bool
//      QQuickItemViewPrivate::ChangeResult::changedFirstItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate12ChangeResult16changedFirstItem(
    QQuickItemViewPrivate::ChangeResult *self,
    bool value) {
  self->changedFirstItem = value;
}

//  reads the data member qreal
//      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickItemViewPrivate12ChangeResult27sizeChangesBeforeVisiblePos(
    QQuickItemViewPrivate::ChangeResult *self) {
  return self->sizeChangesBeforeVisiblePos;
}

//  writes the data member qreal
//      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate12ChangeResult27sizeChangesBeforeVisiblePos(
    QQuickItemViewPrivate::ChangeResult *self,
    qreal value) {
  self->sizeChangesBeforeVisiblePos = value;
}

//  reads the data member qreal
//      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickItemViewPrivate12ChangeResult26sizeChangesAfterVisiblePos(
    QQuickItemViewPrivate::ChangeResult *self) {
  return self->sizeChangesAfterVisiblePos;
}

//  writes the data member qreal
//      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate12ChangeResult26sizeChangesAfterVisiblePos(
    QQuickItemViewPrivate::ChangeResult *self,
    qreal value) {
  self->sizeChangesAfterVisiblePos = value;
}

//  reads the data member int
//      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickItemViewPrivate12ChangeResult24countChangeBeforeVisible(
    QQuickItemViewPrivate::ChangeResult *self) {
  return self->countChangeBeforeVisible;
}

//  writes the data member int
//      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate12ChangeResult24countChangeBeforeVisible(
    QQuickItemViewPrivate::ChangeResult *self,
    int value) {
  self->countChangeBeforeVisible = value;
}

//  reads the data member int
//      QQuickItemViewPrivate::ChangeResult::countChangeAfterVisibleItems
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickItemViewPrivate12ChangeResult28countChangeAfterVisibleItems(
    QQuickItemViewPrivate::ChangeResult *self) {
  return self->countChangeAfterVisibleItems;
}

//  writes the data member int
//      QQuickItemViewPrivate::ChangeResult::countChangeAfterVisibleItems
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickItemViewPrivate12ChangeResult28countChangeAfterVisibleItems(
    QQuickItemViewPrivate::ChangeResult *self,
    int value) {
  self->countChangeAfterVisibleItems = value;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  the QMetaType of QQuickItemViewPrivate::ChangeResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemViewPrivate_ChangeResult() {
  return new QMetaType(QMetaType::fromType<QQuickItemViewPrivate::ChangeResult>());
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)
