//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktumbler_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicktumbler_p.h>
#include <QtQuickTemplates2/private/qquicktumbler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicktumbler_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtQml/qqmlinfo.h>
#include <QtQuick/private/qquickflickable_p.h>
#include <QtQuickTemplates2/private/qquickcontrol_p_p.h>
#include <QtQuickTemplates2/private/qquicktumbler_p_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquicktumbler.cpp, line 64, as local:qquicktumbler.cpp:delegateHeight
namespace {
static inline qreal delegateHeight(const QQuickTumbler *tumbler)
    {
        return tumbler->availableHeight() / tumbler->visibleItemCount();
    }
}  // namespace

//  from ../qtdeclarative/src/quicktemplates/qquicktumbler.cpp, line 932, as _ZN28QQuickTumblerAttachedPrivate4initEP10QQuickItem
inline void QQuickTumblerAttachedPrivate::init(QQuickItem *delegateItem)
{
    Q_Q(QQuickTumblerAttached);
    if (!delegateItem->parentItem()) {
        qmlWarning(q) << "Tumbler: attached properties must be accessed through a delegate item that has a parent";
        return;
    }

    QVariant indexContextProperty = qmlContext(delegateItem)->contextProperty(QStringLiteral("index"));
    if (!indexContextProperty.isValid()) {
        qmlWarning(q) << "Tumbler: attempting to access attached property on item without an \"index\" property";
        return;
    }

    index = indexContextProperty.toInt();

    QQuickItem *parentItem = delegateItem;
    while ((parentItem = parentItem->parentItem())) {
        if ((tumbler = qobject_cast<QQuickTumbler*>(parentItem)))
            break;
    }
}

//  from ../qtdeclarative/src/quicktemplates/qquicktumbler.cpp, line 955, as _ZN28QQuickTumblerAttachedPrivate21calculateDisplacementEv
inline void QQuickTumblerAttachedPrivate::calculateDisplacement()
{
    const qreal previousDisplacement = displacement;
    displacement = 0;

    if (!tumbler) {
        // Can happen if the attached properties are accessed on the wrong type of item or the tumbler was destroyed.
        // We don't want to emit the change signal though, as this could cause warnings about Tumbler.tumbler being null.
        return;
    }

    // Can happen if there is no ListView or PathView within the contentItem.
    QQuickTumblerPrivate *tumblerPrivate = QQuickTumblerPrivate::get(tumbler);
    if (!tumblerPrivate->viewContentItem) {
        emitIfDisplacementChanged(previousDisplacement, displacement);
        return;
    }

    // The attached property gets created before our count is updated, so just cheat here
    // to avoid having to listen to count changes.
    const int count = tumblerPrivate->view->property("count").toInt();
    // This can happen in tests, so it may happen in normal usage too.
    if (count == 0) {
        emitIfDisplacementChanged(previousDisplacement, displacement);
        return;
    }

    if (tumblerPrivate->viewContentItemType == QQuickTumblerPrivate::PathViewContentItem) {
        const qreal offset = tumblerPrivate->viewOffset;

        displacement = count > 1 ? count - index - offset : 0;
        // Don't add 1 if count <= visibleItemCount
        const int visibleItems = tumbler->visibleItemCount();
        const int halfVisibleItems = visibleItems / 2 + (visibleItems < count ? 1 : 0);
        if (displacement > halfVisibleItems)
            displacement -= count;
        else if (displacement < -halfVisibleItems)
            displacement += count;
    } else {
        const qreal contentY = tumblerPrivate->viewContentY;
        const qreal delegateH = delegateHeight(tumbler);
        const qreal preferredHighlightBegin = tumblerPrivate->view->property("preferredHighlightBegin").toReal();
        const qreal itemY = qobject_cast<QQuickItem*>(parent)->y();
        qreal currentItemY = 0;
        auto currentItem = tumblerPrivate->view->property("currentItem").value<QQuickItem*>();
        if (currentItem)
            currentItemY = currentItem->y();
        // Start from the y position of the current item.
        const qreal topOfCurrentItemInViewport = currentItemY - contentY;
        // Then, calculate the distance between it and the preferredHighlightBegin.
        const qreal relativePositionToPreferredHighlightBegin = topOfCurrentItemInViewport - preferredHighlightBegin;
        // Next, calculate the distance between us and the current item.
        const qreal distanceFromCurrentItem = currentItemY - itemY;
        const qreal displacementInPixels = distanceFromCurrentItem - relativePositionToPreferredHighlightBegin;
        // Convert it from pixels to a floating point index.
        displacement = displacementInPixels / delegateH;
    }

    emitIfDisplacementChanged(previousDisplacement, displacement);
}

//  from ../qtdeclarative/src/quicktemplates/qquicktumbler.cpp, line 1016, as _ZN28QQuickTumblerAttachedPrivate25emitIfDisplacementChangedEdd
inline void QQuickTumblerAttachedPrivate::emitIfDisplacementChanged(qreal oldDisplacement, qreal newDisplacement)
{
    Q_Q(QQuickTumblerAttached);
    if (newDisplacement != oldDisplacement)
        emit q->displacementChanged();
}
//  -----------------------------------------------------------------------

//  A QQuickTumblerAttachedPrivate that Python can take functions over in. Every QQuickTumblerAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTumblerAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTumblerAttachedPrivate : public QQuickTumblerAttachedPrivate {
public:
  using QQuickTumblerAttachedPrivate::QQuickTumblerAttachedPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickTumblerAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickTumblerAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTumblerAttached *QQuickTumblerAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTumblerAttached *ritual_ZN28QQuickTumblerAttachedPrivate6q_funcEv(
    QQuickTumblerAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickTumblerAttached *QQuickTumblerAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTumblerAttached *ritual_ZNK28QQuickTumblerAttachedPrivate6q_funcEv(
    const QQuickTumblerAttachedPrivate *self) {
  return self->q_func();
}

//  QQuickTumblerAttachedPrivate
//      *QQuickTumblerAttachedPrivate::get(QQuickTumblerAttached *attached)
extern "C" Q_DECL_EXPORT
QQuickTumblerAttachedPrivate *ritual_ZN28QQuickTumblerAttachedPrivate3getEP21QQuickTumblerAttached(
    QQuickTumblerAttached *attached) {
  return QQuickTumblerAttachedPrivate::get(attached);
}

//  void QQuickTumblerAttachedPrivate::init(QQuickItem *delegateItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickTumblerAttachedPrivate4initEP10QQuickItem(
    QQuickTumblerAttachedPrivate *self,
    QQuickItem *delegateItem) {
  self->init(delegateItem);
}

//  void QQuickTumblerAttachedPrivate::calculateDisplacement()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickTumblerAttachedPrivate21calculateDisplacementEv(
    QQuickTumblerAttachedPrivate *self) {
  self->calculateDisplacement();
}

//  void QQuickTumblerAttachedPrivate::emitIfDisplacementChanged(qreal
//      oldDisplacement, qreal newDisplacement)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickTumblerAttachedPrivate25emitIfDisplacementChangedEdd(
    QQuickTumblerAttachedPrivate *self,
    qreal oldDisplacement,
    qreal newDisplacement) {
  self->emitIfDisplacementChanged(oldDisplacement, newDisplacement);
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  QQuickTumblerAttachedPrivate::QQuickTumblerAttachedPrivate()
extern "C" Q_DECL_EXPORT
QQuickTumblerAttachedPrivate *ritual_ZN28QQuickTumblerAttachedPrivateC1Ev() {
  return new CuteQQuickTumblerAttachedPrivate();
}

//  reads the data member int QQuickTumblerAttachedPrivate::index
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuickTumblerAttachedPrivate5index(
    QQuickTumblerAttachedPrivate *self) {
  return self->index;
}

//  writes the data member int QQuickTumblerAttachedPrivate::index
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickTumblerAttachedPrivate5index(
    QQuickTumblerAttachedPrivate *self,
    int value) {
  self->index = value;
}

//  reads the data member qreal QQuickTumblerAttachedPrivate::displacement
extern "C" Q_DECL_EXPORT
qreal ritual_get_28QQuickTumblerAttachedPrivate12displacement(
    QQuickTumblerAttachedPrivate *self) {
  return self->displacement;
}

//  writes the data member qreal QQuickTumblerAttachedPrivate::displacement
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickTumblerAttachedPrivate12displacement(
    QQuickTumblerAttachedPrivate *self,
    qreal value) {
  self->displacement = value;
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  reads the data member QPointer<QQuickTumbler>
//      QQuickTumblerAttachedPrivate::tumbler
extern "C" Q_DECL_EXPORT
QQuickTumbler *ritual_get_28QQuickTumblerAttachedPrivate7tumbler(
    QQuickTumblerAttachedPrivate *self) {
  return (self->tumbler).data();
}

//  writes the data member QPointer<QQuickTumbler>
//      QQuickTumblerAttachedPrivate::tumbler
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickTumblerAttachedPrivate7tumbler(
    QQuickTumblerAttachedPrivate *self,
    QQuickTumbler *value) {
  self->tumbler = QPointer<QQuickTumbler>(value);
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)

//  a Python function taken by a CuteQQuickTumblerAttachedPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTumblerAttachedPrivate(
    QQuickTumblerAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTumblerAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickTumblerAttachedPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTumblerAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTumblerAttachedPrivate>());
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_pathview)
